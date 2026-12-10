"""Ollama, the local provider: chat, structured (JSON) output and the embeddings the whole app uses."""
from __future__ import annotations

import logging
import re
from typing import Any

from ollama import Client, ResponseError

from veltrix_copilot.core.config import settings
from veltrix_copilot.core.providers.base import LLMUnavailable, ProviderInfo

log = logging.getLogger(__name__)
_EMBED_PREFIX = {"document": "search_document: ", "query": "search_query: "}   # nomic-embed-text task prefixes
_THINK_RE = re.compile(r"<think>.*?</think>", re.DOTALL)


def strip_thinking(text: str) -> str:
    """Remove <think> blocks: complete, missing their opening tag, or cut off."""
    text = _THINK_RE.sub("", text)
    if "</think>" in text:
        text = text.rsplit("</think>", 1)[1]
    return text.split("<think>", 1)[0].strip()


def _no_think(messages: list[dict], model: str) -> list[dict]:
    """Qwen3's '/no_think' soft switch, in case the API's think=False is ignored."""
    if not settings.disable_thinking or "qwen" not in model.lower():
        return messages
    msgs = [dict(m) for m in messages]
    system = next((m for m in msgs if m.get("role") == "system"), None)
    if system is None:
        return [{"role": "system", "content": "/no_think"}, *msgs]
    system["content"] += "\n/no_think"
    return msgs


class OllamaProvider:
    info = ProviderInfo("ollama", "Ollama (local)", cloud=False)

    def __init__(self, client: Client | None = None):
        self._client = client

    def client(self) -> Client:
        if self._client is None:
            self._client = Client(host=settings.ollama_url, timeout=settings.llm_timeout_seconds)
        return self._client

    @property
    def context_tokens(self) -> int:
        return settings.num_ctx

    def chat(self, messages: list[dict], *, model: str, num_predict: int, schema: dict | None = None) -> str:
        kwargs: dict[str, Any] = {
            "model": model, "messages": _no_think(messages, model),
            "options": {"temperature": 0, "num_ctx": settings.num_ctx, "num_predict": num_predict},
            "keep_alive": settings.keep_alive,
        }
        if schema is not None:
            kwargs["format"] = schema               # JSON schema: Ollama constrains the output to it
        if settings.disable_thinking:
            kwargs["think"] = False
        try:
            try:
                resp = self.client().chat(**kwargs)
            except ResponseError as e:              # models without a thinking mode may reject `think`
                if "think" not in kwargs or "think" not in str(e).lower():
                    raise
                kwargs.pop("think")
                resp = self.client().chat(**kwargs)
        except Exception as e:
            raise LLMUnavailable(f"Ollama error ({settings.ollama_url}): {e}") from e
        return strip_thinking(resp.message.content or "")

    def models(self) -> list[str]:
        """Chat models pulled into Ollama (the embedding model is left out)."""
        try:
            names = sorted(m.model for m in self.client().list().models)
        except Exception:
            return []
        return [n for n in names if not n.startswith(settings.embed_model)]

    def unavailable_reason(self) -> str | None:
        try:
            self.client().list()
        except Exception:
            return f"Ollama isn't reachable at {settings.ollama_url}"
        return None

    def embed(self, texts: list[str], kind: str = "document", batch_size: int = 16) -> list[list[float]]:
        """Embed on the CPU (num_gpu 0) so the chat model keeps the GPU. kind: 'document' or 'query'."""
        prefix = _EMBED_PREFIX.get(kind, "")
        options = {"num_gpu": 0} if settings.embed_on_cpu else None
        vectors: list[list[float]] = []
        for i in range(0, len(texts), batch_size):
            try:
                resp = self.client().embed(model=settings.embed_model, input=[prefix + t for t in texts[i:i + batch_size]],
                                           options=options, keep_alive=settings.keep_alive)
            except Exception as e:
                raise LLMUnavailable(f"Embedding failed ({settings.embed_model}): {e}") from e
            vectors.extend(list(v) for v in resp.embeddings)
        if vectors and len(vectors[0]) != settings.embed_dim:
            raise ValueError(f"Embedding model returned {len(vectors[0])} dims but EMBED_DIM={settings.embed_dim}. "
                             "Fix EMBED_DIM in .env and re-run ingestion with --reset.")
        return vectors

    def status(self, chat_model: str | None) -> dict:
        """Are the models pulled, and how much of each loaded model is on the GPU?
        chat_model None: Ollama isn't answering chats right now (a cloud provider is), only embeddings matter."""
        out: dict[str, Any] = {"ok": False, "url": settings.ollama_url}
        try:
            models = {m.model for m in self.client().list().models}
            out["chat_model_pulled"] = any(m.startswith(chat_model) for m in models) if chat_model else None
            out["embed_model_pulled"] = any(m.startswith(settings.embed_model) for m in models)
            out["loaded"] = [{"model": m.model,
                              "gpu_percent": round(100 * (m.size_vram or 0) / m.size) if m.size else 0}
                             for m in self.client().ps().models]
            out["ok"] = out["embed_model_pulled"] and out["chat_model_pulled"] is not False
        except Exception as e:
            out["error"] = str(e)
        return out

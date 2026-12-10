"""The only module agents call for a model: chat, structured (JSON) output and embeddings.
The work is done by a provider in core/providers/; this module keeps the same functions for the rest of the app."""
from __future__ import annotations

import asyncio
import logging
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from veltrix_copilot.core.config import settings
from veltrix_copilot.core.providers.base import ChatProvider, LLMUnavailable
from veltrix_copilot.core.providers.ollama import OllamaProvider, strip_thinking

__all__ = ["LLMUnavailable", "astructured", "chat", "embed", "extract_json", "status", "strip_thinking", "structured"]

log = logging.getLogger(__name__)
T = TypeVar("T", bound=BaseModel)
_ollama = OllamaProvider()


def provider() -> ChatProvider:
    return _ollama


def _fit_context(messages: list[dict], num_predict: int, context_tokens: int) -> list[dict]:
    """Trim the last user message (where documents live) so the prompt fits the context; never the system prompt."""
    overflow = sum(len(m.get("content", "")) for m in messages) - int((context_tokens - num_predict - 200) * 3.5)
    if overflow <= 0:
        return messages
    trimmed = [dict(m) for m in messages]
    for m in reversed(trimmed):
        if m.get("role") == "user" and len(m["content"]) > overflow + 100:
            m["content"] = m["content"][: len(m["content"]) - overflow - 40] + "\n[...truncated to fit context...]"
            log.warning("Prompt trimmed by %d chars to fit %d tokens", overflow, context_tokens)
            break
    return trimmed


def chat(messages: list[dict], *, model: str | None = None, num_predict: int = 512, fmt: dict | None = None) -> str:
    """One completion at temperature 0. Returns the answer text only, never reasoning."""
    p = provider()
    return p.chat(_fit_context(messages, num_predict, p.context_tokens), model=model or settings.chat_model,
                  num_predict=num_predict, schema=fmt)


def extract_json(text: str) -> str:
    """The {...} object inside `text`, dropping any chatter around it."""
    start, end = text.find("{"), text.rfind("}")
    return text[start:end + 1] if start != -1 and end > start else text


def structured(schema: type[T], messages: list[dict], *, model: str | None = None, retries: int = 1,
               num_predict: int = 400) -> T | None:
    """JSON matching `schema` (constrained by the provider, Pydantic-validated, one retry with the error). None on failure."""
    fmt, msgs = schema.model_json_schema(), list(messages)
    for attempt in range(retries + 1):
        text = chat(msgs, model=model, fmt=fmt, num_predict=num_predict)
        try:
            return schema.model_validate_json(extract_json(text))
        except ValidationError as e:
            log.info("Structured output invalid (attempt %d): %s", attempt + 1, str(e)[:200])
            msgs += [{"role": "assistant", "content": text[:2000]},
                     {"role": "user", "content": f"That JSON was invalid: {str(e)[:300]}. Return only valid JSON for the schema."}]
    return None


async def astructured(schema: type[T], messages: list[dict], **kw) -> T | None:
    return await asyncio.to_thread(structured, schema, messages, **kw)


def embed(texts: list[str], kind: str = "document", batch_size: int = 16) -> list[list[float]]:
    """Embeddings always come from Ollama, whichever provider answers chats."""
    return _ollama.embed(texts, kind=kind, batch_size=batch_size)


def status() -> dict:
    """Ollama's status: models pulled and how much of each loaded model is on the GPU."""
    return _ollama.status(chat_model=settings.chat_model)

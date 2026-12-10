"""The only module agents call for a model: chat, structured (JSON) output and embeddings.
Chats go to the active provider (Ollama, OpenAI or Groq, see core/providers/); embeddings always use Ollama."""
from __future__ import annotations

import asyncio
import logging
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from veltrix_copilot.core import providers
from veltrix_copilot.core.providers.base import ChatProvider, LLMUnavailable
from veltrix_copilot.core.providers.ollama import strip_thinking

__all__ = ["LLMUnavailable", "active", "astructured", "chat", "embed", "extract_json", "status", "strip_thinking",
           "structured"]

log = logging.getLogger(__name__)
T = TypeVar("T", bound=BaseModel)


def active() -> tuple[str, str]:
    """(provider, model) answering right now: the Status page's choice, or the .env default."""
    name, model, _ = providers.active()
    return name, model


def resolve(provider: str | None = None, model: str | None = None) -> tuple[ChatProvider, str]:
    """The provider object and model for a call. `provider` lets an eval use another model (e.g. a judge)."""
    if provider:
        return providers.get(provider), model or providers.default_model(provider)
    name, current = active()
    return providers.get(name), model or current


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


def chat(messages: list[dict], *, model: str | None = None, provider: str | None = None, num_predict: int = 512,
         fmt: dict | None = None) -> str:
    """One completion at temperature 0 (where the model allows). Returns the answer text only, never reasoning."""
    p, model = resolve(provider, model)
    if not model:
        raise LLMUnavailable(f"No model configured for {p.info.label}.")
    return p.chat(_fit_context(messages, num_predict, p.context_tokens), model=model, num_predict=num_predict,
                  schema=fmt)


def extract_json(text: str) -> str:
    """The {...} object inside `text`, dropping any chatter around it."""
    start, end = text.find("{"), text.rfind("}")
    return text[start:end + 1] if start != -1 and end > start else text


def structured(schema: type[T], messages: list[dict], *, model: str | None = None, provider: str | None = None,
               retries: int = 1, num_predict: int = 400) -> T | None:
    """JSON matching `schema` (constrained by the provider, Pydantic-validated, one retry with the error). None on failure."""
    fmt, msgs = schema.model_json_schema(), list(messages)
    for attempt in range(retries + 1):
        text = chat(msgs, model=model, provider=provider, fmt=fmt, num_predict=num_predict)
        try:
            return schema.model_validate_json(extract_json(text))
        except ValidationError as e:
            log.info("Structured output invalid (attempt %d): %s", attempt + 1, str(e)[:200])
            msgs += [{"role": "assistant", "content": text[:2000]},
                     {"role": "user", "content": f"That JSON was invalid: {str(e)[:300]}. Return only valid JSON for the schema."}]
    return None


async def astructured(schema: type[T], messages: list[dict], **kw) -> T | None:
    return await asyncio.to_thread(structured, schema, messages, **kw)


def _ollama():
    return providers.get("ollama")


def embed(texts: list[str], kind: str = "document", batch_size: int = 16) -> list[list[float]]:
    """Embeddings always come from Ollama, whichever provider answers chats."""
    return _ollama().embed(texts, kind=kind, batch_size=batch_size)


def status() -> dict:
    """Ollama's status. Its chat model only has to be pulled while Ollama is the provider answering."""
    name, model = active()
    return _ollama().status(chat_model=model if name == "ollama" else None)

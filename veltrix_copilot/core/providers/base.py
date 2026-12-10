"""What every LLM provider offers the rest of the app (agents never import a provider directly: they call llm.py)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class LLMUnavailable(RuntimeError):
    """The provider can't be reached, isn't set up, rejected the request, or the model is missing."""


@dataclass(frozen=True)
class ProviderInfo:
    name: str     # "ollama" | "openai" | "groq"
    label: str    # shown in the app
    cloud: bool   # True: prompts and document passages leave this machine


class ChatProvider(Protocol):
    info: ProviderInfo

    @property
    def context_tokens(self) -> int:
        """How many tokens a prompt plus its answer may use."""
        ...

    def chat(self, messages: list[dict], *, model: str, num_predict: int, schema: dict | None = None) -> str:
        """One completion at temperature 0 (where the model allows it). Returns the answer text only, never
        reasoning. With `schema`, the reply should be JSON for that JSON schema (the caller still validates it)."""
        ...

    def models(self) -> list[str]:
        """The models this provider may use right now."""
        ...

    def unavailable_reason(self) -> str | None:
        """None when the provider is ready, otherwise a short reason for the app to show."""
        ...

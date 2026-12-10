"""OpenAI and Groq through the OpenAI SDK (Groq's API is OpenAI-compatible).

Safety: each provider's base URL is fixed here in code, so an API key is only ever sent to that provider.
Keys come from .env (settings.api_key); they are never put in an error message or a log line."""
from __future__ import annotations

import json
import logging
import re
from typing import Any

import openai

from veltrix_copilot.core.config import settings
from veltrix_copilot.core.providers.base import LLMUnavailable, ProviderInfo
from veltrix_copilot.core.providers.ollama import strip_thinking

log = logging.getLogger(__name__)

BASE_URLS = {"openai": "https://api.openai.com/v1", "groq": "https://api.groq.com/openai/v1"}
LABELS = {"openai": "OpenAI", "groq": "Groq"}
# Reasoning models: no temperature (OpenAI rejects it), a low reasoning effort, and extra output room.
REASONING_PREFIXES = ("gpt-5", "gpt-6", "o1", "o3", "o4", "openai/gpt-oss", "qwen/")


def _schema_name(schema: dict) -> str:
    return re.sub(r"[^A-Za-z0-9_-]", "_", str(schema.get("title") or "answer"))[:64]


class OpenAICompatProvider:
    def __init__(self, name: str, *, http_client: Any = None):
        if name not in BASE_URLS:
            raise ValueError(f"Unknown cloud provider: {name}")
        self.info = ProviderInfo(name, LABELS[name], cloud=True)
        self._http_client = http_client          # tests pass a mock transport here
        self._client: openai.OpenAI | None = None

    @property
    def context_tokens(self) -> int:
        return settings.cloud_context_tokens

    def _env(self, suffix: str) -> str:
        return f"{self.info.name.upper()}_{suffix}"

    def unavailable_reason(self) -> str | None:
        return None if settings.api_key(self.info.name) else f"no {self._env('API_KEY')} in .env"

    def models(self) -> list[str]:
        return settings.cloud_models(self.info.name)

    def client(self) -> openai.OpenAI:
        if self._client is None:
            self._client = openai.OpenAI(
                api_key=settings.api_key(self.info.name), base_url=BASE_URLS[self.info.name],
                timeout=settings.cloud_timeout_seconds, max_retries=settings.cloud_max_retries,
                http_client=self._http_client)
        return self._client

    def _scrub(self, text: str) -> str:
        """An error message without the API key, even partly echoed back."""
        key = settings.api_key(self.info.name) or ""
        text = text.replace(key, "***") if key else text
        return re.sub(r"\b(sk|gsk)[-_][A-Za-z0-9_*.-]{6,}", "***", text)[:300]

    def request(self, messages: list[dict], *, model: str, num_predict: int, schema: dict | None) -> dict:
        """The chat.completions arguments for this model."""
        reasoning = model.startswith(REASONING_PREFIXES)
        kwargs: dict[str, Any] = {
            "model": model, "messages": messages,
            "max_completion_tokens": num_predict + (settings.cloud_reasoning_tokens if reasoning else 0),
        }
        if reasoning:
            kwargs["reasoning_effort"] = "low"
        else:
            kwargs["temperature"] = 0
        if schema is not None:
            kwargs["response_format"] = {"type": "json_schema", "json_schema": {
                "name": _schema_name(schema), "schema": schema, "strict": False}}
        return kwargs

    @staticmethod
    def fallback(kwargs: dict, error: str) -> dict | None:
        """The same request without the parameter the model rejected, or None if nothing can be dropped."""
        msg, new = error.lower(), dict(kwargs)
        if "temperature" in msg and "temperature" in new:
            new.pop("temperature")
        elif "reasoning_effort" in msg and "reasoning_effort" in new:
            new.pop("reasoning_effort")
        elif "max_completion_tokens" in msg and "max_completion_tokens" in new:
            new["max_tokens"] = new.pop("max_completion_tokens")
        elif ("json_schema" in msg or "response_format" in msg) and \
                (new.get("response_format") or {}).get("type") == "json_schema":
            schema = new["response_format"]["json_schema"]["schema"]
            new["response_format"] = {"type": "json_object"}       # JSON mode needs the word JSON in the prompt
            new["messages"] = [*new["messages"], {"role": "system", "content":
                               "Reply with one JSON object that matches this JSON schema:\n" + json.dumps(schema)}]
        else:
            return None
        return new

    def chat(self, messages: list[dict], *, model: str, num_predict: int, schema: dict | None = None) -> str:
        label = self.info.label
        if reason := self.unavailable_reason():
            raise LLMUnavailable(f"{label} isn't set up: {reason}.")
        kwargs = self.request(messages, model=model, num_predict=num_predict, schema=schema)
        for _ in range(4):                    # each rejected parameter is dropped once, then the request is retried
            try:
                resp = self.client().chat.completions.create(**kwargs)
                break
            except openai.BadRequestError as e:
                retry = self.fallback(kwargs, str(e))
                if retry is None:
                    raise LLMUnavailable(f"{label} rejected the request: {self._scrub(str(e))}") from None
                log.info("%s: retrying without a parameter %s rejected", label, model)
                kwargs = retry
            except openai.AuthenticationError:
                raise LLMUnavailable(f"{label} rejected the API key. Check {self._env('API_KEY')} in .env.") from None
            except openai.PermissionDeniedError:
                raise LLMUnavailable(f"{label}: this API key may not use {model}.") from None
            except openai.NotFoundError:
                raise LLMUnavailable(f"{label} has no model '{model}'. Update {self._env('MODELS')} in .env.") from None
            except openai.RateLimitError:
                raise LLMUnavailable(f"{label} rate limit or quota reached. Try again later.") from None
            except (openai.APITimeoutError, openai.APIConnectionError):
                raise LLMUnavailable(f"{label} didn't answer in time or isn't reachable.") from None
            except openai.APIError as e:
                raise LLMUnavailable(f"{label} error: {self._scrub(str(e))}") from None
        else:
            raise LLMUnavailable(f"{label} rejected every version of the request for {model}.")
        content = resp.choices[0].message.content if resp.choices else None
        return strip_thinking(content or "")

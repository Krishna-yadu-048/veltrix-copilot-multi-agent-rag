"""The LLM providers, and which provider and model answer right now.

The default comes from .env (LLM_PROVIDER, CHAT_MODEL, OPENAI_MODELS, GROQ_MODELS). The Status page can change it
while the app runs; the choice is saved in data/llm_choice.json. Only a known provider and a model from its
allowlist can be chosen: never a URL or an API key."""
from __future__ import annotations

import json
import os
import tempfile
import threading
from pathlib import Path

from veltrix_copilot.core.config import settings
from veltrix_copilot.core.providers.base import ChatProvider, LLMUnavailable, ProviderInfo

__all__ = ["NAMES", "ChatProvider", "LLMUnavailable", "ProviderInfo", "active", "allowed_models", "choose",
           "default", "get", "overview", "reset"]

NAMES = ("ollama", "openai", "groq")
_lock = threading.Lock()
_providers: dict[str, ChatProvider] = {}
_saved: tuple[float, dict | None] = (-1.0, None)        # (file mtime, contents)


def choice_file() -> Path:
    return settings.data_dir / "llm_choice.json"


def get(name: str) -> ChatProvider:
    if name not in NAMES:
        raise ValueError(f"Unknown provider '{name}'")
    with _lock:
        if name not in _providers:
            if name == "ollama":
                from veltrix_copilot.core.providers.ollama import OllamaProvider
                _providers[name] = OllamaProvider()
            else:
                from veltrix_copilot.core.providers.openai_compat import OpenAICompatProvider
                _providers[name] = OpenAICompatProvider(name)
        return _providers[name]


def default_model(name: str) -> str:
    if name == "ollama":
        return settings.chat_model
    models = settings.cloud_models(name)
    return models[0] if models else ""


def default() -> tuple[str, str]:
    """The provider and model .env asks for."""
    return settings.llm_provider, default_model(settings.llm_provider)


def allowed_models(name: str) -> list[str]:
    """Models that may be chosen: the ones pulled into Ollama, or the cloud provider's allowlist from .env."""
    models = get(name).models()
    if name == "ollama" and settings.chat_model not in models and any(m.startswith(settings.chat_model) for m in models):
        models = [settings.chat_model, *models]          # "qwen3:4b" also matches "qwen3:4b:latest"
    return models


def _read_saved() -> dict | None:
    """data/llm_choice.json, re-read only when it changes (so evals and the API agree)."""
    global _saved
    path = choice_file()
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return None
    if mtime != _saved[0]:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            ok = isinstance(data, dict) and data.get("provider") in NAMES and isinstance(data.get("model"), str)
            _saved = (mtime, data if ok else None)
        except (OSError, ValueError):
            _saved = (mtime, None)
    return _saved[1]


def active() -> tuple[str, str, str]:
    """(provider, model, source): source is "status page" when chosen there, ".env" otherwise."""
    if saved := _read_saved():
        return saved["provider"], saved["model"], "status page"
    return (*default(), ".env")


def choose(name: str, model: str) -> tuple[str, str]:
    """Make (provider, model) the one that answers. ValueError with a reason the app can show if not allowed."""
    if name not in NAMES:
        raise ValueError(f"Unknown provider '{name}'")
    if reason := get(name).unavailable_reason():
        raise ValueError(f"{get(name).info.label} can't be used: {reason}")
    if model not in allowed_models(name):
        hint = "pull it with `ollama pull`" if name == "ollama" else f"add it to {name.upper()}_MODELS in .env"
        raise ValueError(f"'{model}' isn't an allowed {get(name).info.label} model ({hint})")
    path = choice_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".llm_choice-", suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump({"provider": name, "model": model}, f)
    os.replace(tmp, path)                                 # atomic: a reader never sees half a file
    return name, model


def reset() -> None:
    """Go back to the .env default."""
    choice_file().unlink(missing_ok=True)


def overview() -> dict:
    """Everything the Status page needs to offer a choice. Never includes a key."""
    name, model, source = active()
    rows = []
    for n in NAMES:
        p = get(n)
        reason = p.unavailable_reason()
        rows.append({"name": n, "label": p.info.label, "cloud": p.info.cloud, "available": reason is None,
                     "reason": reason, "models": allowed_models(n) if reason is None else [],
                     "default_model": default_model(n)})
    d_name, d_model = default()
    return {"active": {"provider": name, "model": model, "source": source, "label": get(name).info.label,
                       "cloud": get(name).info.cloud},
            "default": {"provider": d_name, "model": d_model}, "providers": rows}

"""All settings, from environment variables or .env."""
from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[2]
Provider = Literal["ollama", "openai", "groq"]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT / ".env", env_file_encoding="utf-8", extra="ignore")

    # Which LLM answers by default: "ollama" (local), "openai" or "groq". The Status page can switch at runtime.
    llm_provider: Provider = "ollama"

    # Local LLM (Ollama). Embeddings always run here, whichever provider answers.
    ollama_url: str = "http://127.0.0.1:11434"
    chat_model: str = "qwen3:4b-instruct-2507-q4_K_M"  # non-thinking Qwen3 build
    embed_model: str = "nomic-embed-text"
    embed_dim: int = 768
    num_ctx: int = 4096
    disable_thinking: bool = True
    embed_on_cpu: bool = True
    llm_timeout_seconds: float = 240.0
    keep_alive: str = "30m"

    # Cloud LLMs (opt-in). Keys are SecretStr: never printed, logged or returned by the API.
    openai_api_key: SecretStr | None = None
    groq_api_key: SecretStr | None = None
    # The models each cloud provider may use, comma-separated; the first one is the default.
    # Providers retire models often: if one disappears, update the list from the provider's model page.
    openai_models: str = "gpt-5.4-mini,gpt-5.4-nano"
    groq_models: str = "openai/gpt-oss-120b,openai/gpt-oss-20b"
    cloud_timeout_seconds: float = 60.0
    cloud_max_retries: int = 2           # automatic retries on rate limits (429) and server errors (5xx)
    cloud_context_tokens: int = 32_000   # prompt budget for cloud models (the RAG context is capped anyway)
    cloud_reasoning_tokens: int = 2048   # extra output room for reasoning models, whose thinking counts as output

    # Database
    database_url: str = "postgresql://app:app@127.0.0.1:5433/veltrix"

    # MCP servers
    mcp_travel_url: str = "http://127.0.0.1:8101/mcp"
    mcp_email_url: str = "http://127.0.0.1:8102/mcp"
    mcp_calendar_url: str = "http://127.0.0.1:8103/mcp"
    mcp_timeout_seconds: float = 30.0

    # RAG
    rag_top_k: int = 4
    rag_max_distance: float = 0.55
    rag_max_context_chars: int = 6000
    chunk_size: int = 900
    chunk_overlap: int = 120

    # Orchestrator
    use_llm_followups: bool = True
    request_timeout_seconds: float = 300.0

    # Personal defaults
    home_city: str = "Kochi"
    home_currency: str = ""  # empty = derived from HOME_CITY (Kochi -> INR)
    manager_email: str = "manager@veltrix.io"
    user_name: str = "Your Name"

    # UI -> API
    api_url: str = "http://127.0.0.1:8000"

    @field_validator("openai_api_key", "groq_api_key", mode="before")
    @classmethod
    def _empty_key_is_no_key(cls, v):
        """`OPENAI_API_KEY=` (left empty in .env) means no key, not an empty one."""
        return None if v is None or not str(v).strip() else str(v).strip()

    def cloud_models(self, provider: str) -> list[str]:
        """The allowlist for a cloud provider, from OPENAI_MODELS / GROQ_MODELS."""
        raw = {"openai": self.openai_models, "groq": self.groq_models}.get(provider, "")
        return [m.strip() for m in raw.split(",") if m.strip()]

    def api_key(self, provider: str) -> str | None:
        """The key for a cloud provider, or None. Only the provider client should call this."""
        secret = {"openai": self.openai_api_key, "groq": self.groq_api_key}.get(provider)
        return secret.get_secret_value() if secret else None

    @property
    def data_dir(self) -> Path:
        return ROOT / "data"

    @property
    def docs_dir(self) -> Path:
        return self.data_dir / "docs"


settings = Settings()

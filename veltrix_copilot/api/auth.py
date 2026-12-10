"""A local API token: every request that changes something must carry it in the X-Veltrix-Token header.

The API and the web app run on this machine and share the token through data/api_token, created on the API's
first start (git-ignored, readable only by you on macOS/Linux). It stops other programs, and web pages open in
your browser, from changing your data through the API: a page on another site can send a request to
127.0.0.1:8000, but it can't read this file. Reading endpoints (GET) stay open on localhost."""
from __future__ import annotations

import os
import secrets
from pathlib import Path

from veltrix_copilot.core.config import settings

HEADER = "X-Veltrix-Token"
SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})
_token: str | None = None


def token_file() -> Path:
    return settings.data_dir / "api_token"


def read() -> str | None:
    """The token if the API has created it (the web app uses this)."""
    try:
        tok = token_file().read_text(encoding="utf-8").strip()
    except OSError:
        return None
    return tok if len(tok) >= 32 else None


def expected() -> str:
    """The API's token: read from data/api_token, or created there on first use."""
    global _token
    if _token is None:
        _token = read() or _create()
    return _token


def _create() -> str:
    path = token_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    tok = secrets.token_urlsafe(32)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)   # owner-only on macOS/Linux
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(tok)
    return tok


def check(given: str | None) -> bool:
    """Constant-time comparison, so the token can't be guessed from response times."""
    return bool(given) and secrets.compare_digest(given.encode(), expected().encode())

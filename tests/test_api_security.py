"""The API token and the model-switch endpoint (no database, Ollama or network needed)."""
from __future__ import annotations

import os

import pytest
from fastapi.testclient import TestClient
from pydantic import SecretStr

from veltrix_copilot.api import auth
from veltrix_copilot.api.main import app
from veltrix_copilot.core import providers
from veltrix_copilot.core.config import settings

KEY = "gsk_test_" + "s" * 24


@pytest.fixture(autouse=True)
def isolated(monkeypatch, tmp_path):
    monkeypatch.setattr(type(settings), "data_dir", property(lambda self: tmp_path))
    monkeypatch.setattr(settings, "groq_api_key", SecretStr(KEY))
    monkeypatch.setattr(settings, "groq_models", "llama-test")
    monkeypatch.setattr(auth, "_token", None)
    monkeypatch.setattr(providers, "_providers", {})
    monkeypatch.setattr(providers, "_saved", (-1.0, None))


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)          # no `with`: the start-up (graph, database) doesn't run


def ok() -> dict:
    return {auth.HEADER: auth.expected()}


@pytest.mark.parametrize("headers", [{}, {auth.HEADER: ""}, {auth.HEADER: "x" * 43}])
def test_changes_without_the_right_token_are_refused(client, headers):
    for method, path, body in [("POST", "/admin/reset", {"confirm": "CONFIRM"}),
                               ("PUT", "/settings/llm", {"provider": "groq", "model": "llama-test"}),
                               ("DELETE", "/settings/llm", None), ("DELETE", "/documents/policies/x.md", None),
                               ("POST", "/documents?name=x.md", None)]:
        r = client.request(method, path, json=body, headers=headers)
        assert r.status_code == 401, (method, path)
    assert providers.active()[2] == ".env"                   # nothing changed


def test_the_right_token_passes(client):
    r = client.post("/admin/reset", json={"confirm": "nope"}, headers=ok())
    assert r.status_code == 400                               # past the token check, stopped by the confirm rule


def test_reading_needs_no_token(client):
    assert client.get("/system").status_code == 200


def test_token_file_is_long_random_and_private():
    tok = auth.expected()
    assert len(tok) >= 40 and auth.read() == tok
    if os.name == "posix":
        assert auth.token_file().stat().st_mode & 0o777 == 0o600


def test_switch_model_through_the_api(client):
    r = client.put("/settings/llm", json={"provider": "groq", "model": "llama-test"}, headers=ok())
    assert r.status_code == 200 and r.json()["active"]["provider"] == "groq"
    assert client.delete("/settings/llm", headers=ok()).json()["active"]["source"] == ".env"


@pytest.mark.parametrize("body", [
    {"provider": "groq", "model": "not-allowed"},             # not on GROQ_MODELS
    {"provider": "openai", "model": "gpt-5.4-mini"},          # no OPENAI_API_KEY
    {"provider": "groq", "model": "https://evil.example/v1"},  # never a URL
    {"provider": "evil", "model": "x"},                       # unknown provider
    {"provider": "groq", "model": "llama-test", "api_key": "sk-abc"},
])
def test_switch_refuses_anything_outside_the_allowlists(client, body):
    r = client.put("/settings/llm", json=body, headers=ok())
    if "api_key" in body:                                     # extra fields are ignored, never stored or used
        assert r.status_code == 200 and "sk-abc" not in r.text
        assert "sk-abc" not in providers.choice_file().read_text()
    else:
        assert r.status_code == 422
        assert providers.active()[2] == ".env"


def test_keys_never_appear_in_api_responses(client):
    for path in ("/system", "/settings/llm"):
        r = client.get(path)
        assert r.status_code == 200 and KEY not in r.text
    assert client.get("/system").json()["llm"]["keys_set"]["groq"] is True

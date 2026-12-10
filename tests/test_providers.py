"""LLM providers without a network: the OpenAI/Groq client talks to a mock transport, Ollama to a fake client."""
from __future__ import annotations

import json

import httpx2
import pytest
from ollama import ResponseError
from pydantic import BaseModel, SecretStr

from veltrix_copilot.core import llm, providers
from veltrix_copilot.core.config import Settings, settings
from veltrix_copilot.core.providers.base import LLMUnavailable, ProviderInfo
from veltrix_copilot.core.providers.ollama import OllamaProvider, strip_thinking
from veltrix_copilot.core.providers.openai_compat import OpenAICompatProvider

KEY = "gsk_test_" + "k" * 24


@pytest.fixture(autouse=True)
def isolated(monkeypatch, tmp_path):
    """A private data folder, a Groq key, no OpenAI key, and no cached providers or saved choice."""
    monkeypatch.setattr(type(settings), "data_dir", property(lambda self: tmp_path))
    monkeypatch.setattr(settings, "groq_api_key", SecretStr(KEY))
    monkeypatch.setattr(settings, "openai_api_key", None)
    monkeypatch.setattr(settings, "groq_models", "openai/gpt-oss-120b,llama-test")
    monkeypatch.setattr(settings, "llm_provider", "ollama")
    monkeypatch.setattr(providers, "_providers", {})
    monkeypatch.setattr(providers, "_saved", (-1.0, None))


def completion(content: str) -> dict:
    return {"id": "c1", "object": "chat.completion", "created": 0, "model": "m",
            "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": content}}]}


def groq(handler) -> tuple[OpenAICompatProvider, list]:
    """A Groq provider whose HTTP requests go to `handler`; returns it and the list of requests seen."""
    seen: list = []

    def record(request):
        seen.append(request)
        return handler(request, json.loads(request.content))

    return OpenAICompatProvider("groq", http_client=httpx2.Client(transport=httpx2.MockTransport(record))), seen


MSG = [{"role": "user", "content": "hello"}]


# ---------------------------------------------------------------- OpenAI-compatible (OpenAI, Groq)
def test_request_goes_to_the_fixed_base_url_with_the_key():
    p, seen = groq(lambda req, body: httpx2.Response(200, json=completion("hi")))
    assert p.chat(MSG, model="llama-test", num_predict=50) == "hi"
    req = seen[0]
    assert str(req.url) == "https://api.groq.com/openai/v1/chat/completions"
    assert req.headers["authorization"] == f"Bearer {KEY}"


def test_plain_model_gets_temperature_zero():
    p, seen = groq(lambda req, body: httpx2.Response(200, json=completion("ok")))
    p.chat(MSG, model="llama-test", num_predict=50)
    body = json.loads(seen[0].content)
    assert body["temperature"] == 0 and body["max_completion_tokens"] == 50 and "reasoning_effort" not in body


def test_reasoning_model_gets_low_effort_and_room_to_think():
    p, seen = groq(lambda req, body: httpx2.Response(200, json=completion("ok")))
    p.chat(MSG, model="openai/gpt-oss-120b", num_predict=50)
    body = json.loads(seen[0].content)
    assert "temperature" not in body and body["reasoning_effort"] == "low"
    assert body["max_completion_tokens"] == 50 + settings.cloud_reasoning_tokens


def test_schema_is_sent_as_json_schema():
    p, seen = groq(lambda req, body: httpx2.Response(200, json=completion('{"found": true}')))
    p.chat(MSG, model="llama-test", num_predict=50, schema={"title": "RagAnswer", "type": "object"})
    rf = json.loads(seen[0].content)["response_format"]
    assert rf["type"] == "json_schema" and rf["json_schema"]["name"] == "RagAnswer"


def test_rejected_parameter_is_dropped_and_retried():
    def handler(req, body):
        if "temperature" in body:
            return httpx2.Response(400, json={"error": {"message": "Unsupported parameter: 'temperature'"}})
        return httpx2.Response(200, json=completion("fine"))
    p, seen = groq(handler)
    assert p.chat(MSG, model="llama-test", num_predict=50) == "fine"
    assert len(seen) == 2 and "temperature" not in json.loads(seen[1].content)


def test_no_json_schema_support_falls_back_to_json_mode():
    def handler(req, body):
        if body.get("response_format", {}).get("type") == "json_schema":
            return httpx2.Response(400, json={"error": {"message": "response_format json_schema is not supported"}})
        return httpx2.Response(200, json=completion('{"found": false}'))
    p, seen = groq(handler)
    p.chat(MSG, model="llama-test", num_predict=50, schema={"title": "X", "type": "object"})
    last = json.loads(seen[-1].content)
    assert last["response_format"] == {"type": "json_object"}
    assert "JSON schema" in last["messages"][-1]["content"]


def test_rate_limit_is_retried_by_the_client():
    calls = []

    def handler(req, body):
        calls.append(1)
        if len(calls) == 1:
            return httpx2.Response(429, headers={"retry-after-ms": "1"}, json={"error": {"message": "slow down"}})
        return httpx2.Response(200, json=completion("after retry"))
    p, _ = groq(handler)
    assert p.chat(MSG, model="llama-test", num_predict=50) == "after retry"


def test_timeout_becomes_llm_unavailable(monkeypatch):
    monkeypatch.setattr(settings, "cloud_max_retries", 0)

    def handler(req, body):
        raise httpx2.ReadTimeout("too slow", request=req)
    p, _ = groq(handler)
    with pytest.raises(LLMUnavailable, match="didn't answer in time"):
        p.chat(MSG, model="llama-test", num_predict=50)


def test_errors_never_contain_the_key(monkeypatch):
    monkeypatch.setattr(settings, "cloud_max_retries", 0)
    p, _ = groq(lambda req, body: httpx2.Response(401, json={"error": {"message": f"Incorrect API key {KEY}"}}))
    with pytest.raises(LLMUnavailable) as e:
        p.chat(MSG, model="llama-test", num_predict=50)
    assert KEY not in str(e.value) and "GROQ_API_KEY" in str(e.value)
    p, _ = groq(lambda req, body: httpx2.Response(400, json={"error": {"message": f"bad request for {KEY}"}}))
    with pytest.raises(LLMUnavailable) as e:
        p.chat(MSG, model="llama-test", num_predict=50)
    assert KEY not in str(e.value)


def test_missing_key_is_reported_not_sent():
    p = OpenAICompatProvider("openai", http_client=httpx2.Client(transport=httpx2.MockTransport(
        lambda req: pytest.fail("no request may be sent without a key"))))
    assert p.unavailable_reason() == "no OPENAI_API_KEY in .env"
    with pytest.raises(LLMUnavailable, match="OPENAI_API_KEY"):
        p.chat(MSG, model="gpt-5.4-mini", num_predict=50)


def test_empty_key_in_env_means_no_key():
    assert Settings(openai_api_key="", _env_file=None).openai_api_key is None
    assert KEY not in repr(Settings(groq_api_key=KEY, _env_file=None))


# ---------------------------------------------------------------- Ollama
class FakeOllama:
    def __init__(self, replies: list):
        self.replies, self.calls = replies, []

    def chat(self, **kw):
        self.calls.append(kw)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return type("R", (), {"message": type("M", (), {"content": reply})()})()


def test_ollama_retries_without_think_when_the_model_rejects_it():
    fake = FakeOllama([ResponseError("model does not support think"), "<think>x</think>Answer"])
    assert OllamaProvider(client=fake).chat(MSG, model="llama3", num_predict=20) == "Answer"
    assert "think" not in fake.calls[1]


def test_strip_thinking_handles_cut_off_blocks():
    assert strip_thinking("<think>a</think>b") == "b"
    assert strip_thinking("a</think>b") == "b"
    assert strip_thinking("b<think>never closed") == "b"


# ---------------------------------------------------------------- llm.structured on any provider
class Scripted:
    info = ProviderInfo("ollama", "Scripted", cloud=False)
    context_tokens = 4096

    def __init__(self, replies):
        self.replies = list(replies)

    def chat(self, messages, *, model, num_predict, schema=None):
        return self.replies.pop(0)


class Answer(BaseModel):
    found: bool


def test_structured_retries_invalid_json_with_the_error(monkeypatch):
    fake = Scripted(['{"found": "maybe"}', 'Sure! {"found": true}'])
    monkeypatch.setattr(providers, "get", lambda name: fake)
    assert llm.structured(Answer, MSG) == Answer(found=True)


# ---------------------------------------------------------------- choosing provider and model
def test_choice_is_validated_saved_and_reset():
    assert providers.active() == ("ollama", settings.chat_model, ".env")
    providers.choose("groq", "llama-test")
    assert providers.active() == ("groq", "llama-test", "status page")
    assert llm.active() == ("groq", "llama-test")
    providers.reset()
    assert providers.active()[2] == ".env"


@pytest.mark.parametrize(("name", "model", "reason"), [
    ("groq", "not-on-the-list", "isn't an allowed"),
    ("openai", "gpt-5.4-mini", "OPENAI_API_KEY"),
    ("anthropic", "x", "Unknown provider"),
])
def test_choice_outside_the_allowlist_is_refused(name, model, reason):
    with pytest.raises(ValueError, match=reason):
        providers.choose(name, model)
    assert providers.active()[2] == ".env"


def test_overview_never_contains_a_key():
    assert KEY not in json.dumps(providers.overview())

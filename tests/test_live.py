"""Controleer het wire-contract met nagebootst HTTP; geen keys of netwerk nodig."""
import io
import json
import urllib.error

import pytest

import llm
from solutions.ex03_agent.agent import run_agent


@pytest.fixture
def live(monkeypatch):
    for key in list(llm.os.environ):
        if key.startswith("LLM_"):
            monkeypatch.delenv(key)
    monkeypatch.setenv("LLM_MODE", "live")
    monkeypatch.setenv("LLM_BASE_URL", "https://example.invalid/v1")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_API_KEY", "test-secret")


def response(message, finish="stop", **extra):
    return {"choices": [{"message": message, "finish_reason": finish}], **extra}


def fake_http(monkeypatch, responses):
    requests = []
    class Opener:
        def open(self, request, timeout):
            requests.append((request, timeout))
            result = responses.pop(0)
            if isinstance(result, Exception):
                raise result
            return io.BytesIO(json.dumps(result).encode())
    monkeypatch.setattr(llm.urllib.request, "build_opener", lambda *args: Opener())
    return requests


def test_default_simulation_never_uses_http(monkeypatch):
    monkeypatch.delenv("LLM_MODE")
    monkeypatch.setattr(llm, "_request", lambda *args: pytest.fail("unexpected network"))
    llm.reset_fixture_counter("eval/01")
    assert llm.chat([], tag="eval/01").provider == "simulation"


def test_wire_payload_and_usage(live, monkeypatch):
    calls = fake_http(monkeypatch, [response({"content": '{"ok": true}'}, model="resolved-model",
                                            usage={"total_tokens": 9})])
    reply = llm.chat([{"role": "user", "content": "Give JSON"}], json_mode=True, temperature=0.2)
    request, timeout = calls[0]
    body = json.loads(request.data)
    assert request.full_url == "https://example.invalid/v1/chat/completions"
    assert request.get_header("Authorization") == "Bearer test-secret"
    assert timeout == 60 and body["stream"] is False
    assert body["temperature"] == 0.2
    assert body["response_format"] == {"type": "json_object"}
    assert reply.model == "resolved-model" and reply.usage["total_tokens"] == 9


def test_profiles_do_not_mix_keys(live, monkeypatch):
    monkeypatch.setenv("LLM_PROFILE", "local")
    monkeypatch.setenv("LLM_LOCAL_BASE_URL", "http://localhost:8000/v1/")
    monkeypatch.setenv("LLM_LOCAL_MODEL", "local-model")
    calls = fake_http(monkeypatch, [response({"content": "OK"})])
    reply = llm.chat([])
    request, _ = calls[0]
    body = json.loads(request.data)
    assert request.full_url == "http://localhost:8000/v1/chat/completions"
    assert request.get_header("Authorization") is None
    assert body["model"] == "local-model" and "temperature" not in body
    assert reply.usage == {}  # Onbekend is geen nulverbruik.
    monkeypatch.setenv("LLM_PROFILE", "missing")
    with pytest.raises(llm.LLMError):
        llm.chat([])
    assert len(calls) == 1


def test_live_loop_sends_real_tool_result_for_free_question(live, monkeypatch):
    tool = {"id": "call-1", "type": "function", "function": {
        "name": "run_sql", "arguments": json.dumps({"query": "SELECT COUNT(*) FROM customers"})}}
    calls = fake_http(monkeypatch, [response({"content": None, "tool_calls": [tool]}, "tool_calls"),
                                    response({"content": "Er zijn 150 klanten."})])
    result = run_agent("Een vrije vraag buiten de fixtures", verbose=False)
    assert len(result.trace) == 1 and "150" in result.answer
    first, second = [json.loads(c[0].data) for c in calls]
    assert first["tools"]
    assert second["messages"][-2]["tool_calls"][0] == tool
    assert second["messages"][-1]["tool_call_id"] == "call-1"
    assert "150" in second["messages"][-1]["content"]


@pytest.mark.parametrize("bad", [
    {}, response({"content": "afgebroken"}, "length"),
    response({"content": None, "tool_calls": [{"id": "x", "type": "function", "function": {
        "name": "run_sql", "arguments": "[]"}}]}, "tool_calls"),
    response({"content": None, "tool_calls": [{"id": "x", "type": "function", "function": {
        "name": "run_sql", "arguments": "broken JSON"}}]}, "tool_calls"),
])
def test_malformed_responses_stop_without_fallback(live, monkeypatch, bad):
    fake_http(monkeypatch, [bad])
    with pytest.raises(llm.LLMError, match="Ongeldig of onvolledig"):
        llm.chat([], tag="eval/01")


def test_http_errors_do_not_leak_body_or_key(live, monkeypatch):
    calls = fake_http(monkeypatch, [urllib.error.HTTPError("hidden-url", 401, "test-secret", {},
                                                         io.BytesIO(b"private response"))])
    with pytest.raises(llm.LLMError) as error:
        llm.chat([], tag="eval/01")
    assert "401" in str(error.value) and "test-secret" not in str(error.value)
    assert "private" not in str(error.value) and len(calls) == 1


def test_remote_http_and_redirects_rejected(live, monkeypatch):
    monkeypatch.setenv("LLM_BASE_URL", "http://external.example/v1")
    with pytest.raises(llm.LLMError, match="HTTPS"):
        llm.chat([])
    assert llm._NoRedirect().redirect_request(None, None, 302, "", {}, "https://other.invalid") is None


def test_live_claim_blocked_before_call(live, monkeypatch):
    from evals.evals import main
    monkeypatch.setattr("sys.argv", ["evals.py", "--claim"])
    monkeypatch.setattr(llm, "_request", lambda *args: pytest.fail("unexpected network"))
    with pytest.raises(SystemExit) as error:
        main()
    assert error.value.code == 2


def test_timeout_never_replays_fixture(live, monkeypatch):
    calls = fake_http(monkeypatch, [TimeoutError()])
    with pytest.raises(llm.LLMError, match="timeout"):
        llm.chat([], tag="eval/01")
    assert len(calls) == 1


def test_demo_shows_actual_payload_without_credentials(live, monkeypatch, capsys):
    monkeypatch.setenv("LLM_TEMPERATURE", "0.7")
    fake_http(monkeypatch, [response({"content": "ok"})])
    llm.chat([{"role": "user", "content": "synthetisch"}], show_request=True)
    text = capsys.readouterr().out
    body = json.loads(text.split("\n", 1)[1])
    assert body["temperature"] == 0.7 and body["model"] == "test-model"
    assert "test-secret" not in text

"""Dunne, provider-agnostische laag rond een OpenAI-compatibele chat-API.

Waarom deze laag bestaat (blok 2):
- Provider en model staan in .env, niet in je code. Wisselen = configuratie aanpassen,
  mits het gekozen model de functies ondersteunt die je gebruikt (tool calling, JSON-output).
- Rate limits worden netjes afgehandeld: wachten op Retry-After, maximaal 3 retries.
- Per call wordt een *trace* bewaard zonder inhoud (provider, model, tokens, latency).
  Bewust geen prompts of antwoorden: die kunnen persoonsgegevens bevatten.
- Offline-modus speelt opgeslagen antwoorden af als alle providers uitvallen.

Gebruik:
    from llm import chat
    reply = chat([{"role": "user", "content": "Hallo"}])
    print(reply.content)
"""

from __future__ import annotations

import json
import os
import random
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

ROOT = Path(__file__).parent
load_dotenv(ROOT / ".env")

PROVIDERS = {
    "groq": {"base_url": "https://api.groq.com/openai/v1", "key_env": "GROQ_API_KEY"},
    "openrouter": {"base_url": "https://openrouter.ai/api/v1", "key_env": "OPENROUTER_API_KEY"},
    "gemini": {"base_url": "https://generativelanguage.googleapis.com/v1beta/openai/", "key_env": "GEMINI_API_KEY"},
    # Lokaal, alleen voor de trainer-demo: niets verlaat je laptop.
    "ollama": {"base_url": "http://localhost:11434/v1", "key_env": None},
}

FIXTURES_DIR = ROOT / "fixtures"
USAGE_LOG = ROOT / ".runs" / "usage.jsonl"
MAX_RETRIES = 3


@dataclass
class Reply:
    """Wat het model teruggaf, in een vorm die niet van de provider afhangt."""

    content: str | None
    tool_calls: list[dict[str, Any]] = field(default_factory=list)  # [{"id", "name", "arguments"(dict)}]
    usage: dict[str, int] = field(default_factory=dict)
    model: str = ""
    provider: str = ""

    def as_message(self) -> dict[str, Any]:
        """Het assistant-bericht dat je terug in de conversatie zet."""
        msg: dict[str, Any] = {"role": "assistant", "content": self.content or ""}
        if self.tool_calls:
            msg["tool_calls"] = [
                {"id": tc["id"], "type": "function",
                 "function": {"name": tc["name"], "arguments": json.dumps(tc["arguments"])}}
                for tc in self.tool_calls
            ]
        return msg


class LLMError(RuntimeError):
    pass


def current_provider() -> str:
    return os.getenv("LLM_PROVIDER", "groq").strip().lower()


def current_model(size: str = "small") -> str:
    """size='small' of 'large'. Modelnamen komen uit .env."""
    provider = current_provider()
    defaults = {
        "groq": {"small": "openai/gpt-oss-20b", "large": "openai/gpt-oss-120b"},
        "openrouter": {"small": "openrouter/free", "large": "openrouter/free"},
        "gemini": {"small": "gemini-3.8-flash", "large": "gemini-3.8-flash"},
        "ollama": {"small": "qwen3:8b", "large": "qwen3:8b"},
    }
    env_name = "LLM_MODEL_LARGE" if size == "large" else "LLM_MODEL"
    return os.getenv(env_name) or defaults.get(provider, {}).get(size, "")


def is_offline() -> bool:
    return os.getenv("LLM_OFFLINE", "0") == "1"


def _client(provider: str):
    from openai import OpenAI  # import hier, zodat offline-modus zonder netwerk-setup werkt

    if provider not in PROVIDERS:
        raise LLMError(f"Onbekende provider '{provider}'. Kies uit: {', '.join(PROVIDERS)}")
    cfg = PROVIDERS[provider]
    key = os.getenv(cfg["key_env"]) if cfg["key_env"] else "ollama"
    if not key:
        raise LLMError(f"Geen API-key gevonden. Zet {cfg['key_env']} in je .env (zie .env.example).")
    return OpenAI(base_url=cfg["base_url"], api_key=key, max_retries=0, timeout=60)


def _log_usage(entry: dict[str, Any]) -> None:
    USAGE_LOG.parent.mkdir(exist_ok=True)
    with USAGE_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


# ---------------------------------------------------------------- offline / opnemen

_fixture_counters: dict[str, int] = {}


def _fixture_path(tag: str, index: int) -> Path:
    return FIXTURES_DIR / tag / f"{index:03d}.json"


def _replay(tag: str | None) -> Reply:
    if not tag:
        raise LLMError("Offline-modus heeft een 'tag' nodig om het juiste opgeslagen antwoord te vinden.")
    i = _fixture_counters.get(tag, 0)
    _fixture_counters[tag] = i + 1
    path = _fixture_path(tag, i)
    if not path.exists():
        raise LLMError(f"Geen opgeslagen antwoord voor '{tag}' stap {i} ({path}). "
                       "Offline-modus werkt alleen voor opgenomen oefeningen.")
    data = json.loads(path.read_text(encoding="utf-8"))
    return Reply(content=data.get("content"), tool_calls=data.get("tool_calls", []),
                 usage=data.get("usage", {}), model=data.get("model", "offline"), provider="offline")


def _record(tag: str | None, reply: Reply) -> None:
    if not tag or os.getenv("LLM_RECORD", "0") != "1":
        return
    i = _fixture_counters.get(tag, 0)
    _fixture_counters[tag] = i + 1
    path = _fixture_path(tag, i)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"content": reply.content, "tool_calls": reply.tool_calls,
                                "usage": reply.usage, "model": reply.model}, ensure_ascii=False, indent=2),
                    encoding="utf-8")


def reset_fixture_counter(tag: str) -> None:
    _fixture_counters.pop(tag, None)


# ---------------------------------------------------------------- de eigenlijke call

def chat(
    messages: list[dict[str, Any]],
    *,
    tools: list[dict[str, Any]] | None = None,
    json_mode: bool = False,
    size: str = "small",
    model: str | None = None,
    temperature: float = 0.2,
    tag: str | None = None,
) -> Reply:
    """Stuur een conversatie naar het model en krijg een Reply terug.

    tools:     lijst met tool-definities (OpenAI-formaat) als het model tools mag aanroepen
    json_mode: vraag om een geldig JSON-object als antwoord
    size:      'small' of 'large' (welke modellen dat zijn, staat in .env)
    tag:       naam voor opnemen/afspelen in offline-modus
    """
    if is_offline():
        return _replay(tag)

    provider = current_provider()
    model = model or current_model(size)
    client = _client(provider)

    kwargs: dict[str, Any] = {"model": model, "messages": messages, "temperature": temperature}
    if tools:
        kwargs["tools"] = tools
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}

    from openai import APIConnectionError, APIStatusError, RateLimitError

    last_error: Exception | None = None
    for attempt in range(MAX_RETRIES + 1):
        start = time.perf_counter()
        try:
            resp = client.chat.completions.create(**kwargs)
            break
        except RateLimitError as e:
            last_error = e
            wait = _retry_after(e) or (2 ** attempt + random.random())
            print(f"  [rate limit] {provider}/{model}: wacht {wait:.1f}s (poging {attempt + 1}/{MAX_RETRIES})")
        except APIStatusError as e:
            last_error = e
            if e.status_code == 400 and "response_format" in kwargs:
                # Niet elke provider kent JSON-modus. Laat hem vallen; de prompt vraagt al om JSON
                # en de aanroeper valideert. Model-agnostisch bouwen in het klein.
                print(f"  [{provider} weigert JSON-modus] opnieuw zonder response_format")
                kwargs.pop("response_format")
                continue
            if e.status_code < 500:
                raise LLMError(f"{provider} gaf fout {e.status_code}: {e.message}") from e
            wait = 2 ** attempt + random.random()
            print(f"  [serverfout {e.status_code}] wacht {wait:.1f}s")
        except APIConnectionError as e:
            last_error = e
            wait = 2 ** attempt + random.random()
            print(f"  [verbinding mislukt] wacht {wait:.1f}s")
        if attempt == MAX_RETRIES:
            raise LLMError(f"Na {MAX_RETRIES} retries nog steeds fout bij {provider}: {last_error}. "
                           "Tip: wissel van provider in .env of zet LLM_OFFLINE=1.") from last_error
        time.sleep(wait)

    latency = time.perf_counter() - start
    choice = resp.choices[0].message
    tool_calls = []
    for tc in choice.tool_calls or []:
        try:
            args = json.loads(tc.function.arguments or "{}")
        except json.JSONDecodeError:
            args = {"_ongeldige_json": tc.function.arguments}
        tool_calls.append({"id": tc.id, "name": tc.function.name, "arguments": args})

    usage = {}
    if resp.usage:
        usage = {"prompt_tokens": resp.usage.prompt_tokens, "completion_tokens": resp.usage.completion_tokens,
                 "total_tokens": resp.usage.total_tokens}

    reply = Reply(content=choice.content, tool_calls=tool_calls, usage=usage, model=model, provider=provider)
    _log_usage({"ts": time.time(), "provider": provider, "model": model, "tag": tag,
                "latency_s": round(latency, 3), **usage, "n_tool_calls": len(tool_calls)})
    _record(tag, reply)
    return reply


def _retry_after(err: Exception) -> float | None:
    try:
        value = err.response.headers.get("retry-after")  # type: ignore[attr-defined]
        return float(value) if value else None
    except Exception:
        return None


def usage_summary() -> dict[str, Any]:
    """Totaal tokens per tag: handig voor de proefrun (past het binnen de daglimiet?)."""
    totals: dict[str, dict[str, int]] = {}
    if not USAGE_LOG.exists():
        return {}
    for line in USAGE_LOG.read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        t = totals.setdefault(e.get("tag") or "-", {"calls": 0, "total_tokens": 0})
        t["calls"] += 1
        t["total_tokens"] += e.get("total_tokens", 0)
    return totals


if __name__ == "__main__":
    for tag, t in sorted(usage_summary().items()):
        print(f"{tag:30s} {t['calls']:5d} calls {t['total_tokens']:9d} tokens")

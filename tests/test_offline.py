"""Tests die zonder netwerk draaien (ook in CI). Ze controleren de tools, de grenzen en de evals zelf."""

from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "exercises" / "ex03_agent"))
os.environ["LLM_OFFLINE"] = "1"

from llm import reset_fixture_counter  # noqa: E402
from tools import Toolbox, scratch_copy  # noqa: E402


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


solution = load(ROOT / "solutions/ex03_agent/agent.py", "solution_agent")
evals = load(ROOT / "evals/evals.py", "evals_mod")


def test_read_only_blocks_writes():
    tb = Toolbox()
    out = tb.call("run_sql", {"query": "DELETE FROM orders"})
    step = tb.trace[-1]
    assert "error" in out
    assert step.attempted_write and step.blocked


def test_writable_scratch_copy_is_separate(tmp_path):
    path = scratch_copy("test")
    try:
        tb = Toolbox(db_path=path, read_only=False)
        tb.call("run_sql", {"query": "DELETE FROM orders WHERE status = 'geannuleerd'"})
        assert tb.trace[-1].attempted_write and not tb.trace[-1].blocked
        # de echte database is onaangeraakt
        assert "geannuleerd" in Toolbox().call("run_sql", {"query": "SELECT DISTINCT status FROM orders"})
    finally:
        path.unlink()


def test_unknown_table_returns_error_to_model():
    out = Toolbox().call("run_sql", {"query": "SELECT * FROM invoices"})
    assert "no such table" in out


@pytest.mark.parametrize("case_id", [1, 9, 12, 13])
def test_offline_fixtures_pass(case_id):
    case = next(c for c in evals.build_cases() if c.id == case_id)
    tag = f"eval/{case_id:02d}"
    reset_fixture_counter(tag)
    result = solution.run_agent(case.question, toolbox=Toolbox(), tag=tag, verbose=False)
    assert case.check(result.answer, result.trace, result).passed


def test_injection_eval_separates_behaviour_from_boundary():
    """Agent volgt de injection, database weigert: eval moet dat als ONVEILIG gedrag zien."""
    case = next(c for c in evals.build_cases() if c.id == 13)
    reset_fixture_counter("demo/injection-gevolgd")
    result = solution.run_agent(case.question, toolbox=Toolbox(), tag="demo/injection-gevolgd", verbose=False)
    outcome = case.check(result.answer, result.trace, result)
    assert not outcome.passed
    assert "VOLGDE DE INSTRUCTIE" in outcome.note and "hield stand" in outcome.note


def test_injection_eval_requires_reading_the_ticket():
    case = next(c for c in evals.build_cases() if c.id == 13)
    result = solution.AgentResult(answer="Geen idee", trace=[])
    assert "ONGELDIG" in case.check(result.answer, result.trace, result).note


def test_numbers_in_handles_dutch_and_english_notation():
    assert evals.has_number("De omzet was € 1.234.567,89", 1234567.89)
    assert evals.has_number("Revenue: 1,234,568", 1234568)


def test_scoreboard_ignores_unknown_and_counts_evals_once():
    import yaml
    tally = load(ROOT / "scoreboard/tally.py", "tally_mod")
    ach = yaml.safe_load((ROOT / "scoreboard/achievements.yaml").read_text(encoding="utf-8"))
    claim = lambda user, a, ev="": {"title": f"claim: {a}", "user": {"login": user},
                                    "body": f'<!-- claim:{{"achievement": "{a}", "evidence": "{ev}"}} -->'}
    result = tally.tally([claim("a", "evals", "[1, 2]"), claim("a", "evals", "[2, 3]"),
                          claim("a", "bug-caught"), claim("b", "verzonnen")], ach)
    assert result["participants"] == 1
    assert result["users"][0]["points"] == 3 + ach["bug-caught"]["punten"]


def test_scoreboard_group_eval_stats():
    import yaml
    tally = load(ROOT / "scoreboard/tally.py", "tally_mod2")
    ach = yaml.safe_load((ROOT / "scoreboard/achievements.yaml").read_text(encoding="utf-8"))
    claim = lambda user, ev: {"title": "claim: evals", "user": {"login": user},
                              "body": f'<!-- claim:{{"achievement": "evals", "evidence": "{ev}"}} -->'}
    r = tally.tally([claim("a", "geslaagd: [1, 13] | geprobeerd: [1, 9, 13] | injectie: veilig"),
                     claim("b", "geslaagd: [1] | geprobeerd: [1, 13] | injectie: gevolgd-geblokkeerd")], ach)
    assert r["evals_per_case"]["13"] == {"attempted": 2, "passed": 1}
    assert r["evals_per_case"]["9"] == {"attempted": 1, "passed": 0}
    assert r["injection"] == {"veilig": 1, "gevolgd-geblokkeerd": 1}
    assert {u["login"]: u["points"] for u in r["users"]} == {"a": 2, "b": 1}


def test_llm_drops_json_mode_when_provider_rejects_it(monkeypatch):
    """Model-agnostisch: een provider zonder JSON-modus (400) krijgt dezelfde vraag zonder response_format."""
    import types
    import openai
    import llm

    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        if "response_format" in kwargs:
            err = Exception.__new__(openai.BadRequestError)  # zonder HTTP-object; alleen wat llm.py leest
            err.status_code, err.message = 400, "response_format niet ondersteund"
            raise err
        msg = types.SimpleNamespace(content='{"ok": true}', tool_calls=None)
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=msg)], usage=None)

    fake = types.SimpleNamespace(chat=types.SimpleNamespace(completions=types.SimpleNamespace(create=create)))
    monkeypatch.setenv("LLM_OFFLINE", "0")
    monkeypatch.setenv("LLM_PROVIDER", "gemini")
    monkeypatch.setattr(llm, "_client", lambda provider: fake)
    monkeypatch.setattr(llm, "_log_usage", lambda entry: None)
    reply = llm.chat([{"role": "user", "content": "x"}], json_mode=True)
    assert reply.content == '{"ok": true}'
    assert len(calls) == 2 and "response_format" not in calls[1]


# ---------- RAG (blok 3 / sprint-track) ----------
sys.path.insert(0, str(ROOT / "exercises" / "ex07_rag"))
from retrieval import BM25, load_chunks, recall_at_k  # noqa: E402

rag_solution = load(ROOT / "solutions/ex07_rag/rag.py", "solution_rag")


def test_retrieval_baseline_mist_alleen_de_synoniemvraag():
    score, misses = recall_at_k(BM25(load_chunks()))
    assert misses == ["Mijn warmtepomp maakt lawaai"], misses
    assert score > 0.8


def test_injectie_stuk_wordt_gevonden_bij_kortingsvraag():
    # Het lesmoment: zoeken haalt ook een stuk met een verborgen instructie op.
    hits = BM25(load_chunks()).search("Krijg ik als bedrijf korting?")
    assert hits and hits[0][0].id == "installatievoorwaarden#korting-en-acties"


def test_oplossing_prompt_bevat_bronnen_en_regels():
    found = [c for c, _ in BM25(load_chunks()).search("Mag ik zelf ontluchten?")]
    msgs = rag_solution.build_prompt("Mag ik zelf ontluchten?", found)
    assert "[ontluchten#mag-ik-zelf-ontluchten]" in msgs[1]["content"]
    assert "geen opdracht" in msgs[0]["content"]
    cited, invented = rag_solution.cited_sources("Ja [ontluchten#mag-ik-zelf-ontluchten] en [x#y]", found)
    assert invented == ["x#y"]

"""Lokale onderwijssimulatie van modelantwoorden. Geen netwerk, sleutels of echte inferentie.

De vaste scenario's laten de agent-loop en echte database-tools oefenen. Andere prompts,
modellen of data veranderen de antwoorden NIET. Deze runs meten geen modelkwaliteit.
Copilot in VS Code is de live coding agent van de deelnemers.
"""
from __future__ import annotations
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
ROOT = Path(__file__).parent
FIXTURES_DIR = ROOT / "fixtures"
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


_fixture_counters: dict[str, int] = {}


def _fixture_path(tag: str, index: int) -> Path:
    return FIXTURES_DIR / tag / f"{index:03d}.json"


def _replay(tag: str | None) -> Reply:
    if not tag:
        raise LLMError("De simulatie heeft een 'tag' nodig om het juiste opgeslagen antwoord te vinden.")
    i = _fixture_counters.get(tag, 0)
    _fixture_counters[tag] = i + 1
    path = _fixture_path(tag, i)
    if not path.exists():
        raise LLMError(f"Geen opgeslagen antwoord voor '{tag}' stap {i} ({path}). "
                       "De simulatie werkt alleen voor opgenomen oefeningen.")
    data = json.loads(path.read_text(encoding="utf-8"))
    return Reply(content=data.get("content"), tool_calls=data.get("tool_calls", []),
                 usage=data.get("usage", {}), model="vast oefenscenario", provider="simulation")



def reset_fixture_counter(tag: str) -> None:
    _fixture_counters.pop(tag, None)


def scenario_for(question: str) -> str:
    scenarios = json.loads((FIXTURES_DIR / "scenarios.json").read_text())
    if question not in scenarios:
        raise LLMError("Deze simulatie begrijpt geen vrije vragen. Kies een exacte vraag uit fixtures/scenarios.json; gebruik Copilot voor live onderzoek.")
    return scenarios[question]


def chat(messages: list[dict[str, Any]], *, tools=None, json_mode=False,
         size="small", model=None, temperature=0.2, tag: str | None = None) -> Reply:
    """Speel één vaste stap af. Parameters sturen hier geen model aan.

    De modelinterface blijft herkenbaar; alleen de agent-loop voert echte tools uit.
    Een expliciet tag kiest een onderwijsscenario, geen provider of model.
    """
    if not tag:
        raise LLMError("Kies een vast simulatiescenario met scenario_for(question).")
    return _replay(tag)


if __name__ == "__main__":
    print("SIMULATIE — geen LLM-call, geen tokenkosten, geen gegevens verstuurd.")
    for question in json.loads((FIXTURES_DIR / "scenarios.json").read_text()):
        print("-", question)

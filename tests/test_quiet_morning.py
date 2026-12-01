"""Geen onbedoelde ochtendclaims of punten tijdens het leren en installeren."""
import json
from pathlib import Path

import pytest
import yaml

import check_setup
import claim
from scoreboard.tally import tally


def issue(name, user="deelnemer", evidence=""):
    payload = json.dumps({"achievement": name, "evidence": evidence})
    return {"title": f"claim: {name}", "user": {"login": user}, "body": f"<!-- claim:{payload} -->"}


def test_old_morning_claims_do_not_count():
    achievements = yaml.safe_load((Path(__file__).parents[1] / "scoreboard/achievements.yaml").read_text())
    old = [issue(name, evidence="geslaagd: [1, 13]") for name in ("setup-ok", "agent-loop", "boundary", "evals")]
    result = tally(old, achievements)
    assert result["participants"] == 0 and result["users"] == []
    result = tally(old + [issue("bug-caught")], achievements)
    assert result["participants"] == 1 and result["users"][0]["points"] == 5
    assert set(result["basis"]) == {"bug-caught", "prod-review"}


def test_agent_setup_never_creates_claim(monkeypatch, tmp_path):
    monkeypatch.setattr(check_setup, "ROOT", tmp_path)
    monkeypatch.setattr("sys.argv", ["check_setup.py", "--agent"])
    for name in ("check_python", "check_tool", "check_gh_auth", "check_node", "check_simulation", "check_db"):
        monkeypatch.setattr(check_setup, name, lambda *args: None)
    monkeypatch.setattr(check_setup.subprocess, "run", lambda *a, **k: pytest.fail("Setup created a remote claim"))
    check_setup.main()
    assert (tmp_path / ".setup_ok").read_text() == "ok\n"


def test_inactive_claim_stops_before_github(monkeypatch):
    monkeypatch.setattr("sys.argv", ["claim.py", "agent-loop"])
    monkeypatch.setattr(claim, "training_repo", lambda: pytest.fail("Should stop before GitHub access"))
    with pytest.raises(SystemExit, match="Ochtendclaims"):
        claim.main()


def test_simulation_eval_claim_is_rejected(monkeypatch):
    from evals.evals import main
    monkeypatch.setattr("sys.argv", ["evals.py", "--claim"])
    with pytest.raises(SystemExit) as error:
        main()
    assert error.value.code == 2

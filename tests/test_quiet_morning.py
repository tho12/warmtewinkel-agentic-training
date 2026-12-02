"""De setupcontrole blijft lokaal: geen netwerkacties tijdens het installeren."""
import pytest

import check_setup


def test_agent_setup_stays_local(monkeypatch, tmp_path):
    monkeypatch.setattr(check_setup, "ROOT", tmp_path)
    monkeypatch.setattr("sys.argv", ["check_setup.py", "--agent"])
    for name in ("check_python", "check_tool", "check_gh_auth", "check_node", "check_simulation", "check_db"):
        monkeypatch.setattr(check_setup, name, lambda *args: None)
    monkeypatch.setattr(check_setup.subprocess, "run", lambda *a, **k: pytest.fail("Setup started a remote action"))
    check_setup.main()
    assert (tmp_path / ".setup_ok").read_text() == "ok\n"

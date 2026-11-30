"""De skills-oefening heeft een concrete Node-minimumversie nodig."""
from types import SimpleNamespace
import pytest
import check_setup

@pytest.mark.parametrize('version, status', [('v22.19.0', check_setup.FAIL), ('v22.20.0', check_setup.OK), ('v24.0.0', check_setup.OK)])
def test_node_minimum(monkeypatch, version, status):
    monkeypatch.setattr(check_setup, 'results', [])
    monkeypatch.setattr(check_setup.shutil, 'which', lambda name: '/test/' + name)
    monkeypatch.setattr(check_setup.subprocess, 'run', lambda *a, **kw: SimpleNamespace(stdout=version))
    check_setup.check_node()
    assert check_setup.results[0][0] == status


def test_missing_node(monkeypatch):
    monkeypatch.setattr(check_setup, 'results', [])
    monkeypatch.setattr(check_setup.shutil, 'which', lambda name: None)
    check_setup.check_node()
    assert check_setup.results[0][0] == check_setup.FAIL

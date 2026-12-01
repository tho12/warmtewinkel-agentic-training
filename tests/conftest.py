"""Tests blijven offline, ook als de lokale .env een live endpoint kiest."""
import pytest


@pytest.fixture(autouse=True)
def simulation_by_default(monkeypatch):
    monkeypatch.setenv("LLM_MODE", "simulation")

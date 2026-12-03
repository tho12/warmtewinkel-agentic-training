"""De oefenrepo bevat geen antwoorden of trainermateriaal."""
import importlib.util
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bouw", ROOT / "trainer/bouw_deelnemersrepo.py")
bouw_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bouw_mod)


def test_main_bevat_geen_antwoorden(tmp_path):
    bouw_mod.bouw(tmp_path)
    for weg in ("trainer", "docs", "tests", "solutions", ".github", "deelnemers",
                "data/generate_data.py", "data/generate_crm.py", bouw_mod.ANTWOORDSLEUTEL):
        assert not (tmp_path / weg).exists(), weg
    assert "warmtewinkel-oefenrepo --clone" in (tmp_path / "README.md").read_text(encoding="utf-8")
    con = sqlite3.connect(tmp_path / "data/warmtewinkel.db")
    tabellen = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert "ticket_labels" not in tabellen
    assert con.execute("SELECT COUNT(*) FROM tickets").fetchone()[0] == 301
    for nodig in ("exercises/product/BEGRIPPEN.md", "exercises/skills/warmtewinkel-data/SKILL.md",
                  "exercises/ex05_review/simulate_bad_change.py", "data/crm_accounts.csv", "check_setup.py"):
        assert (tmp_path / nodig).exists(), nodig


def test_antwoordsleutel_en_oplossingen_alleen_op_verzoek(tmp_path):
    bouw_mod.bouw(tmp_path, met_antwoordsleutel=True, met_oplossingen=True)
    regels = (tmp_path / bouw_mod.ANTWOORDSLEUTEL).read_text(encoding="utf-8").splitlines()
    assert regels[0] == "ticket_id,category,urgency,sentiment" and len(regels) == 302
    assert (tmp_path / "solutions/ex03_agent/agent.py").exists()


def test_geen_verwijzingen_naar_ontbrekende_trainerbestanden(tmp_path):
    bouw_mod.bouw(tmp_path)
    for f in tmp_path.rglob("*"):
        if f.suffix in {".md", ".py"} and f.is_file():
            tekst = f.read_text(encoding="utf-8")
            for verboden in ("trainer/simulate_bad_change", "trainer/LIVE_ENDPOINTS", "warmtewinkel-agentic-training"):
                assert verboden not in tekst, (f, verboden)


def test_geen_uv_of_extra_pakketten(tmp_path):
    """Copilot grijpt anders naar uv of pyyaml; deelnemers draaien alles met py."""
    bouw_mod.bouw(tmp_path)
    assert not (tmp_path / "uv.lock").exists()
    pyproject = (tmp_path / "pyproject.toml").read_text(encoding="utf-8")
    assert "dependencies" not in pyproject and "testpaths" in pyproject
    assert (tmp_path / "exercises/ex02_context/toon_ticket.py").exists()


def test_slides_zonder_trainernotities(tmp_path):
    bouw_mod.bouw(tmp_path)
    deck = (tmp_path / "slides/index.html").read_text(encoding="utf-8")
    assert 'class="slide' in deck and 'class="notes"' not in deck
    for naam in bouw_mod.SLIDEBESTANDEN:
        assert (tmp_path / "slides" / naam).exists()

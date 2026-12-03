"""Bouw de oefenrepo voor deelnemers uit deze trainerrepo, en publiceer hem.

Copilot leest in Agent-modus alles in de geopende map. Daarom krijgen deelnemers een schone
repo zonder trainermateriaal, oplossingen en antwoordsleutel:

- slides/: het deck uit docs/, zonder trainernotities;
- niet mee: trainer/, docs/, tests/, .github/, deelnemers/, de generatoren in data/;
- solutions/ alleen in de branch 'oplossingen', niet in 'main';
- de tabel ticket_labels gaat uit de database. Met --met-antwoordsleutel komt hij als
  data/antwoordsleutel_ticket_labels.csv in 'main' (bij blok 5); deelnemers doen git pull upstream main.

Draai:
    py trainer/bouw_deelnemersrepo.py                         # bouwen en publiceren
    py trainer/bouw_deelnemersrepo.py --alleen-bouwen         # alleen lokaal bouwen
    py trainer/bouw_deelnemersrepo.py --met-antwoordsleutel   # bij blok 5
"""
from __future__ import annotations

import argparse
import csv
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/tho12/warmtewinkel-oefenrepo.git"
NIET_MEE = ("trainer/", "docs/", "tests/", ".github/", "solutions/", "deelnemers/",
            "data/generate_data.py", "data/generate_crm.py", "data/warmtewinkel.db", "README.md")
ANTWOORDSLEUTEL = "data/antwoordsleutel_ticket_labels.csv"
PYPROJECT = """# Draai alles met py, zonder virtuele omgeving en zonder extra pakketten (alleen pytest).
[tool.pytest.ini_options]
testpaths = ["exercises/ex05_review"]
pythonpath = ["."]
"""


def git(*args: str, cwd: Path = ROOT, check: bool = True) -> str:
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and r.returncode:
        raise SystemExit(f"git {' '.join(args)} mislukte:\n{r.stderr.strip()}")
    return r.stdout.strip()


def bestanden() -> list[str]:
    return [f for f in git("ls-files").splitlines() if not f.startswith(NIET_MEE)]


def database_zonder_antwoordsleutel(doel: Path) -> None:
    doel.parent.mkdir(parents=True, exist_ok=True)
    bron = sqlite3.connect(f"file:{ROOT / 'data/warmtewinkel.db'}?mode=ro", uri=True)
    kopie = sqlite3.connect(doel)
    bron.backup(kopie)
    bron.close()
    kopie.execute("DROP TABLE ticket_labels")
    kopie.commit()
    kopie.execute("VACUUM")
    kopie.close()


def antwoordsleutel(doel: Path) -> None:
    con = sqlite3.connect(f"file:{ROOT / 'data/warmtewinkel.db'}?mode=ro", uri=True)
    rijen = con.execute("SELECT ticket_id, category, urgency, sentiment FROM ticket_labels ORDER BY ticket_id").fetchall()
    with doel.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ticket_id", "category", "urgency", "sentiment"])
        w.writerows(rijen)


SLIDEBESTANDEN = ("index.html", "deck.css", "deck.js", "faq.js", "glossary.js", "tokenizer.js")


def slides_zonder_notities(map_: Path) -> None:
    """Kopieer het deck naar slides/, zonder trainernotities: daarin staan antwoorden."""
    map_.mkdir(parents=True, exist_ok=True)
    for naam in SLIDEBESTANDEN:
        tekst = (ROOT / "docs" / naam).read_text(encoding="utf-8")
        if naam == "index.html":
            tekst = re.sub(r'<aside class="notes">.*?</aside>', "", tekst, flags=re.S)
        (map_ / naam).write_text(tekst, encoding="utf-8")


def bouw(doel: Path, met_antwoordsleutel: bool = False, met_oplossingen: bool = False) -> None:
    """Schrijf de deelnemersversie naar doel. Laat een eventuele .git-map staan."""
    doel.mkdir(parents=True, exist_ok=True)
    for item in doel.iterdir():
        if item.name != ".git":
            shutil.rmtree(item) if item.is_dir() else item.unlink()
    for rel in bestanden():
        bron = ROOT / rel
        if bron.exists():
            (doel / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(bron, doel / rel)
    shutil.copy2(ROOT / "deelnemers/README.md", doel / "README.md")
    # Alleen pytest-instellingen: geen afhankelijkheden en geen uv.lock, zodat Copilot
    # niet naar uv of extra pakketten grijpt. Deelnemers draaien alles met py.
    (doel / "pyproject.toml").write_text(PYPROJECT, encoding="utf-8")
    (doel / "uv.lock").unlink(missing_ok=True)
    database_zonder_antwoordsleutel(doel / "data/warmtewinkel.db")
    slides_zonder_notities(doel / "slides")
    if met_antwoordsleutel:
        antwoordsleutel(doel / ANTWOORDSLEUTEL)
    if met_oplossingen:
        for rel in git("ls-files", "solutions").splitlines():
            (doel / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, doel / rel)


def publiceer(werkmap: Path, met_antwoordsleutel: bool, bericht: str) -> None:
    if not (werkmap / ".git").exists():
        werkmap.mkdir(parents=True, exist_ok=True)
        git("init", "-b", "main", cwd=werkmap)
        git("remote", "add", "origin", REPO_URL, cwd=werkmap)
    git("fetch", "origin", "+refs/heads/*:refs/remotes/origin/*", cwd=werkmap, check=False)
    heeft_main = bool(git("ls-remote", "--heads", "origin", "main", cwd=werkmap, check=False))
    git("checkout", "-B", "main", *(["origin/main"] if heeft_main else []), cwd=werkmap)
    if heeft_main and not met_antwoordsleutel:
        # Een eerder gepubliceerde antwoordsleutel blijft staan.
        met_antwoordsleutel = (werkmap / ANTWOORDSLEUTEL).exists()
    bouw(werkmap, met_antwoordsleutel=met_antwoordsleutel)
    git("add", "-A", cwd=werkmap)
    if git("status", "--porcelain", cwd=werkmap):
        git("commit", "-m", bericht, cwd=werkmap)
    git("push", "-u", "origin", "main", cwd=werkmap)
    git("checkout", "-B", "oplossingen", "main", cwd=werkmap)
    bouw(werkmap, met_antwoordsleutel=met_antwoordsleutel, met_oplossingen=True)
    git("add", "-A", cwd=werkmap)
    if git("status", "--porcelain", cwd=werkmap):
        git("commit", "-m", bericht + " (met oplossingen)", cwd=werkmap)
    git("push", "-f", "origin", "oplossingen", cwd=werkmap)
    git("checkout", "main", cwd=werkmap)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--werkmap", type=Path, default=ROOT.parent / "warmtewinkel-oefenrepo",
                   help="lokale clone van de oefenrepo (standaard naast deze repo)")
    p.add_argument("--met-antwoordsleutel", action="store_true", help="zet de antwoordsleutel in main (blok 5)")
    p.add_argument("--alleen-bouwen", action="store_true", help="alleen bouwen in --werkmap, niets committen of pushen")
    p.add_argument("--bericht", default=None, help="commitbericht")
    a = p.parse_args()
    if a.alleen_bouwen:
        bouw(a.werkmap, met_antwoordsleutel=a.met_antwoordsleutel)
        print(f"Gebouwd in {a.werkmap}")
        return
    bericht = a.bericht or f"Bijgewerkt vanuit de trainerrepo ({git('rev-parse', '--short', 'HEAD')})"
    publiceer(a.werkmap, a.met_antwoordsleutel, bericht)
    print(f"Gepubliceerd naar {REPO_URL}: main en oplossingen")


if __name__ == "__main__":
    sys.exit(main())

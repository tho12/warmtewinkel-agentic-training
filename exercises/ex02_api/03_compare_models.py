"""Blok 2, stap 5: modellen vergelijken. Wat is het kleinste model dat goed genoeg is?

Draai:  uv run exercises/ex02_api/03_compare_models.py
        uv run exercises/ex02_api/03_compare_models.py --n 30

Vergelijkt het kleine en grote model (uit .env) op gelabelde tickets:
nauwkeurigheid, latency en tokens. Gebruikt jouw classify() uit 02_classify.py
(of de oplossing, als die van jou nog niet af is).

Vraag om over na te denken: is 'nauwkeurigheid tegen onze labels' hetzelfde als 'goed'?
Wie heeft die labels gemaakt, en kunnen die ook fout zijn?
"""

from __future__ import annotations

import argparse
import importlib.util
import sqlite3
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from llm import USAGE_LOG, current_model, current_provider  # noqa: E402


def load_classify():
    own = ROOT / "exercises/ex02_api/02_classify.py"
    # Nog TODO's open (" = ...")? Dan de oplossing gebruiken.
    path = own if " = ...\n" not in own.read_text(encoding="utf-8") else ROOT / "solutions/ex02_api/02_classify.py"
    spec = importlib.util.spec_from_file_location("classify_mod", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    print(f"Gebruik classify() uit {path.relative_to(ROOT)}")
    return mod


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=20)
    args = parser.parse_args()

    mod = load_classify()
    con = sqlite3.connect(f"file:{ROOT / 'data/warmtewinkel.db'}?mode=ro", uri=True)
    rows = con.execute(
        "SELECT t.ticket_id, t.subject, t.body, l.category, l.urgency FROM tickets t "
        "JOIN ticket_labels l USING (ticket_id) WHERE t.ticket_id != 'T-1042' ORDER BY t.ticket_id LIMIT ?",
        (args.n,),
    ).fetchall()

    print(f"\nProvider: {current_provider()}\n")
    print(f"{'model':28s} {'categorie':>10s} {'urgentie':>9s} {'fouten':>7s} {'sec/call':>9s} {'tokens':>8s}")
    for size in ("small", "large"):
        before = USAGE_LOG.read_text().count("\n") if USAGE_LOG.exists() else 0
        ok_cat = ok_urg = errors = 0
        start = time.perf_counter()
        for tid, subject, body, cat, urg in rows:
            res = mod.classify(tid, subject, body, size=size)
            if "error" in res:
                errors += 1
                continue
            ok_cat += res["category"] == cat
            ok_urg += res["urgency"] == urg
        elapsed = (time.perf_counter() - start) / max(len(rows), 1)
        tokens = 0
        if USAGE_LOG.exists():
            import json
            for line in USAGE_LOG.read_text().splitlines()[before:]:
                tokens += json.loads(line).get("total_tokens", 0)
        n = len(rows)
        print(f"{current_model(size):28s} {ok_cat / n:>10.0%} {ok_urg / n:>9.0%} {errors:>7d} {elapsed:>9.2f} {tokens:>8d}")

    print("\nKies een model en onderbouw je keuze met een getal uit deze tabel.")


if __name__ == "__main__":
    main()

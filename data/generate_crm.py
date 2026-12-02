"""Maak data/crm_accounts.csv: een synthetische CRM-export naast de database.

De CRM-export gebruikt andere begrippen dan de database. Dat is bewust, voor de ontologie-oefening:
- een account is geen klant: een zakelijk account kan meerdere klantnummers (vestigingen) hebben;
- segment heet hier B2B/B2C in plaats van zakelijk/particulier;
- status is door verkopers bijgehouden en loopt soms achter op de orders;
- twee particuliere accounts zijn per ongeluk samengevoegd op naam;
- er zijn prospects zonder klantnummer en klanten zonder account.

Draai:  uv run data/generate_crm.py
"""
from __future__ import annotations

import csv
import sqlite3
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "warmtewinkel.db"
OUT = ROOT / "crm_accounts.csv"


def main() -> None:
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    customers = con.execute("SELECT customer_id, name, city, segment FROM customers ORDER BY customer_id").fetchall()
    last_order = dict(con.execute(
        "SELECT customer_id, MAX(order_date) FROM orders WHERE status != 'geannuleerd' GROUP BY customer_id"))

    groups: list[list[tuple]] = []
    # Zakelijk: klanten in dezelfde plaats horen bij één account (vestigingen van één bedrijf).
    by_city = defaultdict(list)
    for c in customers:
        if c[3] == "zakelijk":
            by_city[c[2]].append(c)
    for city in sorted(by_city):
        groups.append(by_city[city])
    # Particulier: één account per klant, behalve de eerste twee dubbele namen (fout samengevoegd).
    by_name = defaultdict(list)
    for c in customers:
        if c[3] == "particulier":
            by_name[c[1]].append(c)
    merged = [name for name, cs in sorted(by_name.items(), key=lambda kv: kv[1][0][0]) if len(cs) > 1][:2]
    no_account = {c[0] for c in customers if c[0] not in last_order}  # klanten zonder order staan niet in het CRM
    no_account |= {148, 149}
    for c in customers:
        if c[3] != "particulier" or c[0] in no_account:
            continue
        if c[1] in merged:
            if by_name[c[1]][0][0] == c[0]:
                groups.append(by_name[c[1]])
            continue
        groups.append([c])

    rows = []
    for i, members in enumerate(groups, start=1):
        members = [m for m in members if m[0] not in no_account] or members
        segment = "B2B" if members[0][3] == "zakelijk" else "B2C"
        achternaam = members[0][1].split(" ", 1)[1]
        name = (f"{achternaam[0].upper()}{achternaam[1:]} Installatietechniek B.V." if segment == "B2B" else members[0][1])
        last = max((last_order.get(m[0], "") for m in members), default="")
        status = "Actief" if last >= "2026-01-01" else "Inactief"
        if status == "Inactief" and i % 7 == 0:
            status = "Actief"  # niet bijgewerkt door verkoop
        rows.append({
            "account_id": f"A-{i:03d}",
            "accountnaam": name,
            "segment": segment,
            "status": status,
            "klantnummers": ";".join(str(m[0]) for m in members),
            "debiteurnummer": f"D{7000 + i}" if last else "",
            "plaats": members[0][2],
        })
    for j, (naam, plaats) in enumerate([("Installatiebedrijf Noord", "Groningen"), ("Bouwbedrijf De Vries", "Utrecht"),
                                        ("VvE Parkzicht", "Amersfoort")], start=len(rows) + 1):
        rows.append({"account_id": f"A-{j:03d}", "accountnaam": naam, "segment": "B2B", "status": "Prospect",
                     "klantnummers": "", "debiteurnummer": "", "plaats": plaats})

    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"CRM-export geschreven: {OUT} ({len(rows)} accounts)")


if __name__ == "__main__":
    main()

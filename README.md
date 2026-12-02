# WarmteWinkel: trainerrepo Agentic Programming

Bronrepo voor de 1-daagse training *Agentic Programming*. Alle data is synthetisch: WarmteWinkel B.V. bestaat niet.

## Twee repo's

| Repo | Voor wie | Wat erin staat |
|---|---|---|
| `tho12/warmtewinkel-agentic-training` (deze) | Trainer | Alles: deck, trainerscript, uitwerking, oplossingen, tests, datagenerator |
| [`tho12/warmtewinkel-oefenrepo`](https://github.com/tho12/warmtewinkel-oefenrepo) | Deelnemers | Alleen wat deelnemers nodig hebben. Gemaakt met `trainer/bouw_deelnemersrepo.py` |

Deelnemers forken de oefenrepo. Copilot leest in Agent-modus zonder te vragen alles in de geopende map, en content exclusion werkt niet in Agent-modus. Daarom staan antwoorden en trainermateriaal niet in de oefenrepo:

- `trainer/`, `docs/` (deck met notities), `tests/`, `.github/` en de generatoren in `data/` gaan niet mee;
- `solutions/` staat alleen in de branch `oplossingen` van de oefenrepo, niet in `main`;
- de tabel `ticket_labels` (antwoordsleutel) zit niet in de database van de oefenrepo. Bij blok 5 publiceer je hem als `data/antwoordsleutel_ticket_labels.csv`; deelnemers halen hem op met `git pull upstream main`.

Wijzig altijd deze repo; de oefenrepo is een afgeleide.

```powershell
py trainer/bouw_deelnemersrepo.py                         # bouwen en publiceren
py trainer/bouw_deelnemersrepo.py --alleen-bouwen         # alleen lokaal bouwen, niets pushen
py trainer/bouw_deelnemersrepo.py --met-antwoordsleutel   # bij blok 5: antwoordsleutel erbij
```

De README voor deelnemers staat in [deelnemers/README.md](deelnemers/README.md) en wordt de README van de oefenrepo.

## Voor de trainer

- **Deck:** wordt via GitHub Pages gepubliceerd vanuit `docs/`
- **Trainerscript:** [trainer/SCRIPT.md](trainer/SCRIPT.md), in dezelfde volgorde als het deck
- **Word-script:** [Trainerscript Agentic Programming.docx](trainer/Trainerscript%20Agentic%20Programming.docx)
- **Dagplanning:** [trainer/DAGPLANNING.md](trainer/DAGPLANNING.md)
- **Uitwerking productopdracht:** [trainer/UITWERKING_PRODUCT.md](trainer/UITWERKING_PRODUCT.md)
- **Demoscript:** [trainer/DEMOSCRIPT.md](trainer/DEMOSCRIPT.md)
- **Proefrun met een deelnemersaccount:** [trainer/CHECK_TESTACCOUNT.md](trainer/CHECK_TESTACCOUNT.md)
- **Live modelroute (optioneel):** [trainer/LIVE_ENDPOINTS.md](trainer/LIVE_ENDPOINTS.md)

## Ontwikkelen

Zonder virtuele omgeving: op de Valcon-laptop blokkeert Windows de `python.exe` in een `.venv`. Gebruik de officiële Python (`winget install -e --id Python.Python.3.12`) en start alles met `py`. Eenmalig:

```powershell
py -m pip install --user pytest python-docx
```

```powershell
py -m pytest -q                     # tests
py data/generate_data.py            # database opnieuw genereren (deterministisch)
py data/generate_crm.py             # CRM-export opnieuw genereren
py trainer/export_script.py         # Word-versie van het script
```

Staat er in de terminal een venv aan (een naam tussen haakjes vooraan de regel)? Typ eerst `deactivate`.

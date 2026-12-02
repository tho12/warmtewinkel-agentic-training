# Proefrun met een deelnemersaccount

Dit is voorbereiding door de trainer, geen huiswerk voor deelnemers. Meet hoe lang de setup duurt en test de duo-uitwijk.

Gebruik dezelfde accountsoort, Copilot-licentie en hetzelfde organisatiebeleid als de deelnemers. Noteer versie, model, duur en afwijkingen. Een lokale test of CI vervangt dit niet.

## Setup

- [ ] Oefenrepo vers gepubliceerd (`py trainer/bouw_deelnemersrepo.py`).
- [ ] Fork en clone van `tho12/warmtewinkel-oefenrepo` via de README; `origin` en `upstream` correct. Git-naam en e-mail ingesteld.
- [ ] In de map staan geen `trainer/`, `solutions/` of `docs/`, en de database heeft geen tabel `ticket_labels`. De branch `oplossingen` is op GitHub te zien.
- [ ] Na `--met-antwoordsleutel` haalt `git pull upstream main` het bestand `data/antwoordsleutel_ticket_labels.csv` op.
- [ ] VS Code en Copilot ingelogd met het juiste account. Agent, handmatige goedkeuring en het gekozen model beschikbaar.
- [ ] Node 18+, Git, Python (`py --version`) en gh werken. `py check_setup.py` slaagt. `py -m pip install --user pytest` werkt.
- [ ] Git en Python met `--scope user` (geen beheerdersrechten); GitHub CLI en Node.js alleen machine-breed (MSI). Noteer of daar een UAC-prompt komt en of die lukt zonder IT.
- [ ] Na `winget`: VS Code volledig afgesloten (*File → Exit*) en opnieuw geopend; anders zijn `gh` en `py` niet herkend. (Proefrun 1 december: zo opgelost.)
- [ ] Geen virtuele omgeving: Windows blokkeert `.venv\Scripts\python.exe` op de Valcon-laptop (proefrun 2 december). `py` (officiële Python) werkt wel. Staat er een venv aan in de terminal, dan eerst `deactivate`.
- [ ] Copilot leest `check_setup.py` en vat het samen. Probeert hij `py` te draaien: blokkeert de laptop dat? Zo ja, dan geldt de hele dag "Copilot schrijft, jij draait" (staat al op de slides).
- [ ] Geen losse modelkeys gevraagd. Eventuele oude `.env`-keys zijn niet nodig en worden niet getoond of gecommit.
- [ ] Werkende duo-laptop of goedgekeurde reserveomgeving getest, inclusief Copilot en Python. Codespaces alleen als de trainer die route heeft goedgekeurd en getest.

## Deelnemersroute

- [ ] Eerste query read-only, resultaat en gebruikte tabellen zichtbaar. Git-check uitgelegd als bestandscontrole, niet als bewijs van geen netwerkverkeer.
- [ ] Copilot Fusion staat aan; controleer hoeveel credits één agent-taak kost in het gebruiksoverzicht.
- [ ] CSV-modes schema, rows, aggregate lokaal uitgevoerd. Copilot leest bij de aggregatie alleen de nodige uitvoer; leg uit dat de prompt geen toegangsgrens is.
- [ ] JSON-bestand met Copilot gemaakt, lokaal gevalideerd, daarna inhoudelijk gecontroleerd.
- [ ] Copilot helpt de loop-TODO’s invullen; vaste simulatievraag en scenario-evals uitgevoerd. Geen uitspraak over live modelkwaliteit.
- [ ] Projectregel vóór en na getest. Voor `applyTo` expliciet een passend bestand toegevoegd.
- [ ] Skill gelezen, geïnstalleerd en naar `.github/skills` verplaatst; loading en één bevinding gecontroleerd. Noteer hoe lang de oefening inclusief demo duurt.
- [ ] Review-oefening: onafhankelijke test, herstelcommit, gesimuleerde fout en revert. Gebruik een eigen fork, niet de trainercheckout.
- [ ] Sprintopdrachten zijn klein genoeg om in één sessie iets te laten zien.

## Trainer afronding

- [ ] `bash trainer/proefrun.sh` groen; opnames en lokale trace klaar.
- [ ] Interne beleids- en licentieclaims met Valcon/klant bevestigd.
- [ ] Copilot-tegoed: de Free-tier liet bij de proefrun 200 credits zien (1 credit = $0,01). Noteer de stand vóór en ná de hele proefrun en reken om naar zeven deelnemers. Deelnemers gebruiken Copilot Free op een GitHub-account dat aan de organisatie gekoppeld is.
- [ ] Actueel model, instructiebestanden, skillversie en datavoorwaarden vastgelegd.
- [ ] Bij storing: duo of zichtbare lokale simulatie. Geen nieuwe tools of accounts improviseren.

## Competitie pas na de lunch


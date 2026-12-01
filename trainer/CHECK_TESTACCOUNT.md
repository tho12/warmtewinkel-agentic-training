# Proefrun met een deelnemersaccount

Gebruik dezelfde accountsoort, Copilot-licentie en hetzelfde organisatiebeleid als de deelnemers. Noteer versie, model, duur en afwijkingen. Een lokale test of CI vervangt dit niet.

## Setup

- [ ] Fork en clone via de README; `origin` en `upstream` correct. Git-naam en e-mail ingesteld.
- [ ] VS Code en Copilot ingelogd met het juiste account. Agent, handmatige goedkeuring en het gekozen model beschikbaar.
- [ ] Node 18+, Git, uv en gh werken. `uv run check_setup.py` slaagt.
- [ ] Copilot voert `uv run check_setup.py --agent` werkelijk uit en toont uitvoer. Scoreboardclaim komt aan.
- [ ] Geen losse modelkeys gevraagd. Eventuele oude `.env`-keys zijn niet nodig en worden niet getoond of gecommit.
- [ ] Codespace-uitwijk getest, inclusief Copilot-toegang en lokale Python-opdrachten.

## Deelnemersroute

- [ ] Eerste query read-only, resultaat en gebruikte tabellen zichtbaar. Git-check uitgelegd als bestandscontrole, niet als bewijs van geen netwerkverkeer.
- [ ] Modelkeuze in dezelfde app; tweede model alleen als het account dat al mag gebruiken.
- [ ] CSV-modes schema, rows, aggregate lokaal uitgevoerd. Copilot leest bij de aggregatie alleen de nodige uitvoer; leg uit dat de prompt geen toegangsgrens is.
- [ ] JSON-bestand met Copilot gemaakt, lokaal gevalideerd, daarna inhoudelijk gecontroleerd.
- [ ] Copilot helpt de loop-TODO’s invullen; vaste simulatievraag en scenario-evals uitgevoerd. Geen live modelkwaliteit geclaimd.
- [ ] Projectregel vóór en na getest. Voor `applyTo` expliciet een passend bestand toegevoegd.
- [ ] Skill gelezen, geïnstalleerd en naar `.github/skills` verplaatst; loading en één bevinding gecontroleerd. De hele oefening inclusief demo past in twintig minuten.
- [ ] Review-oefening: onafhankelijke test, herstelcommit, gesimuleerde fout en revert. Gebruik een eigen fork, niet de trainercheckout.
- [ ] Sprint afgebakend tot 45 minuten. Drie demo’s passen in tien minuten.

## Trainer afronding

- [ ] `bash trainer/proefrun.sh` groen; opnames en lokale trace klaar.
- [ ] Interne beleids- en licentieclaims met Valcon/klant bevestigd.
- [ ] Actueel model, instructiebestanden, skillversie en datavoorwaarden vastgelegd.
- [ ] Bij storing: duo of zichtbare lokale simulatie. Geen nieuwe tools of accounts improviseren.

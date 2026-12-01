# Trainersnotities

Doel: deelnemers kunnen één afgebakende taak met Copilot uitvoeren, context en rechten kiezen, onafhankelijk controleren en herstellen. Het script volgt het deck; alle praktijkgevallen staan in hun eigen blok. Verdiepende slides en begrippenlijsten staan achter de afronding als naslag.

## Voorbereiden

- Gebruik de bestaande GitHub Pages- en scoreboardinrichting. Het scoreboard wordt pas om 13:15 geopend. Ochtendclaims zijn uitgeschakeld. Deelnemers werken in hun eigen fork, met `TRAINING_REPO` naar de trainerrepo.
- Bevestig Copilot in VS Code, het juiste account, Agent, organisatiebeleid en een bruikbaar gebruiksbudget. Controleer interne Valcon-informatie met de verantwoordelijke; publieke productdocumentatie bewijst geen klanttoestemming.
- Kies één beschikbaar Anthropic- of OpenAI-model voor de groep. Vergelijk een tweede alleen als het al beschikbaar en toegestaan is. Geen losse model-API-accounts, sleutels of geheimen in repository-secrets nodig.
- Tijdens het setupblok op de dag: laat `uv run check_setup.py` door de deelnemer én door Copilot uitvoeren. Dat controleert lokale vereisten; de trainer ziet in de chat of Copilot echt uitvoerde. Doe ook de [deelnemersproefrun](CHECK_TESTACCOUNT.md).
- Test Node 18+ en `DISABLE_TELEMETRY=1 npx skills@1.5.0 add` volgens de [skills-opdracht](../exercises/ex04_opdrachtkaart/SKILLS_BEOORDELEN.md). De projectmap van de CLI is `.agents/skills`; voor Copilot verplaatsen we de hele skill naar `.github/skills` en testen loading.
- Maak opnames van de Copilot-demo en skill-loading. Deel uitsluitend synthetische data. Deelnemers hebben geen huiswerk. Regel accounttoegang, licenties, installatiebevoegdheden en een goedgekeurde reserveomgeving als trainer met de organisatie. Meld deelnemers op de dag samen aan; bij account- of rechtenproblemen na 30 minuten in duo’s verder.

## Technische proefrun

```bash
bash trainer/proefrun.sh
```

Deze draait lokale tests, scenario-evals, retrieval en de CSV-aggregatie. De handmatige Action `proefrun` doet hetzelfde, zonder modelsecrets. Dit bewijst niet dat Copilot, licentie of skill-loading werkt; test die apart met een deelnemersaccount.

## Live versus simulatie

Copilot helpt live bij programmeren. De Python-agent in blok 3 gebruikt vaste handgemaakte scenario-antwoorden in `fixtures/`, met echte database-tools. Verander je de prompt of kies je een ander model in Copilot, dan veranderen deze scenario-antwoorden niet. De lokale scenario-evals betreffen de implementatie van de loop en grenzen, niet de kwaliteit van een echt model. Ze tellen niet mee op het middagscoreboard.

Vraag deelnemers de uitgevoerde query aan te wijzen en het getal onafhankelijk te controleren. Voor echte modelkwaliteit moet je live antwoorden evalueren; verkoop deze scenario-evals niet als bewijs daarvoor.

## Demo's en veiligheid

Volg [DEMOSCRIPT.md](DEMOSCRIPT.md). De onveilige schrijf-demo gebruikt uitsluitend een wegwerpkopie. Git herstelt geen gegevens die al verstuurd zijn en geen externe acties. Controleer waar credentials, bestanden, tooluitvoer en logs terechtkomen. Bij echte klantdata: eerst goedgekeurde omgeving, minimale gegevens en expliciete toegangsgrenzen.

Het open-weight model gpt-oss-20b is alleen een begripsvoorbeeld. Claude Code is alleen op verzoek een korte trainerdemo met synthetische data in een eigen wegwerpkopie, binnen een bestaande case of buffer; geen extra deelnemersroute.

## Dagplanning

| Start | Onderdeel | Minuten |
| --- | --- | --- |
| 09:00 | 0 · Rondvraag, doel en rustige oefenafspraken | 20 |
| 09:20 | Samen installeren, aanmelden en setup controleren | 45 |
| 10:05 | Git, demo en eerste Copilot-opdracht | 25 |
| 10:30 | Pauze | 15 |
| 10:45 | 1 · Modellen, tokens en context: kernbegrippen | 30 |
| 11:15 | 2 · Modelkeuze, data delen en JSON | 35 |
| 11:50 | 3 · Agent-loop, lokale feedback en RAG | 40 |
| 12:30 | Lunch | 45 |
| 13:15 | 4 · Vrijwillige competitie, opdrachtkaart en skills | 70 |
| 14:25 | 5 · Reviewen en herstellen | 35 |
| 15:00 | Pauze | 15 |
| 15:15 | 6 · Sprint | 45 |
| 16:00 | 7 · Show & tell | 10 |
| 16:10 | 8 · Productie-review en eindcheck | 25 |
| 16:35 | 9 · Toekomstgesprek en terugblik | 15 |
| 16:50 | Buffer en afronden tot 17:00 | 10 |

Drie show-and-tell-demo’s: twee duo’s en één trio kan alle zeven deelnemers omvatten. Per demo 2 minuten tonen en 1 minuut vraag, plus 1 minuut afronden. De skill-demo is inbegrepen in de twintig minuten van de oefening, geen extra blok. Kort bij uitloop cases in; behoud de oefentijd.

## Broncontrole

- [Modellen in Copilot](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)
- [Copilot data en modeltraining](https://github.blog/news-insights/company-news/updates-to-github-copilot-interaction-data-usage-policy/)
- [Beveiliging in VS Code](https://code.visualstudio.com/docs/agents/run/security)
- [Skill-locaties](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference#skill-locations)

Producten en accountvoorwaarden kunnen veranderen. Gecontroleerd bij deze wijziging: 1 december 2026. Herhaal de proefrun vlak voor de training.

Optionele trainerdemo of later echt modelgebruik: zie [LIVE_ENDPOINTS.md](LIVE_ENDPOINTS.md). Dezelfde agent en evals ondersteunen expliciet ingestelde Chat Completions-endpoints; simulatie blijft de dagstandaard. Controleer die modus vóór de les. Live evals blijven buiten het groepsscoreboard.

## Rustige ochtend en setup

Geen deelnemersvoorbereiding veronderstellen. Reserveer 09:20–10:05 voor de README-route, inclusief aanmelden en controle. Check na 30 minuten blokkades en vorm duo’s op werkende laptops; herstel de andere laptops buiten de gezamenlijke uitleg. Laat vroege finishers de mappen verkennen, niet vooruit racen. Als er geen enkele werkende Copilot-omgeving is, gebruik de opname en trace als begeleide uitwijk en benoem eerlijk dat het live leerdoel dan nog niet is behaald.

Competitie is vanaf 13:15 vrijwillig. Ochtendwerk wordt niet alsnog geclaimd; setup en evals hebben geen punten. Beoordeel deelnemers niet op hun positie. De ochtendbespreking vergelijkt traces, geen personen. Laat geen ranglijst zien tijdens het installeren.

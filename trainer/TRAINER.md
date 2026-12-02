# Trainersnotities

Doel: deelnemers kunnen één afgebakende taak met Copilot uitvoeren, context en rechten kiezen, onafhankelijk controleren en herstellen. Het script volgt het deck; alle praktijkgevallen staan in hun eigen blok. Verdiepende slides en begrippenlijsten staan achter de afronding als naslag.

## Voorbereiden

- Gebruik de bestaande GitHub Pages- en scoreboardinrichting. Het scoreboard gaat pas na de lunch open. Ochtendclaims zijn uitgeschakeld. Deelnemers werken in hun eigen fork, met `TRAINING_REPO` naar de trainerrepo.
- Bevestig Copilot in VS Code, het juiste account, Agent, organisatiebeleid en een bruikbaar gebruiksbudget. Controleer interne Valcon-informatie met de verantwoordelijke; publieke productdocumentatie bewijst geen klanttoestemming.
- Kies één beschikbaar Anthropic- of OpenAI-model voor de groep. Vergelijk een tweede alleen als het al beschikbaar en toegestaan is. Geen losse model-API-accounts, sleutels of geheimen in repository-secrets nodig.
- Tijdens het setupblok op de dag: laat `uv run check_setup.py` door de deelnemer én door Copilot uitvoeren. Dat controleert lokale vereisten; de trainer ziet in de chat of Copilot echt uitvoerde. Doe ook de [deelnemersproefrun](CHECK_TESTACCOUNT.md).
- Test Node 18+ en `npx skills@1.5.0 add` (in PowerShell, na `$env:DISABLE_TELEMETRY=1`) volgens de [skills-opdracht](../exercises/ex04_opdrachtkaart/SKILLS_BEOORDELEN.md). De projectmap van de CLI is `.agents/skills`; voor Copilot verplaatsen we de hele skill naar `.github/skills` en testen loading.
- Maak een opname van skill-loading. Deel uitsluitend synthetische data. Deelnemers hebben geen huiswerk. Regel accounttoegang, licenties, installatiebevoegdheden en een goedgekeurde reserveomgeving als trainer met de organisatie. Meld deelnemers op de dag samen aan; bij account- of rechtenproblemen in duo’s verder.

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

Het open-weight model gpt-oss-20b is alleen een begripsvoorbeeld. Claude Code is alleen op verzoek een korte trainerdemo met synthetische data in een eigen wegwerpkopie, binnen een bestaande case; geen extra deelnemersroute.

## Dagplanning

Er is geen vaste klok. Neem pauzes wanneer het uitkomt; komen we niet alles door, dan gaat de rest naar een extra dag.

1. Rondvraag, doel en oefenafspraken
2. Samen installeren, aanmelden en setup controleren
3. Git als vangnet, vaag vs. specifiek, vijf vragen en eerste Copilot-opdracht in duo's
4. Blok 1 · Tokens, context en wat een LLM goed en slecht kan
5. Blok 2 · Copilot Fusion, credits en data · product versie 1
6. Blok 3 · De agent-loop, prompt injection, RAG en begrippen · product versie 2
7. Blok 4 · Vrijwillige competitie, opdrachtkaart, projectregel en skill · product versie 3
8. Blok 5 · Reviewen en herstellen · review van het product
9. Blok 6 · Sprint · product afmaken
10. Blok 7 · Show & tell
11. Blok 8 · Productiechecklist en eindcheck
12. Als er tijd is · Zelf een agent bouwen (simulatie, evals, trace)
13. Terugblik (toekomstgesprek staat in de verdieping)

Show & tell: twee duo’s en één trio kunnen alle zeven deelnemers omvatten. De skill-demo hoort bij de skill-oefening. Praktijkvoorbeelden, kosten besparen en de techniek van neurale netwerken staan in de verdieping achteraan; spring er alleen naartoe bij een vraag. Loopt het uit, sla dan eerder verdieping over dan productversies; wat niet lukt, gaat naar een extra dag.

## Broncontrole

- [Modellen in Copilot](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)
- [Copilot data en modeltraining](https://github.blog/news-insights/company-news/updates-to-github-copilot-interaction-data-usage-policy/)
- [Beveiliging in VS Code](https://code.visualstudio.com/docs/agents/run/security)
- [Skill-locaties](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference#skill-locations)

Producten en accountvoorwaarden kunnen veranderen. Gecontroleerd bij deze wijziging: 1 december 2026. Herhaal de proefrun vlak voor de training.

Optionele trainerdemo of later echt modelgebruik: zie [LIVE_ENDPOINTS.md](LIVE_ENDPOINTS.md). Dezelfde agent en evals ondersteunen expliciet ingestelde Chat Completions-endpoints; simulatie blijft de dagstandaard. Controleer die modus vóór de les. Live evals blijven buiten het groepsscoreboard.

## Rustige ochtend en setup

Geen deelnemersvoorbereiding veronderstellen. Neem de tijd voor de README-route, inclusief aanmelden en controle. Loopt iemand vast, vorm dan duo’s op werkende laptops; herstel de andere laptops buiten de gezamenlijke uitleg. Laat vroege finishers de git-opfrisser doen en de buur helpen. Als er geen enkele werkende Copilot-omgeving is, gebruik de opname en trace als begeleide uitwijk en benoem eerlijk dat het live leerdoel dan nog niet is behaald.

Competitie is na de lunch vrijwillig. Ochtendwerk wordt niet alsnog geclaimd; setup en evals hebben geen punten. Beoordeel deelnemers niet op hun positie. De ochtendbespreking vergelijkt traces, geen personen. Laat geen ranglijst zien tijdens het installeren.

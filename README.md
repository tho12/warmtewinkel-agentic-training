# WarmteWinkel: oefenrepo Agentic Programming

Oefenmateriaal voor de 1-daagse training *Agentic Programming*. Alle data is synthetisch:
WarmteWinkel B.V. bestaat niet.

- **Deck:** wordt via GitHub Pages gepubliceerd vanuit `docs/`
- **Trainerscript:** [trainer/SCRIPT.md](trainer/SCRIPT.md), in dezelfde volgorde als het deck
- **Word-script:** [Trainerscript Agentic Programming.docx](trainer/Trainerscript%20Agentic%20Programming.docx)
- **Dagplanning:** [trainer/DAGPLANNING.md](trainer/DAGPLANNING.md)
- **Demoscript:** [trainer/DEMOSCRIPT.md](trainer/DEMOSCRIPT.md), alle live demo's met vangnet
- **Proefrun met een deelnemersaccount:** [trainer/CHECK_TESTACCOUNT.md](trainer/CHECK_TESTACCOUNT.md)
- **Standaard:** GitHub Copilot in **Visual Studio Code (VS Code)**; niet de aparte Visual Studio IDE
- **Scoreboard:** `docs/scoreboard.html` — pas na de lunch, vrijwillig; de ochtend telt niet mee

## Setup doen we samen op de dag

**Geen voorbereidend huiswerk.** Neem je laptop en lader mee en zorg dat je kunt inloggen op je werk- en GitHub-account, inclusief MFA. Je hoeft vooraf niets te installeren, te clonen of te testen. De trainer regelt met de organisatie de Copilot-toegang, installatiebevoegdheden en een werkende uitwijk; dat is geen deelnemersopdracht.

### 1. Kijken wat je al hebt, en aanvullen

Iedereen werkt op Windows en heeft VS Code al. Open VS Code en daarna de terminal via **Terminal → New Terminal**. Onderin opent PowerShell. Typ de regels één voor één:

```powershell
git --version
uv --version
gh --version
node --version
```

Krijg je een versienummer, dan is het programma er. Krijg je een rode melding dat de naam *niet wordt herkend*, installeer dan alleen dat programma:

```powershell
winget install -e --id Git.Git
winget install -e --id astral-sh.uv
winget install -e --id GitHub.cli
winget install -e --id OpenJS.NodeJS.LTS
```

**Sluit daarna VS Code helemaal af en open het opnieuw.** Pas dan kent de terminal de nieuwe programma's. Draai de vier versiecommando's nog een keer.

Nog steeds *niet herkend*? Sluit echt álle VS Code-vensters (*File → Exit*). Of laad in de open terminal de nieuwe zoekpaden in:

```powershell
$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")
```

Dit werkt alleen voor deze terminal; na een herstart van VS Code is het vanzelf goed. Node moet minimaal versie 18 zijn voor onze vastgezette skills-CLI. Python wordt via uv geregeld.

Geen installatierechten of werkt `winget` niet? De trainer helpt, eventueel met de installers van [Git](https://git-scm.com), [uv](https://docs.astral.sh/uv/), [GitHub CLI](https://cli.github.com) en [Node.js](https://nodejs.org).

### 2. Aanmelden en de oefenmap openen

```powershell
gh auth login                                              # kies: GitHub.com → HTTPS → Login with a web browser
gh repo fork tho12/warmtewinkel-agentic-training --clone   # eigen kopie op GitHub + naar je laptop
cd warmtewinkel-agentic-training                           # ga de map in
git remote -v                                              # origin = jouw fork, upstream = trainer
code .                                                     # open de map in VS Code
```

`origin` is jouw fork, `upstream` de trainerrepo. Heb je al een fork? Clone die met `gh repo clone <jouw-gebruikersnaam>/warmtewinkel-agentic-training`; laat de trainer helpen als `upstream` ontbreekt. Werk je in een duo, dan gebruiken jullie één oefenmap; deel geen wachtwoorden.

Stel voor deze oefenrepo je git-naam en e-mail in:

```bash
git config user.name "Voornaam Achternaam"
git config user.email "jij@voorbeeld.nl"
```

Open de map in VS Code via **File → Open Folder**. Meld je bij GitHub Copilot aan met het account waarvoor de organisatie toegang heeft geregeld. Open Copilot Chat, controleer **Agent** en houd handmatige goedkeuringen aan. VS Code is onze app; Copilot CLI en de aparte Visual Studio IDE zijn niet nodig.

### 3. Samen controleren

```bash
uv run --python 3.12 check_setup.py
```

Krijg je bij de eerste `uv run` een beveiligingsmelding (*This content is blocked*)? Windows blokkeert dan het nieuwe programma `.venv\Scripts\python.exe` dat uv in de oefenmap maakt. Kies **uitvoeren als beheerder**; daarna werkt het. Gooi de map `.venv` niet weg, anders komt de melding terug.

Vraag daarna aan Copilot: *“Draai `uv run check_setup.py --agent` en vertel me de uitkomst.”* Bekijk samen of het commando echt is uitgevoerd. Laat de uitvoer aan de trainer zien. **Dit maakt geen claim of score aan.** De checker controleert lokale vereisten, niet zelfstandig je Copilot-licentie of toolgebruik.

Er zijn geen losse modelaccounts of API-sleutels nodig. `.env` is optioneel voor een afwijkende scoreboardrepo of de latere [live route](trainer/LIVE_ENDPOINTS.md). Vandaag gebruiken we standaard simulatie en uitsluitend synthetische oefendata.

**Loop je vast?** Ga met hulp van de trainer op een werkende laptop in een duo verder. Wissel bediener en reviewer. De trainer kan een vooraf geteste, goedgekeurde reserveomgeving aanbieden; een Codespace is geen verplichte tweede setup. Ben je eerder klaar? Doe de [git-opfrisser](exercises/ex00_start/GIT_OPFRISSER.md).

## Structuur

| Pad | Wat | Blok |
| --- | --- | --- |
| `exercises/ex00_start/` | Git-opfrisser (`GIT_OPFRISSER.md`) en eerste opdracht met Copilot | 0 |
| `llm.py`, `fixtures/` | Standaard simulatie; optionele live modelverbinding via `.env` | 3 |
| `exercises/product/` | Eén product voor een publiek, elk blok uitgebreid (`PRODUCT.md`, werkblad, begrippen) | 2 t/m 7 |
| `exercises/ex02_context/` | Bouwstenen: CSV-datastroom en JSON controleren | 2 |
| `exercises/ex03_agent/` | Bouw je eigen SQL-agent (`agent.py`), tools met read-only grens (`tools.py`) | aan het eind, als er tijd is |
| `evals/evals.py` | 8 gewone vragen en 5 moeilijke gevallen, inclusief prompt injection | aan het eind, als er tijd is |
| `exercises/ex04_opdrachtkaart/` | Opdrachtkaart, projectregels, skills.sh en gezamenlijke skill-review | 4 |
| `exercises/ex05_review/` | Werkende maar foute code reviewen en herstellen | 5 |
| `exercises/ex06_sprint/` | Drie tracks en drie extra keuzes | 6 |
| `exercises/ex07_rag/` | RAG: zoeken in de FAQ (`data/faq`) en antwoorden mét bron; route B van productversie 2 | 3 / 6 |
| `solutions/` | Uitwerkingen. Eerst zelf proberen! | |
| `traces/` | Uitgewerkte agent-trace, stap voor stap | 3 |
| `data/` | `warmtewinkel.db` (SQLite) en het script dat hem genereert | |
| `claim.py`, `scoreboard/` | Scoreboard: claims over oefenbewijs als GitHub-issue, telling via een Action | |

## Terminal: wat betekenen al die tekens?

Een commando bestaat uit een programma, een opdracht en opties: in `git commit -m "Eerste notitie"` is `git` het programma, `commit` de opdracht en `-m "Eerste notitie"` een optie met een waarde. Een optie heeft één streepje (kort, `-m`) of twee (lang, `--message`). Uitgebreide uitleg: [Deel 0 van de git-opfrisser](exercises/ex00_start/GIT_OPFRISSER.md).

| Teken of optie | Betekenis | Voorbeeld van vandaag |
| --- | --- | --- |
| `cd map` / `cd ..` | Ga een map in / één map terug (*change directory*) | `cd warmtewinkel-agentic-training` |
| `.` | Deze map | `code .` opent deze map in VS Code |
| `#` | Uitleg, wordt niet uitgevoerd | in de codeblokken hieronder |
| `"..."` | Tekst met spaties als één geheel | `git commit -m "Eerste notitie"` |
| `<...>` | Vul zelf in, zonder `< >` | `git restore <bestand>` |
| `--version` | Toon de geïnstalleerde versie | `git --version` |
| `-e`, `--id` (winget) | Precies deze naam; welk pakket | `winget install -e --id Git.Git` |
| `--clone` | Fork ook meteen naar je laptop halen | `gh repo fork … --clone` |
| `uv run` | Voer een Python-script uit met de juiste Python en pakketten | `uv run check_setup.py` |
| `--python 3.12` | Gebruik Python 3.12 | `uv run --python 3.12 check_setup.py` |
| `-A` | *all*: alle wijzigingen | `git add -A` |
| `-m` | *message*: de uitleg bij een commit | `git commit -m "..."` |
| `-c` | *create*: maak een nieuwe branch | `git switch -c fix-omzet` |
| `-u origin` | Onthoud dat deze branch naar jouw fork gaat | `git push -u origin fix-omzet` |
| `-v` | *verbose*: toon meer, hier de adressen | `git remote -v` |
| `--oneline -3` | Eén regel per commit, alleen de laatste drie | `git log --oneline -3` |
| `--mode`, `--only`, `--evidence`, `--agent` | Opties van onze eigen scripts; ze kiezen een variant | `data_flow.py --mode aggregate` |
| `-q` | *quiet*: minder uitvoer | `uv run pytest -q` |

## Git-spiekbriefje

Nog niet veel met git gewerkt? We leggen het in de opening uit; vanaf blok 4 gebruik je het veel. Deze acht commando's zijn genoeg voor vandaag.

| Commando | Wat het doet | Wanneer |
|---|---|---|
| `git pull upstream main` | Haal updates van de trainer op | Als de trainer zegt dat er iets is bijgewerkt |
| `git status` | Welke bestanden zijn gewijzigd? | Altijd als eerste |
| `git diff` | Wat is er precies veranderd, regel voor regel? | Vóór je een wijziging van een agent accepteert |
| `git add -A`, dan `git commit -m "uitleg"` | Leg de huidige stand vast | Vóór je een agent loslaat, en na elke stap die werkt |
| `git log --oneline -5` | De laatste vijf vastgelegde stappen | Om te zien wat er gebeurd is |
| `git revert <commit>` | Maak één commit ongedaan met een nieuwe commit | Als een wijziging fout blijkt (blok 5) |
| `git switch -c mijn-branch` | Maak een eigen kopie (branch) en ga erop werken | Bij de sprint |
| `git restore <bestand>` | Gooi niet-vastgelegde wijzigingen in een bestand weg | Als de agent een bestand verprutste |

De terminal in VS Code is PowerShell. Typ elk commando op een eigen regel en druk op Enter.

Vuistregel: **commit vóór bestandswijzigingen**. Git kan vastgelegde bestanden herstellen, geen verstuurde gegevens of externe acties. Een schone `git status` zegt niets over genegeerde bestanden of netwerkverkeer.

## Ochtend: lokale feedback, geen punten

```bash
uv run exercises/ex03_agent/agent.py "Hoeveel klanten heeft WarmteWinkel?"
uv run evals/evals.py --only 1 13       # eigen trace onderzoeken, geen claim
uv run llm.py                          # beschikbare simulatievragen
uv run pytest -q                       # tests
```

## Middag: vrijwillige competitie na de lunch

Alleen nieuw bewijs uit middagopdrachten telt. Geen punten voor setup, ochtendwerk of snelheid. Dezelfde begeleiding voor wie niet meedoet. Bekijk bewijs met een buur voordat je claimt; vermeld samenwerking in de toelichting.

```bash
uv run claim.py hello-world                              # verbinding testen, nul punten
uv run claim.py bug-caught --evidence "uitleg of link"
uv run claim.py independent-test --evidence "bron en controle"
uv run claim.py prod-review --evidence "drie ontbrekende productiestappen"
```

Claims worden GitHub-issues met je gebruikersnaam en toelichting, zichtbaar op het scoreboard. Andere middagclaims staan in `scoreboard/achievements.yaml`. Oude ochtendclaims zijn uitgeschakeld; ook bestaande issues daarvoor tellen niet mee.

**Live en simulatie zijn verschillend.** Copilot in VS Code is de live coding agent. De kleine Python-agent gebruikt `llm.py` met vaste scenario-antwoorden: de tools draaien echt, maar de modelantwoorden veranderen niet met je prompt. Scenario-evals meten implementatie en grenzen, geen modelkwaliteit. Vrije vragen stel je aan Copilot; exacte oefenvragen staan in `fixtures/scenarios.json`.

**Geen Copilot beschikbaar?** Werk in een duo. Zonder live agent kun je de lokale simulatie en `traces/` onderzoeken; benoem dat dit geen live AI-oefening is. De simulatie doet geen netwerkcalls; GitHub-claims en Copilot gebruiken wel internet.

**Modellen:** de trainer kiest vooraf één beschikbaar Anthropic- of OpenAI-model in Copilot. Vergelijk alleen als een tweede model al is toegestaan. `gpt-oss-20b` is het enige open-weight voorbeeld, zonder verplichte installatie. Claude Code is hooguit een korte demo op verzoek, binnen een bestaande case of buffer.

## Na de training

Blijf werken met Copilot in VS Code binnen je beschikbare licentie en limieten. Kies één kleine taak, één projectregel of skill en een onafhankelijke controle. Andere coding agents zijn optioneel; de geoefende werkwijze blijft hetzelfde.

## Later oefenen met een echt model

De simulatie blijft standaard. Met `LLM_MODE=live` en een OpenAI-compatible Chat Completions-endpoint in `.env` werken dezelfde agent-oefening en evals tegen een echt model, ook met vrije vragen. Meerdere endpointprofielen kunnen naast elkaar bestaan; je kiest er expliciet één. Er is geen automatische fallback. Zie [configuratie, trainerdemo en beperkingen](trainer/LIVE_ENDPOINTS.md).

Live antwoorden kunnen verschillen en injectiongedrag ligt dan niet vast. Gebruik uitsluitend oefendata, de read-only tools en voer live evals uit zonder `--claim`: die horen niet op het simulatiescoreboard. Een Copilot-licentie geeft niet vanzelf toegang tot een losse model-API.

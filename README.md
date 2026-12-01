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
- **Scoreboard:** `docs/scoreboard.html`

## Vooraf (±45–60 min, uiterlijk een week voor de training)

1. Installeer: [VS Code](https://code.visualstudio.com), [Git](https://git-scm.com),
   [uv](https://docs.astral.sh/uv/) (regelt Python voor je) en de [GitHub CLI](https://cli.github.com) (`gh`).
2. Haal de repo, inclusief de oefendata in `data/`, naar je laptop. Open een terminal en typ:

   ```bash
   gh auth login                                              # eenmalig: log in met je GitHub-account
   gh repo fork tho12/warmtewinkel-agentic-training --clone   # eigen kopie op GitHub + naar je laptop
   cd warmtewinkel-agentic-training
   git remote -v                                              # origin = jouw fork, upstream = trainer
   ```

   Nog nooit gecommit op deze laptop? Vertel git eenmalig wie je bent:

   ```bash
   git config --global user.name "Voornaam Achternaam"
   git config --global user.email "jij@voorbeeld.nl"
   ```

   Open daarna de map in VS Code (*File → Open Folder*). Wat er gebeurde: `fork` maakt een eigen kopie
   van de repo op jouw GitHub-account, `--clone` haalt die kopie naar je laptop.
   Heeft de trainer later iets bijgewerkt? Haal het op met `git pull upstream main`.

   Liever zonder `gh`? Klik op GitHub op **Fork** en typ dan
   `git clone https://github.com/<jouw-gebruikersnaam>/warmtewinkel-agentic-training.git`.
3. Er zijn **geen losse modelaccounts of API-sleutels** nodig. `.env` is optioneel voor scoreboardclaims en de [live route](trainer/LIVE_ENDPOINTS.md); de standaardroute heeft geen keys nodig. De trainer bevestigt je Copilot-toegang vooraf.
4. Open je oefenmap in VS Code. Gebruik uitsluitend de synthetische oefendata; geen echte klantbestanden.
5. **GitHub Copilot in VS Code:** meld je aan met het GitHub-account met de bevestigde Copilot-licentie.
   Open Copilot Chat en controleer dat **Agent** beschikbaar is. Houd handmatige goedkeuringen aan.
   Copilot CLI is niet nodig. De trainer bevestigt vooraf toegang, organisatiebeleid en gebruiksbudget.
   Installeer ook **Node.js 18+** voor de gezamenlijke skills.sh-oefening. We gebruiken CLI-versie `skills@1.5.0`, die Node 18 ondersteunt. Test `node --version` en `DISABLE_TELEMETRY=1 npx skills@1.5.0 --help`.
   De trainer test de installatie van één skill voor Copilot; deelnemers installeren die tijdens blok 4.
6. Draai `uv run check_setup.py`. Alles groen?
7. Vraag Copilot in VS Code: *"Draai `uv run check_setup.py --agent` en vertel me de uitkomst."*
   Hij moet het commando zelf uitvoeren. Daarmee claimt hij `setup-ok`, en weet de trainer dat je klaar bent.
8. Open je fork één keer in een **Codespace** (knop *Code → Codespaces*) en draai daar `uv run check_setup.py`.
   Dat is je uitwijk als je laptop op de dag niet meewerkt.

## Structuur

| Pad | Wat | Blok |
| --- | --- | --- |
| `exercises/ex00_start/` | Eerste opdracht met Copilot, na de rondvraag en de git-uitleg | 0 |
| `llm.py`, `fixtures/` | Standaard simulatie; optionele live modelverbinding via `.env` | 3 |
| `exercises/ex02_context/` | Modellen vergelijken in Copilot, CSV-datastroom en JSON controleren | 2 |
| `exercises/ex03_agent/` | Bouw je eigen SQL-agent (`agent.py`), tools met read-only grens (`tools.py`) | 3 |
| `evals/evals.py` | 8 gewone vragen en 5 moeilijke gevallen, inclusief prompt injection | 3 |
| `exercises/ex04_opdrachtkaart/` | Opdrachtkaart, projectregels, skills.sh en gezamenlijke skill-review | 4 |
| `exercises/ex05_review/` | Werkende maar foute code reviewen en herstellen | 5 |
| `exercises/ex06_sprint/` | Drie tracks en drie extra keuzes | 6 |
| `exercises/ex07_rag/` | RAG: zoeken in de FAQ (`data/faq`) en antwoorden mét bron | 3 (optioneel) / 6 |
| `solutions/` | Uitwerkingen. Eerst zelf proberen! | |
| `traces/` | Uitgewerkte agent-trace, stap voor stap | 3 |
| `data/` | `warmtewinkel.db` (SQLite) en het script dat hem genereert | |
| `claim.py`, `scoreboard/` | Scoreboard: claims over oefenbewijs als GitHub-issue, telling via een Action | |

## Git-spiekbriefje

Nog niet veel met git gewerkt? We leggen het in de opening uit; vanaf blok 4 gebruik je het veel. Deze acht commando's zijn genoeg voor vandaag.

| Commando | Wat het doet | Wanneer |
|---|---|---|
| `git pull upstream main` | Haal updates van de trainer op | Als de trainer zegt dat er iets is bijgewerkt |
| `git status` | Welke bestanden zijn gewijzigd? | Altijd als eerste |
| `git diff` | Wat is er precies veranderd, regel voor regel? | Vóór je een wijziging van een agent accepteert |
| `git add -A && git commit -m "uitleg"` | Leg de huidige stand vast | Vóór je een agent loslaat, en na elke stap die werkt |
| `git log --oneline -5` | De laatste vijf vastgelegde stappen | Om te zien wat er gebeurd is |
| `git revert <commit>` | Maak één commit ongedaan met een nieuwe commit | Als een wijziging fout blijkt (blok 5) |
| `git switch -c mijn-branch` | Maak een eigen kopie (branch) en ga erop werken | Bij de sprint |
| `git restore <bestand>` | Gooi niet-vastgelegde wijzigingen in een bestand weg | Als de agent een bestand verprutste |

Windows: gebruik in VS Code de terminal *Git Bash* of PowerShell 7. In de oude Windows PowerShell werkt `&&` niet; typ de commando's dan los na elkaar.

Vuistregel: **commit vóór bestandswijzigingen**. Git kan vastgelegde bestanden herstellen, geen verstuurde gegevens of externe acties. Een schone `git status` zegt niets over genegeerde bestanden of netwerkverkeer.

## Handige commando's

```bash
uv run exercises/ex03_agent/agent.py "Hoeveel klanten zijn er?"   # jouw agent
uv run evals/evals.py --claim                                     # evals op jouw agent, resultaat naar de groepsslide
uv run claim.py bug-caught --evidence "uitleg of link"             # punten claimen
uv run llm.py                                                     # beschikbare simulatievragen
uv run pytest -q                                                  # tests
```

**Live en simulatie zijn verschillend.** Copilot in VS Code is de live coding agent. De kleine Python-agent gebruikt `llm.py` met vaste scenario-antwoorden: de tools draaien echt, maar de modelantwoorden veranderen niet met je prompt. Scenario-evals meten implementatie en grenzen, geen modelkwaliteit. Vrije vragen stel je aan Copilot; exacte oefenvragen staan in `fixtures/scenarios.json`.

**Geen Copilot beschikbaar?** Werk in een duo. Zonder live agent kun je de lokale simulatie en `traces/` onderzoeken; benoem dat dit geen live AI-oefening is. De simulatie doet geen netwerkcalls; GitHub-claims en Copilot gebruiken wel internet.

**Modellen:** de trainer kiest vooraf één beschikbaar Anthropic- of OpenAI-model in Copilot. Vergelijk alleen als een tweede model al is toegestaan. `gpt-oss-20b` is het enige open-weight voorbeeld, zonder verplichte installatie. Claude Code is hooguit een korte demo op verzoek, binnen een bestaande case of buffer.

## Na de training

Blijf werken met Copilot in VS Code binnen je beschikbare licentie en limieten. Kies één kleine taak, één projectregel of skill en een onafhankelijke controle. Andere coding agents zijn optioneel; de geoefende werkwijze blijft hetzelfde.

## Later oefenen met een echt model

De simulatie blijft standaard. Met `LLM_MODE=live` en een OpenAI-compatible Chat Completions-endpoint in `.env` werken dezelfde agent-oefening en evals tegen een echt model, ook met vrije vragen. Meerdere endpointprofielen kunnen naast elkaar bestaan; je kiest er expliciet één. Er is geen automatische fallback. Zie [configuratie, trainerdemo en beperkingen](trainer/LIVE_ENDPOINTS.md).

Live antwoorden kunnen verschillen en injectiongedrag ligt dan niet vast. Gebruik uitsluitend oefendata, de read-only tools en voer live evals uit zonder `--claim`: die horen niet op het simulatiescoreboard. Een Copilot-licentie geeft niet vanzelf toegang tot een losse model-API.

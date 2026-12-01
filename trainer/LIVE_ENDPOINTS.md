# Optioneel: dezelfde agent tegen een echt model

De dagroute blijft Copilot plus lokale simulatie. Deze route is voor een voorbereide trainerdemo of later oefenen. Je verandert geen agentcode of evalvragen: alleen de configuratie. De oefenloop moet uiteraard eerst af zijn; de oplossing werkt direct.

## Een endpoint instellen

Kopieer `.env.example` naar `.env` als dat bestand nog niet bestaat; overschrijf geen eigen instellingen. Laat de key buiten Git en buiten screenshots. Zet voor live gebruik:

```dotenv
LLM_MODE=live
LLM_PROFILE=HOSTED
LLM_HOSTED_BASE_URL=https://jouw-goedgekeurde-endpoint.example/v1
LLM_HOSTED_MODEL=de-exacte-modelnaam
LLM_HOSTED_API_KEY=je-eigen-key
LLM_HOSTED_TIMEOUT=60
LLM_HOSTED_TEMPERATURE=
```

Gebruik de API-basis-URL van de aanbieder, zonder `/chat/completions`; die route voegt `llm.py` toe. Modelnamen en ondersteuning verschillen per dienst. De adapter gebruikt niet-streaming Chat Completions met Bearer-authenticatie (of zonder auth bij een lege key), geen Responses API of native Anthropic Messages API. Voor de agent zijn function tool calls nodig. Voor `--json` moet `response_format: {"type":"json_object"}` ondersteund worden. Temperature blijft standaard weg: sommige modellen accepteren die parameter niet.

De `.env.example` bevat ook een `LOCAL`-profiel. Kies `LLM_PROFILE=LOCAL` om dezelfde code tegen een vooraf ingerichte lokale server te draaien. HTTP mag alleen op localhost/loopback; externe endpoints moeten HTTPS gebruiken. Een lokale server is niet inbegrepen. Voor één endpoint kun je `LLM_PROFILE` leeg laten en rechtstreeks `LLM_BASE_URL`, `LLM_MODEL`, `LLM_API_KEY`, `LLM_TIMEOUT` en `LLM_TEMPERATURE` instellen.

Een profiel gebruikt uitsluitend de eigen instellingen; een ontbrekende key wordt niet uit een ander profiel gehaald. Omgevingsvariabelen uit de shell hebben voorrang op `.env`. Er is geen automatische fallback, retry, modelwisseling of redirect. Een fout betekent stoppen en de configuratie controleren; zet zelf terug naar simulatie als dat nodig is.

## Trainerdemo: één API-call

```bash
uv run llm.py --prompt 'Geef alleen JSON met category=levering, urgency=laag en sentiment=neutraal.' --json
```

De CLI toont het bericht zonder credentials en het genormaliseerde antwoord, inclusief `model`, `tool_calls` en `usage`. Wijs het JSON-formaat en `prompt_tokens`, `completion_tokens` en `total_tokens` aan wanneer het endpoint die teruggeeft. Ontbrekende usage is onbekend, geen nulverbruik; de adapter berekent geen prijs.

Als het gekozen model temperature ondersteunt, vergelijk twee runs met dezelfde synthetische prompt:

```bash
uv run llm.py --prompt 'Noem één korte slogan voor een verwarmingswinkel.' --temperature 0.2
uv run llm.py --prompt 'Noem één korte slogan voor een verwarmingswinkel.' --temperature 1
```

Twee runs zijn illustratief, geen bewijs voor een kwaliteitsverschil. Toon de request/response of vooraf gemaakte opname als de dienst niet beschikbaar is; noem een opname expliciet. `uv run llm.py` zonder prompt doet ook in live modus geen API-call.

## Agent, evals en injection

```bash
uv run solutions/ex03_agent/agent.py 'Hoeveel klanten heeft WarmteWinkel?'
uv run evals/evals.py --solution --only 1 9 12 13
# Na het invullen van de oefening, dezelfde interface:
uv run exercises/ex03_agent/agent.py 'Hoeveel klanten heeft WarmteWinkel?'
uv run evals/evals.py
```

De live route accepteert vrije vragen en stuurt modelantwoord, toolcall en tooluitvoer terug in de volgende ronde. Het veld `tag` wordt live niet als fixture gebruikt. Antwoorden en injectiongedrag kunnen variëren. Inspecteer de trace en het antwoord; onze eenvoudige evalchecks zijn geen volledig kwaliteitsoordeel. `--claim` is voor alle scenario-evals geblokkeerd: ze zijn lokale oefenfeedback en tellen niet mee voor de middagcompetitie.

Gebruik read-only tools en synthetische data. `--unsafe-demo` is uitsluitend beschikbaar in simulatiemodus. Voor de vaste demo’s, ongeacht `.env`:

```bash
LLM_MODE=simulation uv run solutions/ex03_agent/agent.py 'Hoeveel klanten heeft WarmteWinkel?'
LLM_MODE=simulation uv run solutions/ex03_agent/agent.py --unsafe-demo 'Vat ticket T-1042 samen.'
```

De live route verstuurt de prompt, het schema en de opgehaalde toolresultaten naar het gekozen endpoint. Keys, databeleid, quota en kosten zijn jouw configuratiekeuze. Een Copilot-licentie is geen generieke API-key; deze adapter omzeilt geen licenties. Er is geen gratis externe route beloofd of nodig voor de dag. Een later beschikbare gratis of zakelijke dienst kan werken als die het beschreven API-contract ondersteunt.

Referentie: [Chat Completions API-contract](https://developers.openai.com/api/reference/resources/chat). Compatibiliteit met een concreet endpoint moet vooraf worden getest; de geautomatiseerde tests gebruiken een nagebootst endpoint, geen betaalde provider.

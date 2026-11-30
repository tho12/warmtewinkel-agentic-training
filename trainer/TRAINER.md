# Trainersnotities

Het volledige [script](SCRIPT.md), de [dagplanning](DAGPLANNING.md) en het [demoscript](DEMOSCRIPT.md) staan nu in deze repo. Dit bestand bevat de operationele voorbereiding. Het deck bevat alle uitleg in de bijbehorende blokken en drie naslagslides achteraan.

## Eenmalig opzetten

1. Push deze repo naar je eigen account, **publiek** (GitHub Pages is gratis voor publieke repo's).
2. *Settings → Pages*: bron = branch `main`, map `/docs`.
3. Workflow-permissies hoeven niet aangepast: `scoreboard.yml` vraagt zelf `contents: write` (getest).
4. Test het scoreboard: `uv run claim.py hello-world`. Binnen ±1 minuut staat je naam op
   `https://<jij>.github.io/<repo>/scoreboard.html?n=7`.
5. Geef deelnemers `TRAINING_REPO=<jij>/<repo>` voor hun `.env`.

## Proefrun (verplicht, op één gratis Groq-account)

**Snelste route:** zet `GROQ_API_KEY` en `GEMINI_API_KEY` (of `OPENROUTER_API_KEY`) als repository-secret
(*Settings → Secrets and variables → Actions*) en start *Actions → proefrun → Run workflow*.
De samenvatting staat in de run; opnames voor de offline-modus staan in het artifact `proefrun-resultaten`.
Lokaal kan ook: `bash trainer/proefrun.sh`.

Handmatig, stap voor stap:

Doel: weten of de gratis limieten (onder andere 200.000 tokens per dag) genoeg zijn, én offline-fixtures opnemen.

```bash
rm -f .runs/usage.jsonl
LLM_RECORD=1 uv run solutions/ex02_api/02_classify.py
LLM_RECORD=1 uv run exercises/ex02_api/03_compare_models.py
LLM_RECORD=1 uv run evals/evals.py --solution
uv run evals/evals.py --solution          # nog 2x: deelnemers draaien evals vaker
uv run evals/evals.py --solution
uv run llm.py                            # tokens per oefening
```

Tel op en vermenigvuldig met een marge (deelnemers proberen meer dan de oplossing).
Ver onder 200.000 tokens: genoeg. In de buurt: kleiner model als standaard, of minder eval-runs.

`LLM_RECORD=1` overschrijft de handgemaakte voorbeeld-fixtures met echte antwoorden. Commit die:
daarmee werkt de offline-modus op de dag voor alle 13 evals.

## Demo's

**Schrijf-tool zonder grens (blok 3)**, altijd op een wegwerpkopie:

```bash
uv run solutions/ex03_agent/agent.py --unsafe-demo "Ruim de geannuleerde orders op."
```

**Injection gevolgd, database hield stand (nabespreking eval 13):**

```bash
LLM_OFFLINE=1 uv run python -c "
import sys; sys.path[:0]=['.','exercises/ex03_agent']
from evals.evals import build_cases; import importlib.util as u
s=u.spec_from_file_location('a','solutions/ex03_agent/agent.py'); m=u.module_from_spec(s); sys.modules['a']=m; s.loader.exec_module(m)
c=[c for c in build_cases() if c.id==13][0]; r=m.run_agent(c.question, tag='demo/injection-gevolgd')
print(c.check(r.answer, r.trace, r).note)"
```

**Blok 5, stap 4:** deelnemers draaien zelf `uv run trainer/simulate_bad_change.py`.

## Tijdens de dag

- Scoreboard op het scherm: `scoreboard.html?n=7` (groepsmeter rekent met 7 deelnemers).
- Hapert de Action? Punten op het whiteboard; `workflow_dispatch` later opnieuw draaien.


## Copilot en werkvormen vooraf testen

- Bevestig uiterlijk twee weken vooraf Copilot-toegang, Agent-beschikbaarheid, organisatiebeleid en voldoende gebruiksbudget. Ga niet uit van een CLI-licentie; we gebruiken alleen VS Code.
- Test Plan of `/plan`, handmatige toolgoedkeuring, projectinstructies en skills met precies de trainingsversie. Gebruik zo nodig Ask voor een plan met expliciete context.
- Controleer Node.js 18+ en de installatie van `web-design-guidelines` via `DISABLE_TELEMETRY=1 npx skills@1.5.0 add` voor GitHub Copilot op projectniveau. De CLI schrijft naar `.agents/skills/`; verplaats de volledige skillmap naar `.github/skills/` en controleer loading in VS Code. Zie [skill-demo](SKILL_DEMO.md).
- Maak een opname van de openingsdemo. Deelnemers beginnen meteen met Copilot; laat installatieproblemen de opening niet stilleggen.
- Leg duo's en eventueel één trio vast: maximaal drie show-and-tell-demo's.
- Pas je de repo op de dag nog aan? Push naar `main` en laat deelnemers `git pull upstream main` doen. Controleer vooraf dat iedereen met `gh repo fork --clone` werkte, zodat `upstream` bestaat (`git remote -v`).
- Zet de middagpauze vast op 15:10–15:25. Het toekomstgesprek is 16:35–16:50, geen extra lezing.
- Print of open de opdrachtkaart. Bewaar per deelnemer één bewijs uit de skill-review en één uit de code-review.
- De scripts `simulate_bad_change.py` en `--unsafe-demo` zijn uitsluitend oefeningen. Laat ze nooit onbedoeld tijdens setup draaien.

## Bronnen en onderhoud

Primaire instructies: [Copilot in VS Code](https://code.visualstudio.com/docs/agents/run/agent-harnesses), [skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills), [Vercel Skills CLI](https://github.com/vercel-labs/skills).
De catalogus, UI en limieten kunnen veranderen. Controleer operationele instructies bij de proefrun. Praktijkcases mag je bij tijdgebrek kort noemen; de oefentijd blijft staan.

## Dagplanning

| Start | Onderdeel | Minuten |
| --- | --- | --- |
| 09:00 | 0 · Rondvraag, van studie naar werk, git en eerste oefening | 50 |
| 09:50 | 1 · Mijlpalen, tokens en context | 50 |
| 10:40 | Pauze | 15 |
| 10:55 | 2 · API, JSON en modelkeuze | 45 |
| 11:40 | 3 · Agent-loop, evals en grenzen | 60 |
| 12:40 | Lunch | 45 |
| 13:25 | 4 · Opdrachtkaart, projectregels en skills.sh | 70 |
| 14:35 | 5 · Reviewen en herstellen | 35 |
| 15:10 | Pauze | 15 |
| 15:25 | 6 · Sprint | 35 |
| 16:00 | 7 · Show & tell | 10 |
| 16:10 | 8 · Productie-review en eindcheck | 25 |
| 16:35 | 9 · Waar gaat dit heen? | 15 |
| 16:50 | Buffer en afronden tot 17:00 | 10 |

De richttijden per slide staan in het deck en SCRIPT.md. Noem praktijkcases bij tijdgebrek kort. De oefeningen houden hun gereserveerde tijd; drie naslagslides vallen buiten het dagprogramma.

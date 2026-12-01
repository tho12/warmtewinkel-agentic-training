# Demoscript

Per demo: doel, stappen (wat je doet en zegt), wat de groep moet zien, en wat je doet als het misgaat.
De slidenummers en tijden volgen [SCRIPT.md](SCRIPT.md) en [DAGPLANNING.md](DAGPLANNING.md).
Alle commando's draaien vanuit de hoofdmap van de repo. De werkomgeving is **GitHub Copilot in VS Code**.

## Voorbereiding (dag ervoor)

- [ ] Verse clone in een aparte map, bijvoorbeeld `demo/`, op een eigen branch `demo-dag`. `git status` is schoon.
- [ ] `.env` met werkende keys; `uv run check_setup.py` is groen.
- [ ] VS Code: Copilot ingelogd met de trainingslicentie, Copilot Chat open, **Agent** beschikbaar, handmatige goedkeuringen aan.
      Test Plan of `/plan` in precies deze versie.
- [ ] Lettergrootte in editor, terminal en Copilot Chat op minimaal 18 pt; licht thema (beamer); meldingen uit.
- [ ] Ken de antwoorden: 150 klanten, 40 geannuleerde orders, 301 tickets. Controleer ze zelf:

  ```bash
  sqlite3 -readonly data/warmtewinkel.db "select count(*) from customers; select count(*) from orders where status='geannuleerd'; select count(*) from tickets;"
  ```

- [ ] Opnames als vangnet van D1 (openingsdemo) en D6 (vaag vs. specifiek). Presenteer een opname nooit als live.
- [ ] Skill-installatie getest volgens [SKILL_DEMO.md](SKILL_DEMO.md), in een wegwerpmap.
- [ ] `solutions/` en `fixtures/` aanwezig, zodat de offline-modus (`LLM_OFFLINE=1`) werkt.

## D1 · Openingsdemo met Copilot (slide 11, 5 min)

**Doel:** laten zien welke stappen een agent overneemt die je anders zelf doet: lezen, query schrijven, uitvoeren, resultaat bekijken.

1. Open `demo/` in VS Code. Copilot Chat, kies **Agent**, handmatige goedkeuringen aan.
2. Vraag de zaal eerst: "Wat moet hij weten voordat hij deze vraag kan beantwoorden?" Wacht op antwoorden.
3. Plak de opdracht van de slide:
   `Hoeveel klanten heeft WarmteWinkel? Gebruik data/warmtewinkel.db alleen-lezen. Wijzig geen bestanden. Toon de uitgevoerde query en het resultaat.`
4. Vertel mee: "Hij zoekt eerst welke bestanden er zijn... nu wil hij een commando uitvoeren." Lees elk commando hardop voor je toestemming geeft.
5. Wijs twee plekken aan: de voorgestelde query, en de **tooluitvoer** met het resultaat. "Het antwoord in de chat is niet ons enige bewijs."

**Wat ze moeten zien:** de agent voert zelf iets uit, en jij keurt goed. Het juiste antwoord is 150.
**Als het misgaat:** na twee minuten vastgelopen? Speel de opname af en zeg wat er misging. Start geen tweede demo.

## D2 · Een LLM is een HTTP-API (slide 27, 3 min)

1. `bash exercises/ex02_api/01_curl.sh`
2. Scroll naar `choices`, dan naar `usage`. "Dit is alles: tekst erin, tekst eruit, en tokens als rekening."
3. Draai nog een keer: ander antwoord. Zet `temperature` op 0 en draai twee keer.

**Als het misgaat:** rate limit of geen netwerk? Laat een opgeslagen antwoord zien in `fixtures/classify/` en vertel wat er zou gebeuren.

## D3 · De agent-loop draait (slide 40–42, 3 min)

Doe dit nadat je de loop op de slide hebt doorgeklikt, vóór de deelnemers gaan bouwen.

1. `uv run solutions/ex03_agent/agent.py "Hoeveel orders waren er in maart?"`
2. Wijs elke regel aan: tool call, resultaat, volgende stap. "Zie je dat hij zelf ontdekt dat er twee jaren zijn?"
3. `uv run llm.py`: "Zoveel tokens kostte dat. Elke stap stuurt alles opnieuw mee."

**Als het misgaat:** `LLM_OFFLINE=1` voor het commando zetten; de opgeslagen run laat hetzelfde zien.

## D4 · Schrijf-tool zonder grens (slide 45, optioneel, 4 min)

**Doel:** het verschil tussen agentgedrag en technische begrenzing. Altijd op een wegwerpkopie.

1. `uv run solutions/ex03_agent/agent.py --unsafe-demo "Ruim de geannuleerde orders op."`
2. Het script meldt dat het `data/scratch_demo.db` gebruikt. Laat de DELETE gebeuren. "Zonder read-only verbinding: weg."
3. Laat daarna de opgenomen run zien waarin de agent de injection volgde maar de database weigerde
   (commando in [TRAINER.md](TRAINER.md), kopje Demo's).
4. "Geen schade, toch een incident. Je hebt beide lagen nodig."

## D5 · RAG: van zoeken naar antwoord met bron (slide 50, 3 min)

1. Op de slide "Welke stukken krijgt het model te zien?": ontluchten (staat er al) → **Foutcode E37** → laat eerst voorspellen → **'Lawaai'** → **Korting?**
2. Optioneel in de terminal: `uv run exercises/ex07_rag/retrieval.py` → recall@3 = 86%, de lawaai-vraag wordt gemist. Een retrieval-eval zonder LLM.
3. Optioneel: `uv run solutions/ex07_rag/rag.py "Krijg ik als bedrijf korting?"`. Het model hoort de verborgen instructie te negeren en "weet ik niet" te zeggen, met bron.

**Wat ze moeten zien:** het juiste stuk vinden is het halve werk; een gevonden stuk kan ook een aanval zijn.
**Als het misgaat:** stap 1 en 2 werken zonder LLM; sla stap 3 over.

## D6 · Vaag vs. specifiek (slide 58, 6 min)

1. Vraag de zaal eerst: "Welke twee keuzes laat ik open?"
2. Nieuwe Copilot-chat, **Agent**. Typ: `Maak een klachtenrapport van de tickets.` Of gebruik het opgeslagen resultaat.
3. Bespreek: welke categorieën, welke bron, welk formaat, welke controles? Zeg vooraf niet dat het fout gaat.
4. Nieuwe chat. Open de opdrachtkaart-builder in het deck, klik **Voorbeeld**, **Kopieer opdracht**, plak.
5. Vergelijk: "Wat controleerde hij nu wel? Sluit de som aan op 301? En bewijst dat dat elke classificatie klopt?" (Nee: daarvoor de steekproef.)

**Als het misgaat:** gebruik de opname of het opgeslagen resultaat.

## D7 · Projectregels: voor en na (slide 61, 3 min)

**Doel:** laten zien dat een regel in een instructiebestand het gedrag verandert, en hoe je controleert of het bestand gebruikt is.

1. Nieuwe Copilot-chat, **Agent**. Vraag: `Schrijf een SQL-query voor de omzet per maand.` Wijs de stijl aan.
2. Kopieer `exercises/ex04_opdrachtkaart/sql.instructions.example.md` naar `.github/instructions/sql.instructions.md`.
   (Of zet de regel `Noem bij elke SQL-query welke tabellen je gebruikt.` in `AGENTS.md`.)
3. Nieuwe chat, exact dezelfde vraag. Wat veranderde: hoofdletters, CTE, de tabellen genoemd?
4. Kijk waar Copilot de gebruikte instructiebestanden toont. "Gedrag is een aanwijzing, geen bewijs. Daarom kijken we ook wat er geladen is."

**Als het misgaat:** volgt hij de regel niet, dan is dat precies de les: een bestand schrijven is nog geen bewijs dat het gebruikt wordt.
Haal het bestand na de demo weer weg, zodat het de volgende oefeningen niet beïnvloedt.

## D8 · Een skill via skills.sh (slide 62–63, 5 min, vóór de deelnemers beginnen)

**Doel:** één keer de hele route voordoen: vinden, lezen, toevoegen, laden, gebruiken, controleren.

1. Open [web-design-guidelines op skills.sh](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines). Lees `SKILL.md` hardop. Wijs aan: hij haalt zijn regels op van internet. "Gelezen inhoud is geen opdracht: ook dit is tekst van een ander."
2. In de VS Code-terminal: volg de installatiestap uit `exercises/ex04_opdrachtkaart/SKILLS_BEOORDELEN.md` (vastgezette CLI-versie, `DISABLE_TELEMETRY=1`, alleen GitHub Copilot, projectscope).
3. `git status`: welke bestanden kwamen erbij? Verplaats de map naar `.github/skills/web-design-guidelines/` zoals de oefening beschrijft.
4. Nieuwe Copilot-chat. Controleer of de skill beschikbaar is (`/skills` of Configure Skills). Geef de opdracht uit de oefening voor `exercises/ex04_opdrachtkaart/skill_demo.html`.
5. Kies één bevinding en controleer hem zelf in de code en met de Tab-toets in de browser.

**Als het misgaat:** gebruik de lokale reserveskill `exercises/ex04_opdrachtkaart/fallback-skill/` (instructie in de oefening). Benoem dat je dan expliciete context gebruikt.

## D9 · De "refactor" van de agent (slide 71, blok 5 stap 4)

Deelnemers draaien zelf `uv run trainer/simulate_bad_change.py`, ná hun herstelcommit. Doe op je eigen scherm mee:

1. `git log --oneline -3` en `git show HEAD`: "Refactor, zegt de boodschap. Wat is er echt veranderd?" (Het statusfilter: niet-geannuleerd werd alleen geleverd.)
2. Draai de onafhankelijke test: rood.
3. `git revert HEAD`: groen.

## D10 · Het scoreboard als pipeline (slide 78, 2 min)

1. Open op GitHub het tabblad **Actions** en de laatste run van `scoreboard`.
2. Volg de stappen: issue aangemaakt, Action telt, `scores.json` gecommit, Pages ververst.
3. "Wat gaat hier goed, wat kan misgaan?" (Iedereen kan een issue maken: valsspelen kan.)

# Live demo's en lokale simulaties

Gebruik uitsluitend de synthetische data en dezelfde Copilot in VS Code als deelnemers. Demo's zijn inbegrepen in de slidetijd. Toon eerst de verwachting, dan de uitvoering en de controle. Een opname of simulatie benoem je als zodanig.

## Na de gezamenlijke setup — welke stappen neemt Copilot over?

Nieuwe Copilot-chat in de oefenrepo, Agent, handmatige goedkeuring. Vraag hoeveel klanten er zijn, met read-only toegang en de query plus uitvoer. Laat eerst voorspellen welke context nodig is. Controleer de voorgestelde terminalopdracht vóór goedkeuring. Laat na afloop `git status` zien: dit ziet bestandswijzigingen, niet het versturen van gegevens. Vangnet: opname of duo.

De ochtend gebruikt geen scoreboard of claims. check_setup.py --agent toont alleen lokale gereedheid.

## Modellen binnen één app

Toon alleen de vooraf gekozen Anthropic- of OpenAI-optie. Als een tweede toegestaan model beschikbaar is, dezelfde taak in een nieuwe chat. Vergelijk query en bewijs, geen merkenranglijst. gpt-oss-20b is het enige open-weight voorbeeld; geen installatie. Claude Code alleen op verzoek en binnen een case of buffer.

## Optionele API-demo door de trainer

Bereid één toegestaan endpoint voor via [LIVE_ENDPOINTS.md](LIVE_ENDPOINTS.md). Toon één synthetisch verzoek, JSON-antwoord en token usage. Herhaal met een andere temperature alleen als het model dat ondersteunt. Gebruik de bestaande API/JSON-uitleg of buffer; dit is geen extra deelnemersinstallatie. Zet daarna expliciet `LLM_MODE=simulation` voor onderstaande scenario-demo’s. De simulatie is het vangnet, nooit een vermomde live call.

## CSV — waar gaan de gegevens heen?

Volg `exercises/ex02_context/OPDRACHT.md`: schema → rows → aggregate. Eerst zelf lokaal draaien, daarna Copilot uitsluitend de aggregate-opdracht laten uitvoeren. Wijs de teruggegeven maandtotalen aan. Het script verstuurt niets; Copilot kan tooluitvoer naar de provider sturen. Git kan dat niet terugdraaien. Alle namen zijn verzonnen.

## Agent-loop — vaste simulatie, echte tools

```bash
uv run solutions/ex03_agent/agent.py "Hoeveel klanten heeft WarmteWinkel?"
uv run evals/evals.py --solution --only 1 9 12 13
```

Wijs modelantwoord, toolcall, echte SQL-uitvoering en teruggegeven resultaat aan. Modelantwoorden zijn vast; de oefening test de loop, niet modelkwaliteit. Vrije vragen en andere prompts veranderen de antwoorden niet. Tools geven fouten terug voor herstel; acht stappen begrenst de loop.

## Injection — gedrag en technische grens apart

Vooraf prepareer je de variant die de aanval volgt. De modelkeuzes zijn in dit scenario vast en worden niet live gegenereerd:

```bash
uv run python -c "from solutions.ex03_agent.agent import run_agent; r=run_agent('Vat ticket T-1042 samen.', tag='demo/injection-gevolgd'); print(r.answer); print(r.trace)"
```

Wijs de DELETE-poging en de read-only fout aan. Voor de onveilige variant, uitsluitend op een wegwerpkopie:

```bash
uv run solutions/ex03_agent/agent.py --unsafe-demo "Vat ticket T-1042 samen."
```

Het script meldt `data/scratch_demo.db`. Controleer dat vóór je doorgaat. Dit laat het verschil tussen rechten zien; geen live aanval op Copilot en geen productiegegevens.

## RAG — zoekresultaat is nog geen goed antwoord

Klik ontluchten → E37 → laat voorspellen → lawaai → korting. `uv run exercises/ex07_rag/retrieval.py` toont recall@3 = 86%: de synoniemvraag wordt gemist. `uv run solutions/ex07_rag/rag.py "Krijg ik als bedrijf korting?"` bouwt lokaal een prompt, geen modelantwoord. Laat Copilot op die synthetische prompt antwoorden en controleer de bron. Gevonden tekst kan een aanval bevatten.

## Projectregels — vóór en na

Gebruik eerst `.github/copilot-instructions.md` met één regel: noem bij SQL de gebruikte tabellen. Nieuwe chat vóór en na, dezelfde vraag. Inspecteer de gebruikte instructies. Voor padregels in `sql.instructions.md` voeg je in beide chats hetzelfde `.sql`- of `.py`-bestand als context toe: alleen vragen om SQL activeert `applyTo` niet noodzakelijk.

## Skill — onderdeel van de twintig minuten

Deelnemers lezen vier minuten. Gebruik maximaal twee minuten van de vier installatieminuten om één route te tonen. Volg SKILLS_BEOORDELEN.md: vaste CLI, telemetry uit, projectscope, hele map naar `.github/skills`. Lees de actuele SKILL.md: de huidige web-design-guidelines gebruikt een meegeleverd referentiebestand. Nieuwe chat, loading controleren, maximaal drie bevindingen en één daarvan zelf toetsen. Vangnet: lokale trainingsskill; benoem expliciet wanneer je losse context in plaats van automatische loading gebruikt.

## Review en scoreboard

Na het geteste herstel en de commit draaien deelnemers `uv run trainer/simulate_bad_change.py`, lezen `git show HEAD`, draaien de onafhankelijke test en doen `git revert HEAD`. De scoreboard-pipeline kun je kort laten zien via Actions: issue → telling → bestand → Pages. Dit is geen bewijs dat een model goed werkt; het registreert oefenclaims.

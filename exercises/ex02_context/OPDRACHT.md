# Modellen, gegevens en controle in dezelfde app

Alles gebeurt met Copilot in VS Code. Geen losse modelaccounts of API-sleutels. De trainer kiest vooraf een beschikbaar Anthropic- of OpenAI-model voor de groep. Een model wisselen gebeurt in dezelfde Copilot-chatinterface; een Copilot-licentie is geen losse API-key.

## Modelkeuze — zes minuten

Gebruik een nieuwe chat en dezelfde afgebakende opdracht als in de opening. Vraag eerst om een plan: welke tabellen en controle zijn nodig voor het aantal geannuleerde orders? Laat daarna uitvoeren, met handmatige goedkeuring. Noteer gekozen model, taak, query, resultaat en één eigen controle.

Alleen als de eerste controle klaar is en twee goedgekeurde modellen beschikbaar zijn: vergelijk een Anthropic- en OpenAI-model op exact dezelfde taak en context. Vergelijk bewijs en bruikbaarheid, niet alleen schrijfstijl. Anders herhaal je de taak met hetzelfde model: variatie is ook leerzaam. Dit kleine experiment is geen ranglijst of benchmark. Geen modeltoegang? Werk in een duo.

## Waar gaat mijn CSV heen? — tien minuten

Alle namen en adressen in `klanten_synthetisch.csv` zijn verzonnen. Gebruik nooit echte klantbestanden in deze oefening.

1. Bekijk de kolommen. De taak is omzet per maand berekenen, zonder geannuleerde orders. Welke kolommen zijn daarvoor nodig? (Twee minuten.)
2. Draai zelf in de terminal, dus eerst buiten Copilot:

   ```bash
   uv run exercises/ex02_context/data_flow.py --mode schema
   uv run exercises/ex02_context/data_flow.py --mode rows
   uv run exercises/ex02_context/data_flow.py --mode aggregate
   ```

   Vergelijk de drie mogelijke payloads. Het script verstuurt niets. Schema's en totalen kunnen bij echte klanten ook vertrouwelijk zijn. (Drie minuten.)
3. Laat Copilot nu **alleen** het aggregate-commando uitvoeren. Bekijk de terminaluitvoer die de agent terugkrijgt. Dat zijn de maandtotalen, niet de namen. Als je een cloudagent uitvoer laat lezen, kan die uitvoer naar de provider gaan, ook al blijft het CSV-bestand lokaal. Een prompt die verder lezen verbiedt is geen technische toegangslimiet. (Drie minuten.)
4. Spreek af: wie verwerkt dit, wat wordt bewaard, wordt het voor training gebruikt en wie kan erbij? Welke extra afspraken en technische grenzen zijn nodig voor echte klantdata? (Twee minuten.)

Zelf controleren: januari = 150,50; februari = 250,00. Een aggregate is niet automatisch anoniem. Kleine groepen en koppelingen kunnen personen herkenbaar maken.

## JSON laten maken en onafhankelijk controleren — tien minuten

Geef Copilot de synthetische tickettekst: **“Mijn bestelling is niet aangekomen. Kunnen jullie de leverdatum controleren?”** Vraag alleen een JSON-object met `category`, `urgency`, `sentiment`. Toegestane waarden staan in `validate_json.py`. Laat het antwoord opslaan in `ticket-label.json` in je eigen fork, zonder de validator te wijzigen.

```bash
uv run exercises/ex02_context/validate_json.py ticket-label.json
```

Lees het ticket zelf: past de categorie? Moet urgentie laag of middel zijn, en volgens welke afspraak? Er is geen verborgen enig juist sentiment. Vormvalidatie en inhoudelijke beoordeling zijn verschillende controles. Probeer ook expres een verkeerd label en een JSON-lijst: wordt de fout zichtbaar? Bekijk daarna `git diff` en `git status`.

Timing JSON: vier minuten maken, drie minuten vorm controleren, drie minuten betekenis en één ongeldige invoer bespreken. Geen punten; het gaat om de controle kunnen uitleggen.

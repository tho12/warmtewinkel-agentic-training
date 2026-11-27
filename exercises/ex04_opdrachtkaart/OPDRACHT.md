# Blok 4: een goede opdracht geven + context

## Stap 1. Vaag vs. specifiek (live, trainer)

De trainer draait dezelfde taak twee keer: één keer vaag, één keer met de ingevulde voorbeeldkaart uit
`OPDRACHTKAART.md`. Let op: wat controleert de agent in de tweede versie wél?

## Stap 2. Jouw opdrachtkaart (15 min, in duo's)

Kies een kleine wijziging in deze repo, bijvoorbeeld:

- een functie `tickets_per_week()` met een test;
- het klachtenrapport uit het voorbeeld;
- een check in `exercises/ex02_api/02_classify.py` die ook lege tickets afvangt.

1. Vul een kopie van `OPDRACHTKAART.md` in.
2. Laat je agent eerst een **plan** maken (plan mode in Copilot of OpenCode). Beoordeel het plan.
3. Laat hem uitvoeren. Controleer met punt 4 van je kaart.
4. Ruil kaarten met het andere duo: is die van hen duidelijk genoeg voor iemand anders?

## Stap 3. Context die blijft: AGENTS.md (10 min)

Welke regels moest je in stap 2 herhalen of achteraf corrigeren? Die horen in `AGENTS.md`
in de root van de repo. Kijk naar `AGENTS.example.md` voor de vorm, en schrijf je eigen versie.

**Controleer of hij echt geladen wordt.** Een bestand schrijven is nog geen bewijs.
Zet er een herkenbare regel in, bijvoorbeeld *"Noem bij elke SQL-query welke tabellen je gebruikt."*
Start een **nieuwe sessie** en kijk of de agent die regel volgt.

## Stap 4. Skills (optioneel, of in het Skill-bouwer-track)

Een skill is een map met een `SKILL.md` (instructies) en eventueel scripts, die de agent laadt
als hij relevant is. Zie `AGENTS.example.md` onderaan voor een mini-voorbeeld.

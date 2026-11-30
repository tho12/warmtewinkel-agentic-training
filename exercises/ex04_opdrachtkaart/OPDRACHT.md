# Opdrachtkaart, projectregels en skills

Gebruik voor alle stappen GitHub Copilot in VS Code. Open de hoofdmap van je fork.

## 1 Een kleine wijziging met een opdrachtkaart

Kies één taak: `tickets_per_week()` met een test, een klein klachtenrapport, of een controle op lege tickets.
Vul `OPDRACHTKAART.md` in of gebruik de builder in het deck. Geef expliciet aan welke bestanden bij de taak horen.

Laat Copilot eerst een plan maken via Plan of `/plan`. Als die optie ontbreekt, gebruik Ask met de relevante bestanden als context. Beoordeel de scope; ga daarna naar Agent om uit te voeren.
Handmatige goedkeuringen blijven aan. Bekijk commando's en wijzigingsvoorstellen; een instructie is geen technische begrenzing.

Dertien minuten werken, daarna twee minuten vergelijken: welke aanname moest je verduidelijken? Wat bewijst jouw controle?

## 2 Eén projectregel testen

Neem acht minuten. Schrijf één nuttige projectafspraak in `AGENTS.md` in de hoofdmap, bijvoorbeeld:

> Noem bij elke SQL-query de gebruikte tabellen.

Start een nieuwe sessie en test met een kleine databasevraag. Bekijk waar mogelijk de gebruikte instructiebestanden. Gedrag alleen bewijst niet dat het bestand automatisch geladen is. Laat het zo nodig expliciet lezen en noteer het verschil. Voorbeeld: `AGENTS.example.md`.

## 3 Iedereen gebruikt een skill

Volg `SKILLS_BEOORDELEN.md`. We gebruiken gezamenlijk Vercels catalogus **skills.sh**, voegen één skill toe voor GitHub Copilot en passen die toe op `skill_demo.html`.
Deze stap is verplicht; zelf een skill schrijven of een skill voor je eigen rol zoeken is verdieping in de sprint.

## 4 Nabespreking

Laat je buur zien: één instructie uit de skill, één bevestigde bevinding, één controle die jij zelf uitvoerde. Noteer wat de skill niet controleert.

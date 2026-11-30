# Trainerhulp voor de skill-oefening

Test de installatie één week vooraf en vlak voor de training met GitHub Copilot in VS Code. De catalogus is live; noteer de gebruikte versie of commit van de skill en bewaar zo nodig een toegestane lokale kopie met licentie. De ingebouwde uitwijk is onze eigen oefenskill.

De oefenpagina bevat bewust:

- Een invoerveld zonder gekoppeld label. De placeholder is geen label.
- Een klikbare div die niet vanzelf focus krijgt of als knop op Enter/Spatie werkt. Laat deelnemers dit met Tab testen.
- Lichtgrijze tekst op wit. Laat contrast meten als de agent een precieze ratio claimt.
- Een tabel met uitsluitend td-cellen, zonder th-koppen.

Je vraagt maximaal drie bevindingen. Niet elke skill of run vindt dezelfde drie. Laat deelnemers één bevinding bewijzen; beoordeel niet uitsluitend op overeenkomst met deze lijst.

De lokale uitwijk staat buiten de actieve skillmappen, zodat hij niet onbedoeld al meedoet. Laat deelnemers hem pas kopiëren als dat nodig is.

Openingsdemo: laat Copilot het aantal klanten opzoeken met een read-only verbinding. Controleer zelf vóór de dag de aantallen met SQLite. Gebruik de opname als de live demo vastloopt; presenteer een opname niet als live uitvoering.

## Node en installatiemap

Gebruik Node.js 18 of hoger. De oefening pint `skills@1.5.0`, omdat nieuwere versies Node 22.20 kunnen vereisen. Zet `DISABLE_TELEMETRY=1` voor het npx-commando; volg [de oefening](../exercises/ex04_opdrachtkaart/SKILLS_BEOORDELEN.md).

Getest in een tijdelijke projectmap met Node 18.20.8: de CLI installeert voor `github-copilot` in `.agents/skills/web-design-guidelines/`. Verplaats de hele map naar `.github/skills/web-design-guidelines/`, de gedocumenteerde projectlocatie voor de Copilot-harness in VS Code. Laat één exemplaar staan. Oudere Local-sessies ondersteunen ook `.agents/skills/`; vertrouw niet op die compatibiliteit in elke harness.

Bron: [VS Code skill-locaties](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference#skill-locations). Controleer vóór de training de skillselectie en het werkelijk lezen van de instructies en referenties in een nieuwe Copilot-chat. De CLI-test bewijst geen automatische loading in de deelnemersomgeving.

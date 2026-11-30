# Een skill vinden en gebruiken met Copilot

Een skill biedt herbruikbare instructies, soms met referentiebestanden en scripts. Het model wordt niet opnieuw getraind. Wat de agent kan uitvoeren hangt ook af van zijn tools en rechten.

## Gezamenlijke oefening van twintig minuten

Voorbereiding: Node.js 22.20 of hoger, werkende Copilot in VS Code, eigen fork geopend. De trainer heeft deze route vooraf met de trainingsversie getest.

### 1 Lezen en kiezen — vier minuten

Open [skills.sh](https://skills.sh), de Vercel-catalogus met skills van verschillende makers.
Zoek [web-design-guidelines van vercel-labs](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines).
Lees de `SKILL.md` én de referenties die hij nodig heeft. Bekijk:

- Welke instructies voegt hij toe? Voor welke taak?
- Wil hij bestanden lezen, scripts draaien of netwerk gebruiken?
- Wie beheert de bron, welke licentie geldt, en past deze aanpak bij onze taak?

Installatieaantallen en scans zijn geen bewijs dat de skill goed of veilig is voor jouw toepassing.

### 2 Toevoegen en laden — vier minuten

Voer in de VS Code-terminal, vanuit de hoofdmap van je fork, uit:

```bash
npx skills add https://github.com/vercel-labs/agent-skills --skill web-design-guidelines
```

Selecteer **GitHub Copilot** en **project scope**, niet global. Selecteer alleen deze skill.
Bekijk daarna `git status`: welke bestanden zijn toegevoegd? Open de geïnstalleerde `SKILL.md`.
Start een nieuwe Copilot-chat. Gebruik de skillselectie of **Chat: Configure Skills** als jouw versie die toont; anders inspecteer de beschikbare skills via de chat en de werkelijk gelezen bestanden.

Copilot ondersteunt onder meer `.github/skills/<naam>/SKILL.md`. Installatie alleen bewijst niet dat een skill is gebruikt. Noem hem expliciet en kijk welke instructies en referenties worden gelezen.

### 3 Toepassen en controleren — acht minuten

Open `exercises/ex04_opdrachtkaart/skill_demo.html` in een browser. Deze kleine oefenpagina bevat bewust problemen; wijzig hem nog niet.

Geef Copilot deze opdracht:

> Gebruik web-design-guidelines voor `exercises/ex04_opdrachtkaart/skill_demo.html`. Wijzig niets. Geef maximaal drie concrete bevindingen met de relevante richtlijn en de locatie in de code. Meld het als de skill of zijn referenties niet beschikbaar zijn.

Bevestig één bevinding zelf. Kijk in de code en probeer de pagina met het toetsenbord. Een bronverwijzing van de agent kan ook fout zijn.
Sla kort op in `skill-bewijs.md`: de gebruikte skill, een gelezen instructie, een bevinding en jouw controle.

### 4 Bespreken — vier minuten

Wat hoefde je niet opnieuw uit te leggen? Welke bevinding klopte? Wat miste de agent? Welke vaardigheid heb je zelf nodig om deze review te beoordelen?

## Uitwijk

Installatieprobleem? Werk eerst samen op één laptop. Zonder catalogustoegang: lees `fallback-skill/SKILL.md` en kopieer de map als `.github/skills/warmtewinkel-ui-review/` in je eigen fork. Gebruik daarna expliciet **warmtewinkel-ui-review** op dezelfde oefenpagina.
Dit is een lokale trainingsskill, geen kopie of validatie van Vercels skill. De trainer kan hem ook als tekst laten lezen wanneer skill-loading niet werkt; noteer dan dat je expliciete context gebruikte in plaats van automatische skill-loading.

## Na deze oefening

Zoek voor je eigen rol, bijvoorbeeld op SQL-review, notebook-reproduceerbaarheid of documentatie. Vergelijk doel, instructies, bron, licentie, onderhoud en resultaat. Overnemen, aanpassen of zelf schrijven zijn alle drie geldige keuzes.

Bronnen: [Vercel CLI](https://github.com/vercel-labs/skills), [VS Code skills](https://code.visualstudio.com/docs/agent-customization/agent-skills). Controleer de installatie vooraf; catalogusinhoud kan veranderen.

# Een skill beoordelen vóór je hem installeert

Een skill is een map met een `SKILL.md` (instructies) en soms scripts. Je agent voert die uit **met jouw rechten**.
Behandel een skill dus als code van een onbekende: eerst lezen, dan pas gebruiken.

## Waar zoek je?

| Soort | Voorbeelden | Let op |
| --- | --- | --- |
| Officieel | [anthropics/skills](https://github.com/anthropics/skills), [github/awesome-copilot](https://github.com/github/awesome-copilot) | Goed startpunt; Copilot leest ook skills uit `.claude/skills` |
| Zoekmachines | SkillsMP en vergelijkbare sites die GitHub doorzoeken op SKILL.md | Groot, maar niemand heeft ze gecontroleerd |
| Gecontroleerd | Catalogi die elke skill scannen (bijv. Tessl, Skills Directory) | Een scan is geen garantie; lees zelf mee |

Zoektip: zoek op je taak, niet op je tool. Bijvoorbeeld "pyspark review", "dbt tests", "notebook reproducible",
"proposal writing", "sql performance".

## Beoordelingslijst

- [ ] **Doel:** doet de `description` precies wat ik zoek, en wanneer laadt de agent hem?
- [ ] **Instructies:** heb ik de hele `SKILL.md` gelezen? Staat er iets in wat ik niet wil (bijv. "commit en push direct")?
- [ ] **Scripts:** wat doen meegeleverde scripts? Netwerk, bestanden verwijderen, credentials?
- [ ] **Bron:** wie maakte hem, wordt hij onderhouden, welke licentie?
- [ ] **Fit:** past hij bij onze stack en conventies, of moet ik hem aanpassen?
- [ ] **Test:** werkt hij op een klein voorbeeld, in een branch?

**Besluit:** overnemen · aanpassen · zelf schrijven (vaak het beste: begin bij wat je de agent steeds opnieuw moet uitleggen).

## Ideeën per rol

| Rol | Skill die vaak loont |
| --- | --- |
| AI-consultant | Klantvoorstel of business case in de huisstijl; review van een AI-use-case op risico's |
| Data engineer | PySpark/SQL-review (joins op het juiste niveau, partitionering), dbt-tests genereren |
| Data scientist | Reproduceerbare notebooks, evaluatieplan opstellen vóór de analyse |

# Git-opfrisser — zes minuten

Voor wie git nog niet (goed) kent. Je werkt in je eigen fork, dus je kunt niets kapotmaken.
Typ de commando's in de terminal van VS Code (*Terminal → New Terminal*). Lees na elk commando wat git zegt.

## 1. Waar sta je?

```bash
git status
```

Je ziet `On branch main` en `nothing to commit, working tree clean`. Dat betekent: alles is vastgelegd.
Zie je `not a git repository`? Dan staat de terminal in de verkeerde map. Open de oefenrepo via *File → Open Folder*.

## 2. Maak een nieuw bestand

Maak in VS Code in de hoofdmap een bestand `notities.md` met één regel, bijvoorbeeld `Vandaag leer ik werken met een agent.` Sla op.

```bash
git status
```

`notities.md` staat nu rood onder *Untracked files*: git ziet het bestand, maar houdt het nog niet bij.

## 3. Leg het vast

```bash
git add notities.md
git commit -m "Eerste notitie"
git log --oneline -3
```

`add` zet het bestand klaar, `commit` legt de stand vast met een uitleg. In `git log` staat je commit nu bovenaan.

Krijg je `Please tell me who you are`? Stel dan eenmalig je naam en e-mail in:

```bash
git config --global user.name "Voornaam Achternaam"
git config --global user.email "jij@voorbeeld.nl"
```

Vergeet je `-m "..."`, dan opent git een teksteditor. Kom je in Vim terecht? Typ `:q!` en Enter, en probeer opnieuw mét `-m`.

## 4. Wijzig en bekijk het verschil

Verander de regel in `notities.md` en sla op.

```bash
git diff
```

Rood met `-` is weg, groen met `+` is nieuw. Zo controleer je straks wat een agent heeft veranderd.

## 5. Draai de wijziging terug

```bash
git restore notities.md
git status
```

Je wijziging is weg en de map is weer schoon. Dit werkt alleen voor wat je nog niet hebt vastgelegd.

## Onthoud

| Commando | Wanneer |
| --- | --- |
| `git status` | Altijd als eerste: wat is er veranderd? |
| `git diff` | Precies zien wat er veranderd is |
| `git add` + `git commit -m "..."` | Een stand vastleggen, bijvoorbeeld vóór je een agent iets laat wijzigen |
| `git restore <bestand>` | Een niet-vastgelegde wijziging weggooien |

Branches, `git push` en pull requests komen vanmiddag. Alle commando's staan ook in het spiekbriefje in de README.

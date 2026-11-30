# Checklist: proefrun met een deelnemersaccount

Doorloop dit met een tweede GitHub-account dat hetzelfde heeft als de deelnemers: dezelfde Copilot-licentieroute,
geen rechten op de trainingsrepo, en liefst een laptop met hetzelfde besturingssysteem als de meeste deelnemers.
Noteer per punt hoe lang het duurde en wat je moest uitleggen.

## 1. Account en Copilot

- [ ] Inloggen op github.com met het tweede account. Welk Copilot-plan staat bij *Settings → Copilot*? Hetzelfde als de deelnemers krijgen?
- [ ] Staat **Agent** aan in het beleid (bij een organisatielicentie: kan de beheerder iets hebben uitgezet)?
- [ ] Welke modellen zijn beschikbaar, en welk model staat standaard aan?
- [ ] Hoeveel AI Credits zijn er, en waar zie je het verbruik? Noteer de stand vóór de proefrun.

## 2. Voorbereiding uit de README, letterlijk

- [ ] Installatie: VS Code, Git, uv, GitHub CLI en Node.js 18+. Hoe lang duurde het?
- [ ] `gh auth login` met het tweede account.
- [ ] `gh repo fork tho12/warmtewinkel-agentic-training --clone` werkt. Staat `data/warmtewinkel.db` erin?
- [ ] `git remote -v`: zijn `origin` (fork) en `upstream` (trainer) er allebei?
- [ ] `git config --global user.name` en `user.email`: zonder deze stap mislukt de eerste commit.
- [ ] Groq-account met een persoonlijk mailadres, Zero Data Retention aan, key aangemaakt. Lukte het aanmelden in één keer?
- [ ] Uitwijk-key (Gemini of OpenRouter) aangemaakt.
- [ ] `cp .env.example .env`, keys ingevuld. Werkt `cp` in jouw terminal (Windows)?
- [ ] `uv run check_setup.py` helemaal groen.
- [ ] Copilot laat `uv run check_setup.py --agent` zelf draaien, en `setup-ok` verschijnt op het scoreboard.
- [ ] Codespace openen op de fork: is `uv` daar beschikbaar, en draait `uv run check_setup.py`? (De repo heeft geen devcontainer.)

## 3. Opening (blok 0)

- [ ] In VS Code: *Terminal → New Terminal*, dan `git status`, `git log --oneline -3`, `git remote -v`. Komt de uitvoer overeen met de slide?
- [ ] Windows: welke terminal opent standaard? Werkt `git add -A && git commit -m "test"`? (In de oude Windows PowerShell niet.)
- [ ] Eerste oefening (`exercises/ex00_start`): opdracht in Copilot Agent geven. Juiste aantal geannuleerde orders? Vroeg Copilot om toestemming voor het commando?
- [ ] Daarna `git status`: heeft Copilot echt niets gewijzigd of aangemaakt (scratchbestanden, scripts)?
- [ ] Hoe lang duurde de oefening voor jou? Reken voor deelnemers het dubbele.
- [ ] `uv run claim.py hello-world` werkt vanaf het tweede account en verschijnt op het scoreboard.

## 4. Blok 2 en 3

- [ ] `01_curl.sh`, `02_classify.py`, `03_compare_models.py` met de Groq-key. Rate limits geraakt?
- [ ] De agent (`exercises/ex03_agent`) en `uv run evals/evals.py --claim`: komen de resultaten op de groepsslide?
- [ ] `LLM_OFFLINE=1` als uitwijk: draaien de oefeningen dan zonder netwerk?

## 5. Blok 4

- [ ] Plan of `/plan` beschikbaar in Copilot Chat? Hoe heet het in deze versie?
- [ ] Voor-en-na met projectregels: kopieer één voorbeeldbestand, nieuwe chat, zelfde vraag. Toont Copilot het instructiebestand als gebruikt? Test alle drie: `AGENTS.md`, `.github/copilot-instructions.md`, `.github/instructions/sql.instructions.md`.
- [ ] `DISABLE_TELEMETRY=1 npx skills@1.5.0 add` voor `web-design-guidelines`, map verplaatsen naar `.github/skills/`. Laadt Copilot de skill (moet er een instelling aan)?
- [ ] Skill-oefening op `skill_demo.html`: krijg je bruikbare bevindingen?

## 6. Blok 5 en sprint

- [ ] Blok 5 helemaal doorlopen, inclusief `uv run trainer/simulate_bad_change.py` en `git revert HEAD`.
- [ ] `git switch -c sprint-test`, commit, `git push -u origin sprint-test`.
- [ ] `gh pr create`: naar welke repo gaat de PR? Standaard kan dat de trainingsrepo zijn in plaats van de eigen fork. Bepaal wat je wilt, en zet het eventueel vast met `gh repo set-default <account>/warmtewinkel-agentic-training`.

## 7. Bijwerken en kosten

- [ ] Wijzig met je eigen account iets in de trainingsrepo; haal het met het tweede account op met `git pull upstream main`. Ontstaan er conflicten als de deelnemer al gecommit heeft?
- [ ] Stand van de AI Credits na de proefrun. Reken om naar zeven deelnemers en vergelijk met het budget.

## 8. Deck

- [ ] Deck openen via de Pages-URL op de laptop van het tweede account. Werken tokenizer, FAQ-zoeker en scoreboard-link?
- [ ] Rondvraag-vakken invullen en doorklikken naar de terugblikslide: komen de trefwoorden terug? (Ze staan alleen in de browser waarin je typt; gebruik op de dag dezelfde laptop.)

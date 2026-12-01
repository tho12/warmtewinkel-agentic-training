"""Telt de claims (issues met titel 'claim: ...') en schrijft docs/scores.json.

Draait in de GitHub Action (.github/workflows/scoreboard.yml). Lokaal testen:
    GH_REPO=eigenaar/repo uv run scoreboard/tally.py
    uv run scoreboard/tally.py --from-file voorbeeld_issues.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "scores.json"
CLAIM_RE = re.compile(r"<!-- claim:(\{.*?\}) -->", re.S)


def fetch_issues(repo: str) -> list[dict]:
    out = subprocess.run(
        ["gh", "api", "--paginate", f"repos/{repo}/issues?state=all&per_page=100"],
        capture_output=True, text=True, check=True,
    ).stdout
    # --paginate plakt JSON-arrays aan elkaar; netjes splitsen
    issues: list[dict] = []
    for chunk in re.split(r"(?<=\])\s*(?=\[)", out.strip()):
        if chunk:
            issues.extend(json.loads(chunk))
    return issues


def _ids(text: str) -> set[int]:
    return {int(x) for x in re.findall(r"\d+", text) if 1 <= int(x) <= 13}


def parse_evals(evidence: str) -> tuple[set[int], set[int], str | None]:
    """'geslaagd: [1, 9] | geprobeerd: [1, 2, 9] | injectie: veilig' -> ({1, 9}, {1, 2, 9}, 'veilig')."""
    m_pass = re.search(r"geslaagd:\s*\[([^\]]*)\]", evidence)
    m_try = re.search(r"geprobeerd:\s*\[([^\]]*)\]", evidence)
    m_inj = re.search(r"injectie:\s*([a-z-]+)", evidence)
    passed = _ids(m_pass.group(1)) if m_pass else _ids(evidence)
    attempted = (_ids(m_try.group(1)) if m_try else set()) | passed
    return passed, attempted, m_inj.group(1) if m_inj else None


def tally(issues: list[dict], achievements: dict) -> dict:
    users: dict[str, dict] = {}
    for issue in issues:
        if "pull_request" in issue or not issue.get("title", "").startswith("claim:"):
            continue
        m = CLAIM_RE.search(issue.get("body") or "")
        if not m:
            continue
        try:
            claim = json.loads(m.group(1))
        except json.JSONDecodeError:
            continue
        name = claim.get("achievement")
        if name not in achievements or achievements[name].get("actief") is False:
            continue
        login = issue["user"]["login"]
        u = users.setdefault(login, {"login": login, "achievements": set(), "evals": set(),
                                     "attempted": set(), "injection": None})
        if achievements[name].get("per_item"):
            passed, attempted, injection = parse_evals(claim.get("evidence", ""))
            u["evals"].update(passed)
            u["attempted"].update(attempted)
            if injection:
                u["injection"] = injection  # laatste run telt
        else:
            u["achievements"].add(name)

    basis = {k for k, v in achievements.items() if v.get("basis")}
    rows = []
    for u in users.values():
        points = sum(achievements[a]["punten"] for a in u["achievements"]) + len(u["evals"])
        rows.append({
            "login": u["login"],
            "points": points,
            "achievements": sorted(u["achievements"]) + ([f"evals ({len(u['evals'])})"] if u["evals"] else []),
            "basis_done": sorted(basis & u["achievements"]),
            "basis_complete": basis <= u["achievements"],
        })
    rows.sort(key=lambda r: (-r["points"], r["login"]))
    per_case = {str(i): {"attempted": sum(i in u["attempted"] for u in users.values()),
                         "passed": sum(i in u["evals"] for u in users.values())} for i in range(1, 14)}
    injection: dict[str, int] = {}
    for u in users.values():
        if u["injection"]:
            injection[u["injection"]] = injection.get(u["injection"], 0) + 1
    return {
        "evals_per_case": per_case,
        "injection": injection,
        "updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "basis": sorted(basis),
        "participants": len(rows),
        "basis_complete": sum(r["basis_complete"] for r in rows),
        "users": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--from-file", help="lees issues uit een JSON-bestand (om te testen)")
    args = parser.parse_args()
    achievements = yaml.safe_load((ROOT / "scoreboard" / "achievements.yaml").read_text(encoding="utf-8"))
    if args.from_file:
        issues = json.loads(Path(args.from_file).read_text(encoding="utf-8"))
    else:
        issues = fetch_issues(os.environ["GH_REPO"])
    result = tally(issues, achievements)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{result['participants']} deelnemers, {result['basis_complete']} met complete basisset")


if __name__ == "__main__":
    main()

"""Claim een achievement voor het scoreboard.

    uv run claim.py hello-world
    uv run claim.py bug-caught --evidence "join telde verzendkosten per regel; zie commit abc123"

Maakt via de GitHub CLI een issue aan in de repo van de trainer (TRAINING_REPO in .env).
De auteur van het issue ben jij; een GitHub Action telt de punten.
Vereist: `gh auth login` gedaan.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).parent
load_dotenv(ROOT / ".env")


def achievements() -> dict:
    return yaml.safe_load((ROOT / "scoreboard" / "achievements.yaml").read_text(encoding="utf-8"))


def training_repo() -> str:
    repo = os.getenv("TRAINING_REPO", "").strip()
    if repo:
        return repo
    # Geen TRAINING_REPO? Dan is dit waarschijnlijk een fork: gebruik de 'parent'.
    try:
        out = subprocess.run(["gh", "repo", "view", "--json", "parent,nameWithOwner"],
                             capture_output=True, text=True, check=True, cwd=ROOT).stdout
        data = json.loads(out)
        parent = data.get("parent") or {}
        if parent:
            return f"{parent['owner']['login']}/{parent['name']}"
        return data["nameWithOwner"]
    except Exception:
        sys.exit("Kan de trainingsrepo niet bepalen. Zet TRAINING_REPO in je .env.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Claim een achievement")
    parser.add_argument("achievement", help=", ".join(achievements()))
    parser.add_argument("--evidence", default="", help="link, commit of korte uitleg")
    args = parser.parse_args()

    ach = achievements()
    if args.achievement not in ach:
        sys.exit(f"Onbekende achievement '{args.achievement}'. Kies uit: {', '.join(ach)}")

    repo = training_repo()
    payload = {"achievement": args.achievement, "evidence": args.evidence}
    body = f"{args.evidence or '(geen toelichting)'}\n\n<!-- claim:{json.dumps(payload, ensure_ascii=False)} -->"
    try:
        subprocess.run(["gh", "issue", "create", "--repo", repo,
                        "--title", f"claim: {args.achievement}", "--body", body], check=True)
    except FileNotFoundError:
        sys.exit("GitHub CLI (gh) niet gevonden. Installeer gh en doe `gh auth login`.")
    except subprocess.CalledProcessError:
        sys.exit("Claim mislukt. Ben je ingelogd (`gh auth status`) en klopt TRAINING_REPO?")
    print(f"Geclaimd: {args.achievement} -> {repo}. Het scoreboard ververst binnen ±1 minuut.")


if __name__ == "__main__":
    main()

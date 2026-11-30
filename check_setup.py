"""Controleer je setup vóór de training.

    uv run check_setup.py            # zelf draaien
    uv run check_setup.py --agent    # laat je coding agent dit draaien (bewijs dat tool calls werken)

Dit test niet alleen of dingen geïnstalleerd zijn, maar doet ook echte calls:
één naar Groq en één naar je uitwijk (Gemini of OpenRouter), en een check op de database en GitHub CLI.
Met --agent wordt bij succes automatisch `setup-ok` geclaimd, zodat de trainer het ziet.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

OK, FAIL, WARN = "OK  ", "FOUT", "LET OP"
results: list[tuple[str, str, str]] = []


def record(status: str, what: str, detail: str = "") -> None:
    results.append((status, what, detail))
    print(f"[{status}] {what}" + (f": {detail}" if detail else ""))


def check_python() -> None:
    v = sys.version_info
    record(OK if v >= (3, 11) else FAIL, "Python", f"{v.major}.{v.minor}")


def check_env() -> None:
    from dotenv import load_dotenv
    if (ROOT / ".env").exists():
        load_dotenv(ROOT / ".env")
    elif os.getenv("GROQ_API_KEY") or os.getenv("OPENROUTER_API_KEY"):
        record(WARN, ".env", "niet gevonden; keys komen uit de omgeving (bijv. GitHub Actions)")
    else:
        record(FAIL, ".env", "kopieer .env.example naar .env en vul je keys in")
        return
    record(OK if os.getenv("GROQ_API_KEY") else FAIL, "GROQ_API_KEY", "" if os.getenv("GROQ_API_KEY") else "ontbreekt")
    fallbacks = [k for k in ("GEMINI_API_KEY", "OPENROUTER_API_KEY") if os.getenv(k)]
    record(OK if fallbacks else FAIL, "Uitwijk-key", ", ".join(fallbacks) or "zet GEMINI_API_KEY of OPENROUTER_API_KEY")


def check_provider(provider: str) -> None:
    os.environ["LLM_PROVIDER"] = provider
    os.environ["LLM_OFFLINE"] = "0"
    try:
        import importlib
        import llm
        importlib.reload(llm)
        reply = llm.chat([{"role": "user", "content": "Antwoord met precies het woord: werkt"}], temperature=0)
        record(OK if reply.content else FAIL, f"API-call {provider}",
               f"{reply.model}, {reply.usage.get('total_tokens', '?')} tokens, antwoord: {(reply.content or '').strip()[:30]!r}")
    except Exception as e:
        record(FAIL, f"API-call {provider}", str(e)[:160])


def check_db() -> None:
    try:
        con = sqlite3.connect(f"file:{ROOT / 'data/warmtewinkel.db'}?mode=ro", uri=True)
        n = con.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        record(OK if n > 0 else FAIL, "Database", f"{n} tickets")
    except Exception as e:
        record(FAIL, "Database", str(e))


def check_tool(name: str, required: bool, hint: str) -> None:
    path = shutil.which(name)
    record(OK if path else (FAIL if required else WARN), name, path or hint)


def check_gh_auth() -> None:
    if not shutil.which("gh"):
        return
    r = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True)
    record(OK if r.returncode == 0 else FAIL, "gh ingelogd", "" if r.returncode == 0 else "draai: gh auth login")


def check_node() -> None:
    """Node is nodig voor de gezamenlijke skills.sh-installatie."""
    if not shutil.which("node"):
        record(FAIL, "Node.js", "installeer Node.js 22.20+ voor de skills-oefening")
        return
    try:
        r = subprocess.run(["node", "--version"], capture_output=True, text=True, check=True)
        version = tuple(int(x) for x in r.stdout.strip().lstrip("v").split(".")[:3])
        record(OK if version >= (22, 20, 0) else FAIL, "Node.js", r.stdout.strip() + " (minimaal 22.20.0)")
    except (ValueError, subprocess.SubprocessError) as e:
        record(FAIL, "Node.js", str(e))
    check_tool("npx", True, "installeer Node.js met npm/npx")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent", action="store_true", help="gedraaid door je coding agent")
    args = parser.parse_args()

    print("WarmteWinkel setup-check\n")
    check_python()
    check_tool("git", True, "installeer Git")
    check_tool("gh", True, "installeer GitHub CLI: https://cli.github.com")
    check_gh_auth()
    check_node()
    check_env()
    check_db()
    check_provider("groq")
    for provider, key in (("gemini", "GEMINI_API_KEY"), ("openrouter", "OPENROUTER_API_KEY")):
        if os.getenv(key):
            check_provider(provider)

    failed = [r for r in results if r[0] == FAIL]
    print()
    if failed:
        print(f"{len(failed)} probleem/problemen. Los ze op en draai opnieuw. Lukt het niet? Mail de trainer.")
        sys.exit(1)
    print("Alles groen.")
    if args.agent:
        (ROOT / ".setup_ok").write_text("ok\n", encoding="utf-8")
        subprocess.run([sys.executable, str(ROOT / "claim.py"), "setup-ok",
                        "--evidence", "check_setup.py --agent geslaagd"], check=False)
        print("Setup-check geslaagd. Controleer in Copilot Chat dat de agent dit commando daadwerkelijk uitvoerde; --agent alleen bewijst dat niet.")
    else:
        print("Laat nu Copilot in VS Code dit script draaien: vraag hem 'Draai `uv run check_setup.py --agent` "
              "en vertel me de uitkomst.'")


if __name__ == "__main__":
    main()

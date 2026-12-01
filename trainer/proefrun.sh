#!/usr/bin/env bash
# Technische proefrun zonder modelaccounts. Copilot apart testen met CHECK_TESTACCOUNT.md.
set -euo pipefail
cd "$(dirname "$0")/.."
uv run --python 3.12 pytest -q
uv run solutions/ex03_agent/agent.py "Hoeveel klanten heeft WarmteWinkel?"
uv run evals/evals.py --solution
uv run exercises/ex07_rag/retrieval.py
uv run exercises/ex02_context/data_flow.py --mode aggregate

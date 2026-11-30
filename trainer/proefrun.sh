#!/usr/bin/env bash
# Proefrun: alle oefeningen en evals met echte modellen, plus opnames voor de offline-modus.
# Lokaal:  bash trainer/proefrun.sh      (met keys in .env)
# CI:      .github/workflows/proefrun.yml (met repository-secrets)
set -uo pipefail
cd "$(dirname "$0")/.."
mkdir -p .runs
rm -f .runs/usage.jsonl
RAPPORT=.runs/rapport.md
EVAL_RUNS="${EVAL_RUNS:-3}"

if [ -z "${GROQ_API_KEY:-}" ] && ! grep -q '^GROQ_API_KEY=.\+' .env 2>/dev/null; then
  echo "## Proefrun niet gestart" > "$RAPPORT"
  echo "GROQ_API_KEY ontbreekt (repository-secret of .env)." >> "$RAPPORT"
  cat "$RAPPORT"; exit 1
fi

{
  echo "# Proefrun $(date -u +%Y-%m-%dT%H:%MZ)"
  echo
  echo "## Setup-check"
  echo '```'
} > "$RAPPORT"
LLM_PROVIDER=groq uv run --python 3.12 check_setup.py 2>&1 | tail -15 >> "$RAPPORT"
echo '```' >> "$RAPPORT"

echo "## Blok 2: classificatie en modelvergelijking" >> "$RAPPORT"
echo '```' >> "$RAPPORT"
LLM_PROVIDER=groq LLM_RECORD=1 uv run --python 3.12 solutions/ex02_api/02_classify.py 2>&1 | tail -5 >> "$RAPPORT"
LLM_PROVIDER=groq LLM_RECORD=1 uv run --python 3.12 exercises/ex02_api/03_compare_models.py 2>&1 | tail -8 >> "$RAPPORT"
echo '```' >> "$RAPPORT"

for i in $(seq 1 "$EVAL_RUNS"); do
  echo "## Blok 3: evals, run $i van $EVAL_RUNS (groq)" >> "$RAPPORT"
  echo '```' >> "$RAPPORT"
  # alleen de eerste run opnemen voor offline-modus
  if [ "$i" = "1" ]; then rec=1; else rec=0; fi
  LLM_PROVIDER=groq LLM_RECORD=$rec uv run --python 3.12 evals/evals.py --solution >> "$RAPPORT" 2>&1
  echo '```' >> "$RAPPORT"
done

echo "## Blok 3: evals via uitwijkroute (openrouter), 1 run" >> "$RAPPORT"
echo '```' >> "$RAPPORT"
LLM_PROVIDER=openrouter uv run --python 3.12 evals/evals.py --solution --only 1 9 13 >> "$RAPPORT" 2>&1
echo '```' >> "$RAPPORT"

{
  echo "## Tokens per oefening (alle runs samen)"
  echo '```'
  uv run --python 3.12 llm.py
  echo '```'
  echo
  echo "Totaal tokens: $(python3 -c "import json;print(sum(json.loads(l).get('total_tokens',0) for l in open('.runs/usage.jsonl')))" 2>/dev/null || echo onbekend)"
  echo "Groq-daglimiet (vrij plan, per organisatie): 200.000 tokens per model per dag — controleer in je console."
} >> "$RAPPORT"

cat "$RAPPORT"

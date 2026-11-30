#!/usr/bin/env bash
# Proefrun: oefeningen en evals met echte modellen, plus opnames voor de offline-modus.
#   PROVIDER=groq       volledige run (standaard)
#   PROVIDER=gemini|openrouter  beperkte run (±20 verzoeken) voor lage gratis limieten
# Lokaal:  bash trainer/proefrun.sh      (met keys in .env)
# CI:      .github/workflows/proefrun.yml (met repository-secrets)
set -uo pipefail
cd "$(dirname "$0")/.."
mkdir -p .runs
rm -f .runs/usage.jsonl
RAPPORT=.runs/rapport.md
EVAL_RUNS="${EVAL_RUNS:-3}"
PROVIDER="${PROVIDER:-groq}"
case "$PROVIDER" in openrouter) KEYVAR=OPENROUTER_API_KEY;; gemini) KEYVAR=GEMINI_API_KEY;; *) KEYVAR=GROQ_API_KEY;; esac
RUN="uv run --python 3.12"

if [ -z "${!KEYVAR:-}" ] && ! grep -q "^${KEYVAR}=.\+" .env 2>/dev/null; then
  printf "## Proefrun niet gestart\n%s ontbreekt (repository-secret of .env).\n" "$KEYVAR" > "$RAPPORT"
  cat "$RAPPORT"; exit 1
fi
export LLM_PROVIDER="$PROVIDER"

section() { printf "\n## %s\n\`\`\`\n" "$1" >> "$RAPPORT"; }
endsec()  { printf "\`\`\`\n" >> "$RAPPORT"; }

printf "# Proefrun %s (provider: %s)\n" "$(date -u +%Y-%m-%dT%H:%MZ)" "$PROVIDER" > "$RAPPORT"
section "Setup-check"; $RUN check_setup.py >> "$RAPPORT" 2>&1; endsec

if [ "$PROVIDER" != "groq" ]; then
  # ±20 verzoeken: past ruim binnen het gratis plan
  section "Blok 2: classificatie (5 tickets)"; LLM_RECORD=1 $RUN solutions/ex02_api/02_classify.py --n 5 >> "$RAPPORT" 2>&1; endsec
  section "Blok 3: evals 1, 9, 12, 13"; $RUN evals/evals.py --solution --only 1 9 12 13 >> "$RAPPORT" 2>&1; endsec
else
  section "Blok 2: classificatie"; LLM_RECORD=1 $RUN solutions/ex02_api/02_classify.py >> "$RAPPORT" 2>&1; endsec
  section "Blok 2: modelvergelijking"; LLM_RECORD=1 $RUN exercises/ex02_api/03_compare_models.py >> "$RAPPORT" 2>&1; endsec
  for i in $(seq 1 "$EVAL_RUNS"); do
    rec=$([ "$i" = "1" ] && echo 1 || echo 0)   # alleen de eerste run opnemen voor offline-modus
    section "Blok 3: evals, run $i van $EVAL_RUNS"; LLM_RECORD=$rec $RUN evals/evals.py --solution >> "$RAPPORT" 2>&1; endsec
  done
fi

section "Tokens per oefening"; $RUN llm.py >> "$RAPPORT" 2>&1; endsec
TOTAL=$(python3 -c "import json;print(sum(json.loads(l).get('total_tokens',0) for l in open('.runs/usage.jsonl')))" 2>/dev/null || echo onbekend)
printf "\nTotaal tokens: %s\n" "$TOTAL" >> "$RAPPORT"
cat "$RAPPORT"

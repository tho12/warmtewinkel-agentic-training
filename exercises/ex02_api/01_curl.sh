#!/usr/bin/env bash
# Blok 2, stap 1: een LLM is gewoon een HTTP-API. JSON erin, JSON eruit.
#
# Draai:  bash exercises/ex02_api/01_curl.sh
# Kijk naar: "choices", "usage" (tokens!) en hoe de berichtenlijst eruitziet.

set -euo pipefail
source .env

curl -s https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer ${GROQ_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-oss-20b",
    "messages": [
      {"role": "system", "content": "Je bent een behulpzame assistent van WarmteWinkel. Antwoord kort."},
      {"role": "user", "content": "Wat is het verschil tussen een CV-ketel en een warmtepomp, in twee zinnen?"}
    ],
    "temperature": 0.7
  }' | python3 -m json.tool

# Opdrachten:
# 1. Draai het drie keer. Krijg je hetzelfde antwoord? Waarom niet?
# 2. Zet temperature op 0. En nu?
# 3. Voeg een tweede user-bericht toe dat verwijst naar het eerste antwoord ("Welke is goedkoper?").
#    Wat moet je meesturen zodat het model weet waar "welke" over gaat?

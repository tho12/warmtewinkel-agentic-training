"""Schrijft docs/faq.js uit data/faq, zodat de RAG-slide dezelfde stukken toont als de oefening.

Draai na elke wijziging in data/faq:  uv run trainer/build_faq_js.py
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "exercises" / "ex07_rag"))
from retrieval import STOPWORDS, load_chunks  # noqa: E402

data = {"chunks": [c.__dict__ for c in load_chunks()], "stopwords": sorted(STOPWORDS)}
out = ROOT / "docs" / "faq.js"
out.write_text("// Gegenereerd door trainer/build_faq_js.py. Niet met de hand wijzigen.\nwindow.WW_FAQ = "
               + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
print(f"{len(data['chunks'])} stukken -> {out.relative_to(ROOT)}")

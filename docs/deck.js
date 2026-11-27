// Navigatie: pijltjes/spatie, N = sprekersnotities, #12 in de URL = slide 12.
const REPO_URL = document.body.dataset.repo || "https://github.com/OWNER/warmtewinkel-agentic-training";
const slides = [...document.querySelectorAll(".slide")];
let current = 0;

function fit() {
  const s = Math.min(window.innerWidth / 1280, window.innerHeight / 720);
  document.getElementById("deck").style.transform = `scale(${s})`;
}
function show(i) {
  current = Math.max(0, Math.min(slides.length - 1, i));
  slides.forEach((s, k) => s.classList.toggle("active", k === current));
  document.getElementById("progress").style.width = `${((current + 1) / slides.length) * 100}%`;
  document.getElementById("counter").textContent = `${current + 1} / ${slides.length}`;
  const notes = slides[current].querySelector("aside.notes");
  document.getElementById("notes").innerHTML = notes ? notes.innerHTML : "<i>Geen notities.</i>";
  history.replaceState(null, "", `#${current + 1}`);
}
document.addEventListener("keydown", (e) => {
  if (["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
  if (["ArrowRight", "PageDown", " "].includes(e.key)) { e.preventDefault(); show(current + 1); }
  if (["ArrowLeft", "PageUp"].includes(e.key)) { e.preventDefault(); show(current - 1); }
  if (e.key === "Home") show(0);
  if (e.key === "End") show(slides.length - 1);
  if (e.key.toLowerCase() === "n") document.getElementById("notes").classList.toggle("show");
});
document.getElementById("stage").addEventListener("click", (e) => {
  if (e.target.closest("button, a, input, textarea, .tcard, label")) return;
  if (e.clientX > window.innerWidth * 0.75) show(current + 1);
  if (e.clientX < window.innerWidth * 0.25) show(current - 1);
});
window.addEventListener("resize", fit);
document.querySelectorAll("a[data-repo]").forEach((a) => { a.href = `${REPO_URL}/${a.dataset.repo}`; });
fit();
show((parseInt(location.hash.slice(1), 10) || 1) - 1);

// ---------- Next-token + temperature ----------
(function () {
  const el = document.getElementById("nexttoken"); if (!el) return;
  const cands = [["storing", 3.1], ["foutcode", 2.4], ["piepend", 1.6], ["rare", 1.5], ["melding", 1.2], ["lekkage", 0.6], ["concert", -1.5]];
  const slider = el.querySelector("input"), out = el.querySelector(".tval"), bars = el.querySelector(".bars"), gen = el.querySelector(".gen");
  function probs(t) {
    const tt = Math.max(t, 0.01), ex = cands.map(([, l]) => Math.exp(l / tt)), z = ex.reduce((a, b) => a + b, 0);
    return ex.map((v) => v / z);
  }
  function render(pick = -1) {
    const t = parseFloat(slider.value); out.textContent = t.toFixed(1);
    const p = probs(t);
    bars.innerHTML = cands.map(([w], i) => `<div class="row ${i === pick ? "pick" : ""}"><span>${w}</span><div><div class="bar" style="width:${(p[i] * 100).toFixed(1)}%"></div></div><span>${(p[i] * 100).toFixed(0)}%</span></div>`).join("");
  }
  slider.addEventListener("input", () => render());
  el.querySelector(".sample").addEventListener("click", () => {
    const p = probs(parseFloat(slider.value)); let r = Math.random(), i = 0;
    while (i < p.length - 1 && (r -= p[i]) > 0) i++;
    gen.innerHTML = `Mijn CV-ketel geeft een <b>${cands[i][0]}</b>`; render(i);
  });
  render();
})();

// ---------- Tokenizer (vereenvoudigd) ----------
(function () {
  const el = document.getElementById("tokenizer"); if (!el) return;
  const ta = el.querySelector("textarea"), out = el.querySelector(".tokens"), cnt = el.querySelector(".count");
  const colors = ["#E5FFD0", "#F0EFEB", "#cdeeb6", "#e6e2d6"];
  const common = new Set(["de", "het", "een", "en", "is", "van", "in", "op", "mijn", "the", "a", "of", "to", "and", "geeft", "met", "niet", "wat", "hoe"]);
  function tokenize(text) {
    const parts = text.match(/\s*[\p{L}\p{N}]+|\s*[^\s\p{L}\p{N}]/gu) || [];
    const toks = [];
    for (const p of parts) {
      const w = p.trim().toLowerCase();
      if (common.has(w) || p.trim().length <= 4) { toks.push(p); continue; }
      const lead = p.match(/^\s*/)[0]; let rest = p.slice(lead.length), first = true;
      while (rest.length) { const n = rest.length <= 5 ? rest.length : 4; toks.push((first ? lead : "") + rest.slice(0, n)); rest = rest.slice(n); first = false; }
    }
    return toks;
  }
  function render() {
    const toks = tokenize(ta.value);
    out.innerHTML = toks.map((t, i) => `<span class="tok" style="background:${colors[i % colors.length]}">${t.replace(/ /g, "·")}</span>`).join("");
    cnt.textContent = `${toks.length} tokens · ${ta.value.length} tekens`;
  }
  ta.addEventListener("input", render); render();
})();

// ---------- Context window ----------
(function () {
  const el = document.getElementById("ctxwin"); if (!el) return;
  const msgs = [
    ["sys", "Systeem: je bent de assistent van WarmteWinkel. Alleen lezen.", 18],
    ["", "Gebruiker: welke ketels verkopen we?", 9],
    ["", "Assistent: we verkopen de Compact 24kW en de Comfort 30kW …", 22],
    ["", "Gebruiker: en hoeveel orders waren er in maart?", 12],
    ["", "Tool: [list_tables] CREATE TABLE orders (…), CREATE TABLE tickets (…), …", 60],
    ["", "Tool: [run_sql] jaar 2025: 23, jaar 2026: 27", 14],
    ["", "Assistent: in maart 2025 23 orders, in maart 2026 27.", 16],
    ["", "Gebruiker: en hoe zat het ook alweer met de ketels?", 13],
  ];
  const slider = el.querySelector("input"), list = el.querySelector(".ctx"), lab = el.querySelector(".wval");
  function render() {
    const budget = parseInt(slider.value, 10); lab.textContent = budget;
    let used = msgs[0][2]; const keep = new Set([0]);
    for (let i = msgs.length - 1; i > 0; i--) { if (used + msgs[i][2] <= budget) { used += msgs[i][2]; keep.add(i); } else break; }
    list.innerHTML = msgs.map((m, i) => `<div class="msg ${m[0]} ${keep.has(i) ? "" : "out"}">${m[1]} <span style="float:right;color:#3D5A4F">${m[2]}</span></div>`).reverse().join("");
  }
  slider.addEventListener("input", render); render();
})();

// ---------- Tijdlijn-spel ----------
(function () {
  const el = document.getElementById("timeline"); if (!el) return;
  const list = el.querySelector(".timeline-cards");
  let dragged = null;
  list.addEventListener("dragstart", (e) => { dragged = e.target.closest(".tcard"); dragged.classList.add("dragging"); });
  list.addEventListener("dragend", () => { dragged && dragged.classList.remove("dragging"); dragged = null; });
  list.addEventListener("dragover", (e) => {
    e.preventDefault(); const after = [...list.querySelectorAll(".tcard:not(.dragging)")].find((c) => e.clientY < c.getBoundingClientRect().top + c.offsetHeight / 2);
    after ? list.insertBefore(dragged, after) : list.appendChild(dragged);
  });
  // schudden bij laden
  [...list.children].sort(() => Math.random() - 0.5).forEach((c) => list.appendChild(c));
  el.querySelector(".check").addEventListener("click", () => {
    const cards = [...list.querySelectorAll(".tcard")], sorted = [...cards].sort((a, b) => a.dataset.order - b.dataset.order);
    cards.forEach((c, i) => { const ok = c.dataset.order === sorted[i].dataset.order; c.classList.add("reveal"); c.classList.toggle("right", ok); c.classList.toggle("wrong", !ok); });
  });
  el.querySelector(".solve").addEventListener("click", () => {
    [...list.children].sort((a, b) => a.dataset.order - b.dataset.order).forEach((c) => { list.appendChild(c); c.classList.add("reveal", "right"); c.classList.remove("wrong"); });
  });
})();

// ---------- Agent-loop ----------
(function () {
  const el = document.getElementById("agentloop"); if (!el) return;
  const steps = [
    ["q", "user: Hoeveel orders waren er in maart?"],
    ["m", "model denkt na… wil een tool gebruiken"],
    ["t", "tool call: list_tables()"],
    ["r", "resultaat → in de context: CREATE TABLE orders (order_date TEXT, …)"],
    ["m", "model denkt na… wil nog een tool"],
    ["t", "tool call: run_sql(\"SELECT substr(order_date,1,4) jaar, COUNT(*) … WHERE maand = '03' GROUP BY jaar\")"],
    ["r", "resultaat → in de context: [[2025, 23], [2026, 27]]"],
    ["m", "model denkt na… geen tool meer nodig"],
    ["a", "antwoord: Geen jaar genoemd. Maart 2025: 23, maart 2026: 27. Welk jaar bedoel je?"],
  ];
  let i = -1; const log = el.querySelector(".log");
  function render() {
    el.querySelectorAll(".node").forEach((n) => n.classList.toggle("on", i >= 0 && n.dataset.k === steps[i][0]));
    log.innerHTML = steps.slice(0, i + 1).map((s, k) => `<div class="${k === i ? "hl" : ""}">${k + 1}. ${s[1].replace(/</g, "&lt;")}</div>`).join("") || "Klik op ‘Volgende stap’.";
    log.scrollTop = log.scrollHeight;
  }
  el.querySelector(".next").addEventListener("click", () => { i = Math.min(i + 1, steps.length - 1); render(); });
  el.querySelector(".reset").addEventListener("click", () => { i = -1; render(); });
  render();
})();

// ---------- Vaag vs specifiek ----------
(function () {
  const el = document.getElementById("vaag"); if (!el) return;
  el.querySelectorAll("[data-mode]").forEach((b) => b.addEventListener("click", () => {
    el.querySelectorAll(".mode").forEach((m) => (m.style.display = m.dataset.show === b.dataset.mode ? "" : "none"));
    el.querySelectorAll("[data-mode]").forEach((x) => x.classList.toggle("lime", x === b));
  }));
})();

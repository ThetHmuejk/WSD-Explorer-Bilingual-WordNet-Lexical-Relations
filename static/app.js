/* Bilingual WSD & Lexical Relation Explorer — frontend logic */

// ---------------------------------------------------------------- i18n
const I18N = {
  en: {
    tagline: "Bilingual WordNet Lexical Relations",
    badge: "Word Sense Disambiguation · WordNet",
    heroTitle: "Explore every sense of a word",
    heroSub: "Type an English word to disambiguate its senses and walk the WordNet graph — hypernyms, hyponyms, meronyms, antonyms and more.",
    searchPhW: "Type a word… e.g. bank, run, cell",
    searchPhS: "Type a sentence… e.g. I deposited money at the bank",
    searchBtn: "Explore",
    modeWord: "Word",
    modeSentence: "Sentence",
    pickWord: "Click a word to inspect its senses — dimmed tokens are function words",
    best: "best guess",
    noSenses: "No WordNet senses for this token.",
    tryThese: "Try:",
    sensesFound: n => `${n} sense${n === 1 ? "" : "s"} found for`,
    noResults: w => `No WordNet senses found for “${w}”.`,
    tryHint: "Try words like bank, run, light, cell, saw, mouse.",
    definition: "Definition",
    examples: "Examples",
    synonyms: "Synonyms in this synset",
    hierarchy: "Is-a hierarchy (root → sense)",
    hypernyms: "Hypernyms · broader terms",
    hyponyms: "Hyponyms · narrower terms",
    meronyms: "Meronyms · is a part of",
    holonyms: "Holonyms · has parts",
    antonyms: "Antonyms",
    similar: "Similar to",
    alsoSee: "Also see",
    entailments: "Entailments",
    causes: "Causes",
    verbGroups: "Verb groups",
    attributes: "Attributes",
    pertainyms: "Pertaining to",
    drf: "Derived forms",
    domains: "Domains",
    part: "Part",
    member: "Member",
    substance: "Substance",
    topic: "Topic",
    region: "Region",
    usage: "Usage",
    more: n => `+${n} more`,
    sense: "Sense",
    selectSense: "Select a sense on the left",
    footer: "Built with Flask · NLTK WordNet · Tailwind CSS — Data Linguistics project",
    pos: { n: "noun", v: "verb", a: "adjective", s: "satellite adj.", r: "adverb" },
  },
  mm: {
    tagline: "နှစ်ဘာသာ WordNet ဝေါဟာရဆက်စပ်မှု စနစ်",
    badge: "စကားလုံး အဓိပ္ပါယ်ခွဲခြားခြင်း · WordNet",
    heroTitle: "စကားလုံးတစ်လုံး၏ အဓိပ္ပါယ်အလုံးစုံကို ရှာဖွေပါ",
    heroSub: "အင်္ဂလိပ်စကားလုံး ရိုက်ထည့်ပြီး အဓိပ္ပါယ်များ ခွဲခြားကြည့်ပါ — hypernym, hyponym, meronym, antonym စသော WordNet ကွန်ရက်ကို လေ့လာနိုင်ပါတယ်။",
    searchPhW: "စကားလုံး ရိုက်ထည့်ပါ… ဥပမာ bank, run, cell",
    searchPhS: "ဝါကျ ရိုက်ထည့်ပါ… ဥပမာ I deposited money at the bank",
    searchBtn: "ရှာဖွေမည်",
    modeWord: "စကားလုံး",
    modeSentence: "ဝါကျ",
    pickWord: "အဓိပ္ပါယ် ကြည့်ရန် စကားလုံး နှိပ်ပါ — မှိန်ထားသော tokens များ ဆက်စပ်စကားလုံး များ ဖြစ်သည်",
    best: "ဖြစ်နိုင်ဆုံး",
    noSenses: "ဤ စကားလုံးအတွက် WordNet အဓိပ္ပါယ် မတွေ့ပါ။",
    tryThese: "စမ်းကြည့်ရန်:",
    sensesFound: n => `အဓိပ္ပါယ် ${n} ခု တွေ့ရှိသည် —`,
    noResults: w => `“${w}” အတွက် WordNet အဓိပ္ပါယ် မတွေ့ပါ။`,
    tryHint: "ဥပမာ — bank, run, light, cell, saw, mouse",
    definition: "အဓိပ္ပါယ် ဖွင့်ဆိုချက်",
    examples: "ဥပမာများ",
    synonyms: "ဤ synset ထဲမှ ကိုးကားချက်တူစကားလုံးများ",
    hierarchy: "အဆင့်အစဉ် (root → sense)",
    hypernyms: "Hypernyms · ပိုကျယ်သော ဝေါဟာရ",
    hyponyms: "Hyponyms · ပိုကျဉ်းသော ဝေါဟာရ",
    meronyms: "Meronyms · အစိတ်အပိုင်း ဖြစ်သည်",
    holonyms: "Holonyms · အစိတ်အပိုင်း ပါဝင်စေသည်",
    antonyms: "ဆန့်ကျင်ဘက်",
    similar: "ဆင်တူသော",
    alsoSee: "ဆက်စပ် ကြည့်ရန်",
    entailments: "ချေးငှား ဆက်စပ်မှု",
    causes: "အကြောင်း ဖြစ်စေသော",
    verbGroups: "ကြိယာ အုပ်စု",
    attributes: "ဂုဏ်အင်္ဂါရပ်",
    pertainyms: "ဆက်စပ် နာမ်ပုဒ်",
    drf: "ဆင်းလာစကားလုံး",
    domains: "နယ်ပယ်များ",
    part: "ပစ္စည်းအစိတ်အပိုင်း",
    member: "အဖွဲ့ဝင်",
    substance: "ပစ္စည်းဓာတ်",
    topic: "ခေါင်းစဉ်",
    region: "ဒေသ",
    usage: "အသုံးအနှုန်း",
    more: n => `နောက်ထပ် ${n} ခု`,
    sense: "အဓိပ္ပါယ်",
    selectSense: "ဘေးဘားမှ အဓိပ္ပါယ် ရွေးပါ",
    footer: "Flask · NLTK WordNet · Tailwind CSS ဖြင့် တည်ဆောက် — ဒေတာ ဘာသာဗေဒ ပရောဂျက်",
    pos: { n: "နာမ်", v: "ကြိယာ", a: "နာမ်ပုဒ်", s: "satellite နာမ်ပုဒ်", r: "ကြိယာနမ်းပုဒ်" },
  },
};

let lang = "en";
let mode = "word";          // "word" | "sentence"
let sentenceData = null;    // /api/sentence response
let activeToken = 0;        // index into sentenceData.tokens
const t = k => I18N[lang][k] ?? k;

const POS_STYLE = {
  n: "bg-sky-400/15 text-sky-300 border-sky-400/40",
  v: "bg-rose-400/15 text-rose-300 border-rose-400/40",
  a: "bg-amber-400/15 text-amber-300 border-amber-400/40",
  s: "bg-orange-400/15 text-orange-300 border-orange-400/40",
  r: "bg-violet-400/15 text-violet-300 border-violet-400/40",
};

const EXAMPLES = ["bank", "run", "cell", "light", "saw", "mouse", "crane", "bat"];
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

let currentData = null;
let selectedIdx = 0;

// ---------------------------------------------------------------- helpers
const posBadge = pos =>
  `<span class="px-2 py-0.5 rounded-md border text-[11px] font-semibold ${POS_STYLE[pos] || POS_STYLE.n}">${esc(t("pos")[pos] || pos)}</span>`;

const chip = (word, tip = "", extra = "") =>
  `<button class="chip inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full border border-slate-600/60 bg-ink-800/70 text-[13px] text-slate-200 ${extra}"
     data-word="${esc(word)}" title="${esc(tip)}">${esc(word)}</button>`;

const cardChip = c => chip(c.label, c.definition);

const lemmaChip = l => chip(l.name, l.synset ? l.synset.definition : "");

function relSection(title, icon, items, renderItem, open = false) {
  if (!items.length) return "";
  return `
  <details class="glass rounded-2xl overflow-hidden" ${open ? "open" : ""}>
    <summary class="flex items-center gap-3 px-5 py-4 select-none">
      <span class="w-7 h-7 rounded-lg bg-cyan-400/10 text-cyan-300 grid place-items-center text-sm">${icon}</span>
      <span class="font-semibold text-sm flex-1">${esc(title)}</span>
      <span class="text-[11px] px-2 py-0.5 rounded-full bg-slate-700/60 text-slate-300">${items.length}</span>
      <svg class="chev w-4 h-4 text-slate-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="m9 18 6-6-6-6" stroke-linecap="round"/></svg>
    </summary>
    <div class="px-5 pb-5 flex flex-wrap gap-2">${items.map(renderItem).join("")}</div>
  </details>`;
}

function groupedSection(title, icon, groups, open = false) {
  const nonEmpty = Object.entries(groups).filter(([, items]) => items.length);
  if (!nonEmpty.length) return "";
  const total = nonEmpty.reduce((n, [, i]) => n + i.length, 0);
  return `
  <details class="glass rounded-2xl overflow-hidden" ${open ? "open" : ""}>
    <summary class="flex items-center gap-3 px-5 py-4 select-none">
      <span class="w-7 h-7 rounded-lg bg-violet-400/10 text-violet-300 grid place-items-center text-sm">${icon}</span>
      <span class="font-semibold text-sm flex-1">${esc(title)}</span>
      <span class="text-[11px] px-2 py-0.5 rounded-full bg-slate-700/60 text-slate-300">${total}</span>
      <svg class="chev w-4 h-4 text-slate-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="m9 18 6-6-6-6" stroke-linecap="round"/></svg>
    </summary>
    <div class="px-5 pb-5 space-y-3">
      ${nonEmpty.map(([k, items]) => `
        <div>
          <div class="text-[11px] uppercase tracking-widest text-slate-500 mb-2">${esc(t(k))}</div>
          <div class="flex flex-wrap gap-2">${items.map(cardChip).join("")}</div>
        </div>`).join("")}
    </div>
  </details>`;
}

// ---------------------------------------------------------------- render
function renderSummary(data) {
  if (mode === "sentence" && sentenceData) {
    const tokenChips = sentenceData.tokens.map((tk, i) => {
      const sel = i === activeToken;
      const cls = sel
        ? "border-cyan-400/70 bg-cyan-400/15 text-cyan-200 font-semibold"
        : tk.is_stopword
          ? "border-slate-700/60 text-slate-500 hover:border-slate-500"
          : "border-slate-600/60 text-slate-200 hover:border-cyan-400/50 hover:bg-cyan-400/10";
      return `<button data-token="${i}" class="px-2.5 py-1 rounded-lg border text-sm transition ${cls}"
                title="${tk.count} senses">${esc(tk.text)}</button>`;
    }).join(" ");
    const tk = sentenceData.tokens[activeToken];
    const bestLine = tk.best
      ? `<span class="text-[11px] px-2 py-0.5 rounded-full bg-amber-400/15 text-amber-300 border border-amber-400/40">★ ${esc(t("best"))}: ${esc(tk.best)}</span>` : "";
    $("summary").innerHTML = `
      <div class="glass rounded-2xl px-5 py-4 space-y-3">
        <div class="flex flex-wrap gap-1.5 items-center">${tokenChips}</div>
        <div class="flex flex-wrap items-center gap-3 pt-2 border-t border-slate-700/50">
          <span class="text-sm">${esc(t("sensesFound")(tk.count))}
            <span class="font-bold text-cyan-300">“${esc(tk.word)}”</span></span>
          ${bestLine}
          <span class="text-[11px] text-slate-500 ml-auto">${esc(t("pickWord"))}</span>
        </div>
      </div>`;
    return;
  }
  const byPos = {};
  data.senses.forEach(s => { byPos[s.pos] = (byPos[s.pos] || 0) + 1; });
  const order = ["n", "v", "a", "s", "r"];
  $("summary").innerHTML = `
    <div class="flex flex-wrap items-center gap-3 glass rounded-2xl px-5 py-4">
      <div class="text-sm">${esc(t("sensesFound")(data.count))}
        <span class="font-bold text-cyan-300">“${esc(data.word)}”</span></div>
      <div class="flex flex-wrap gap-2 ml-auto">
        ${order.filter(p => byPos[p]).map(p =>
          `<span class="inline-flex items-center gap-1.5 text-[11px]">${posBadge(p)}
             <span class="text-slate-400">× ${byPos[p]}</span></span>`).join("")}
      </div>
    </div>`;
}

function renderSenseList(data) {
  if (!data.senses.length) {
    $("senseList").innerHTML = `<div class="p-4 text-xs text-slate-500">${esc(t("noSenses"))}</div>`;
    return;
  }
  $("senseList").innerHTML = data.senses.map((s, i) => `
    <div class="sense-item ${i === selectedIdx ? "active" : ""} rounded-xl border border-transparent p-3" data-sense="${i}">
      <div class="flex items-center gap-2 mb-1">
        <span class="text-[10px] font-bold text-slate-500">#${i + 1}</span>
        ${posBadge(s.pos)}
        ${s.id === data.best ? `<span class="text-[10px] font-bold text-amber-300">★ ${esc(t("best"))}</span>` : ""}
        <span class="text-[10px] text-slate-500 ml-auto font-mono">${esc(s.id)}</span>
      </div>
      <div class="font-semibold text-sm">${esc(s.lemmas.join(", "))}</div>
      <div class="text-xs text-slate-400 line-clamp-2 mt-0.5">${esc(s.definition)}</div>
    </div>`).join("");
}

function renderDetail(data) {
  const s = data.senses[selectedIdx];
  if (!s) { $("senseDetail").innerHTML = `<div class="glass rounded-2xl p-8 text-center text-slate-400">${esc(t("selectSense"))}</div>`; return; }

  const pathHtml = s.hypernym_path.length ? `
    <div class="glass rounded-2xl px-5 py-4">
      <div class="text-[11px] uppercase tracking-widest text-slate-500 mb-2">${esc(t("hierarchy"))}</div>
      <div class="flex flex-wrap items-center gap-y-2 text-sm">
        ${s.hypernym_path.map((c, i) =>
          `${i ? '<span class="mx-1.5 text-slate-600">›</span>' : ""}${chip(c.label, c.definition, i === s.hypernym_path.length - 1 ? "!border-cyan-400/60 !bg-cyan-400/15 text-cyan-200" : "")}`).join("")}
        <span class="mx-1.5 text-slate-600">›</span>
        <span class="px-3 py-1.5 rounded-full border border-violet-400/60 bg-violet-400/15 text-[13px] font-semibold text-violet-200">${esc(s.lemmas[0])}</span>
      </div>
    </div>` : "";

  const hypoExtra = s.hyponyms_total > s.hyponyms.length
    ? `<span class="text-[11px] text-slate-500 self-center">${esc(t("more")(s.hyponyms_total - s.hyponyms.length))}</span>` : "";

  $("senseDetail").innerHTML = `
    <div class="glass rounded-2xl p-6 animate-fade-up">
      <div class="flex flex-wrap items-center gap-2 mb-3">
        <span class="font-mono text-[11px] px-2 py-1 rounded-md bg-slate-800 text-slate-400">${esc(s.id)}</span>
        ${posBadge(s.pos)}
        <span class="text-[11px] px-2 py-1 rounded-md bg-slate-800 text-slate-400">${esc(s.lexname)}</span>
      </div>
      <h2 class="text-2xl font-bold capitalize">${esc(s.lemmas[0])}</h2>
      <div class="mt-1.5 flex flex-wrap gap-2">${s.lemmas.map(l =>
        `<span class="px-2.5 py-1 rounded-lg bg-slate-800/80 text-[12px] text-slate-300">${esc(l)}</span>`).join("")}
      </div>
      <div class="mt-4 border-l-2 border-cyan-400/50 pl-4">
        <div class="text-[11px] uppercase tracking-widest text-slate-500 mb-1">${esc(t("definition"))}</div>
        <p class="text-slate-200">${esc(s.definition)}</p>
      </div>
      ${s.examples.length ? `
        <div class="mt-4 border-l-2 border-violet-400/40 pl-4">
          <div class="text-[11px] uppercase tracking-widest text-slate-500 mb-1">${esc(t("examples"))}</div>
          <ul class="text-sm text-slate-400 italic space-y-1">${s.examples.map(e => `<li>“${esc(e)}”</li>`).join("")}</ul>
        </div>` : ""}
    </div>
    ${pathHtml}
    ${relSection(t("hypernyms"), "↑", s.hypernyms, cardChip, true)}
    ${s.hyponyms.length ? `
      <details class="glass rounded-2xl overflow-hidden" open>
        <summary class="flex items-center gap-3 px-5 py-4 select-none">
          <span class="w-7 h-7 rounded-lg bg-cyan-400/10 text-cyan-300 grid place-items-center text-sm">↓</span>
          <span class="font-semibold text-sm flex-1">${esc(t("hyponyms"))}</span>
          <span class="text-[11px] px-2 py-0.5 rounded-full bg-slate-700/60 text-slate-300">${s.hyponyms_total}</span>
          <svg class="chev w-4 h-4 text-slate-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="m9 18 6-6-6-6" stroke-linecap="round"/></svg>
        </summary>
        <div class="px-5 pb-5 flex flex-wrap gap-2">${s.hyponyms.map(cardChip).join("")}${hypoExtra}</div>
      </details>` : ""}
    ${groupedSection(t("meronyms"), "◧", s.meronyms)}
    ${groupedSection(t("holonyms"), "◨", s.holonyms)}
    ${relSection(t("antonyms"), "⇄", s.antonyms, lemmaChip)}
    ${relSection(t("similar"), "≈", s.similar_tos, cardChip)}
    ${relSection(t("alsoSee"), "↔", s.also_sees, cardChip)}
    ${relSection(t("entailments"), "⊨", s.entailments, cardChip)}
    ${relSection(t("causes"), "→", s.causes, cardChip)}
    ${relSection(t("verbGroups"), "≡", s.verb_groups, cardChip)}
    ${relSection(t("attributes"), "◆", s.attributes, cardChip)}
    ${relSection(t("pertainyms"), "∝", s.pertainyms, lemmaChip)}
    ${relSection(t("drf"), "∂", s.derivationally_related_forms, lemmaChip)}
    ${groupedSection(t("domains"), "◈", s.domains)}
  `;
}

function renderAll() {
  if (!currentData) return;
  renderSummary(currentData);
  renderSenseList(currentData);
  renderDetail(currentData);
}

// ---------------------------------------------------------------- search
async function doSentenceSearch(sentence) {
  try {
    const res = await fetch(`/api/sentence?q=${encodeURIComponent(sentence)}`);
    const data = await res.json();
    $("loading").classList.add("hidden");
    if (!data.tokens || !data.tokens.length) {
      $("notice").classList.remove("hidden");
      $("noticeText").innerHTML = `${esc(t("noResults")(sentence))}<div class="mt-2 text-xs">${esc(t("tryHint"))}</div>`;
      return;
    }
    sentenceData = data;
    activeToken = data.tokens.findIndex(x => !x.is_stopword && x.count);
    if (activeToken < 0) activeToken = 0;
    currentData = data.tokens[activeToken];
    selectedIdx = Math.max(0, currentData.senses.findIndex(s => s.id === currentData.best));
    renderAll();
    $("results").classList.remove("hidden");
    $("results").scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (e) {
    $("loading").classList.add("hidden");
    $("notice").classList.remove("hidden");
    $("noticeText").textContent = String(e);
  }
}

async function doSearch(raw) {
  const word = (raw ?? $("searchInput").value).trim();
  if (!word) return;
  $("searchInput").value = word;
  hideSuggest();
  $("results").classList.add("hidden");
  $("notice").classList.add("hidden");
  $("loading").classList.remove("hidden");
  if (mode === "sentence") { doSentenceSearch(word); return; }
  sentenceData = null;

  try {
    const res = await fetch(`/api/word?q=${encodeURIComponent(word)}`);
    const data = await res.json();
    $("loading").classList.add("hidden");
    if (!data.count) {
      $("notice").classList.remove("hidden");
      $("noticeText").innerHTML = `${esc(t("noResults")(word))}<div class="mt-2 text-xs">${esc(t("tryHint"))}</div>`;
      return;
    }
    currentData = data;
    selectedIdx = 0;
    renderAll();
    $("results").classList.remove("hidden");
    location.hash = encodeURIComponent(data.word);
    $("results").scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (e) {
    $("loading").classList.add("hidden");
    $("notice").classList.remove("hidden");
    $("noticeText").textContent = String(e);
  }
}

// ---------------------------------------------------------------- suggest
let suggestTimer = null;
function hideSuggest() { $("suggestBox").classList.add("hidden"); }

$("searchInput").addEventListener("input", e => {
  clearTimeout(suggestTimer);
  const q = e.target.value.trim();
  if (q.length < 2) return hideSuggest();
  suggestTimer = setTimeout(async () => {
    const res = await fetch(`/api/suggest?q=${encodeURIComponent(q)}`);
    const items = await res.json();
    if (!items.length) return hideSuggest();
    $("suggestBox").innerHTML = items.map(w =>
      `<button class="w-full text-left px-4 py-2.5 text-sm hover:bg-cyan-400/10 transition" data-fill="${esc(w)}">${esc(w)}</button>`).join("");
    $("suggestBox").classList.remove("hidden");
  }, 180);
});

document.addEventListener("click", e => {
  const fill = e.target.closest("[data-fill]");
  if (fill) {
    $("searchInput").value = fill.dataset.fill;
    hideSuggest();
    doSearch();
    return;
  }
  const tk = e.target.closest("[data-token]");
  if (tk) {
    activeToken = +tk.dataset.token;
    currentData = sentenceData.tokens[activeToken];
    selectedIdx = Math.max(0, currentData.senses.findIndex(s => s.id === currentData.best));
    renderAll();
    return;
  }
  const w = e.target.closest("[data-word]");
  if (w) { setMode("word"); doSearch(w.dataset.word); return; }
  const s = e.target.closest("[data-sense]");
  if (s) {
    selectedIdx = +s.dataset.sense;
    renderSenseList(currentData);
    renderDetail(currentData);
    return;
  }
  if (!e.target.closest("#suggestBox") && e.target.id !== "searchInput") hideSuggest();
});

$("searchInput").addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });
$("searchBtn").addEventListener("click", () => doSearch());

// ---------------------------------------------------------------- language
function setMode(m) {
  mode = m;
  $("modeWord").className = `px-4 py-2 transition ${mode === "word" ? "bg-cyan-400 text-ink-950" : "text-slate-300"}`;
  $("modeSentence").className = `px-4 py-2 transition ${mode === "sentence" ? "bg-cyan-400 text-ink-950" : "text-slate-300"}`;
  $("searchInput").placeholder = t(mode === "word" ? "searchPhW" : "searchPhS");
  if (m === "word") sentenceData = null;
}

$("modeWord").addEventListener("click", () => setMode("word"));
$("modeSentence").addEventListener("click", () => setMode("sentence"));

function applyLang() {
  document.querySelectorAll("[data-i18n]").forEach(el => { el.textContent = t(el.dataset.i18n); });
  document.querySelectorAll("[data-i18n-ph]").forEach(el => {
    el.placeholder = t(mode === "word" ? "searchPhW" : "searchPhS");
  });
  $("langEn").className = `px-3.5 py-1.5 transition ${lang === "en" ? "bg-cyan-400 text-ink-950" : "text-slate-300"}`;
  $("langMm").className = `px-3.5 py-1.5 transition ${lang === "mm" ? "bg-cyan-400 text-ink-950" : "text-slate-300"}`;
  $("exampleChips").innerHTML =
    `<span class="text-slate-500 self-center">${esc(t("tryThese"))}</span>` +
    EXAMPLES.map(w => chip(w)).join("");
  setMode(mode);
  renderAll();
}

$("langEn").addEventListener("click", () => { lang = "en"; applyLang(); });
$("langMm").addEventListener("click", () => { lang = "mm"; applyLang(); });

// ---------------------------------------------------------------- boot
applyLang();
const initial = decodeURIComponent(location.hash.slice(1));
if (initial) doSearch(initial);

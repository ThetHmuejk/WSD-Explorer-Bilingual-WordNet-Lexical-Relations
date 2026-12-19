"""
Generate WSD_Lexical_Explorer.pptx — presentation slides for the
Bilingual WSD & Lexical Relation Explorer project.

Usage:  python make_slides.py
"""

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt, Emu

# ---------------------------------------------------------------- theme
BG = RGBColor(0x07, 0x0B, 0x14)
PANEL = RGBColor(0x12, 0x1C, 0x33)
PANEL2 = RGBColor(0x1A, 0x27, 0x44)
CYAN = RGBColor(0x22, 0xD3, 0xEE)
VIOLET = RGBColor(0x8B, 0x5C, 0xF6)
ROSE = RGBColor(0xFB, 0x71, 0x85)
AMBER = RGBColor(0xFB, 0xBF, 0x24)
GREEN = RGBColor(0x34, 0xD3, 0x99)
TEXT = RGBColor(0xE2, 0xE8, 0xF0)
MUTED = RGBColor(0x94, 0xA3, 0xB8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

SW, SH = Inches(13.333), Inches(7.5)
MM_FONT = "Myanmar Text"

prs = Presentation()
prs.slide_width = SW
prs.slide_height = SH
BLANK = prs.slide_layouts[6]


def new_slide():
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    bg.fill.solid(); bg.fill.fore_color.rgb = BG
    bg.line.fill.background()
    bg.shadow.inherit = False
    return s


def rect(s, x, y, w, h, fill=PANEL, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb = fill
    if line:
        r.line.color.rgb = line; r.line.width = Pt(1.2)
    else:
        r.line.fill.background()
    r.shadow.inherit = False
    return r


def txt(s, x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
        space_after=6, line_spacing=1.0):
    """runs: list of paragraphs; each paragraph is a list of
    (text, size, color, bold[, font]) tuples."""
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        p.line_spacing = line_spacing
        for spec in para:
            text, size, color, bold = spec[:4]
            font = spec[4] if len(spec) > 4 else "Inter"
            r = p.add_run(); r.text = text
            r.font.size = Pt(size); r.font.bold = bold
            r.font.color.rgb = color; r.font.name = font
    return box


def bullets(s, x, y, w, h, items, size=15, color=TEXT, gap=8):
    paras = []
    for it in items:
        if isinstance(it, tuple):  # (lead, rest)
            paras.append([(it[0], size, CYAN, True), (it[1], size, color, False)])
        else:
            paras.append([("•  ", size, CYAN, True), (it, size, color, False)])
    return txt(s, x, y, w, h, paras, space_after=gap, line_spacing=1.08)


def header(s, kicker, title, accent=CYAN):
    txt(s, 0.7, 0.45, 12, 0.35, [[(kicker.upper(), 12, accent, True)]])
    txt(s, 0.7, 0.78, 12, 0.8, [[(title, 32, TEXT, True)]])
    line = rect(s, 0.7, 1.5, 1.4, 0.045, fill=accent, shape=MSO_SHAPE.RECTANGLE)


def arrow(s, x1, y1, x2, y2, color=MUTED):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color; c.line.width = Pt(1.8)
    return c


def node(s, x, y, w, h, label, fill=PANEL2, line=CYAN, size=13, color=TEXT, bold=True):
    n = rect(s, x, y, w, h, fill=fill, line=line)
    tf = n.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
    return n


# ================================================================ 1 title
s = new_slide()
rect(s, 0, 0, 13.333, 0.12, fill=CYAN, shape=MSO_SHAPE.RECTANGLE)
txt(s, 1.0, 2.0, 11.3, 0.5, [[("DATA LINGUISTICS PROJECT", 14, CYAN, True)]], align=PP_ALIGN.CENTER)
txt(s, 0.8, 2.5, 11.7, 1.8,
    [[("Bilingual WSD & Lexical", 48, TEXT, True)],
     [("Relation Explorer", 48, CYAN, True)]], align=PP_ALIGN.CENTER)
txt(s, 1.0, 4.6, 11.3, 0.6,
    [[("Word Sense Disambiguation powered by Princeton WordNet — English / ", 16, MUTED, False),
      ("မြန်မာ", 16, MUTED, False, MM_FONT), (" interface", 16, MUTED, False)]],
    align=PP_ALIGN.CENTER)
for i, w in enumerate(["bank", "run", "cell", "light"]):
    node(s, 3.9 + i * 1.45, 5.5, 1.25, 0.55, w, fill=PANEL2, line=VIOLET, size=14)

# ================================================================ 2 agenda
s = new_slide()
header(s, "Overview", "What this project covers")
cards = [
    ("01", "The WSD problem", "One word, many meanings — how do we pick the right sense?"),
    ("02", "WordNet", "A lexical database organised by meaning (synsets), not alphabet."),
    ("03", "Lexical relations", "Hypernymy, hyponymy, meronymy, antonymy, entailment…"),
    ("04", "The web app", "Flask + NLTK backend, Tailwind UI, EN / မြန်မာ bilingual."),
]
for i, (n, t_, d) in enumerate(cards):
    x = 0.7 + (i % 2) * 6.1; y = 1.95 + (i // 2) * 2.35
    rect(s, x, y, 5.9, 2.1, fill=PANEL)
    txt(s, x + 0.35, y + 0.28, 1.2, 0.9, [[(n, 34, CYAN, True)]])
    txt(s, x + 1.35, y + 0.3, 4.3, 0.5, [[(t_, 19, TEXT, True)]])
    txt(s, x + 1.35, y + 0.85, 4.3, 1.1, [[(d, 13, MUTED, False)]], line_spacing=1.15)

# ================================================================ 3 WSD problem
s = new_slide()
header(s, "The problem", "Word Sense Disambiguation (WSD)")
txt(s, 0.7, 1.8, 6.0, 1.0,
    [[("Polysemy: ", 16, ROSE, True),
      ("one word-form carries several related meanings. A system must pick the "
       "intended sense from context.", 16, TEXT, False)]], line_spacing=1.2)
bullets(s, 0.7, 3.0, 5.8, 3.6, [
    ("Task: ", "map a word in context → the correct synset (sense) in a dictionary."),
    ("Why it matters: ", "machine translation, search, question answering, text analytics."),
    ("Approaches: ", "dictionary/knowledge-based (Lesk, graph metrics), supervised ML, LLM-era embedding matching."),
], size=15)
# example panel
rect(s, 7.0, 1.9, 5.6, 4.6, fill=PANEL)
txt(s, 7.35, 2.2, 5.0, 0.5, [[("“bank” — same string, 18 senses", 15, CYAN, True)]])
rows = [
    ("deposited money at the bank", "bank.n.02", "financial institution", VIOLET),
    ("sat on the river bank", "bank.n.01", "sloping land beside water", CYAN),
    ("a bank of switches", "bank.n.10", "an arrangement of similar objects", AMBER),
]
for i, (sent, sid, gloss, c) in enumerate(rows):
    y = 2.8 + i * 1.2
    rect(s, 7.35, y, 4.95, 1.0, fill=PANEL2, line=c)
    txt(s, 7.55, y + 0.12, 4.6, 0.4, [[(sent, 13, TEXT, True)]])
    txt(s, 7.55, y + 0.5, 4.6, 0.4, [[(sid + " — " + gloss, 11, c, False)]])

# ================================================================ 4 WordNet
s = new_slide()
header(s, "Lexical database", "What is WordNet?")
stats = [("117,659", "synsets"), ("~155k", "word forms"), ("~207k", "word-sense pairs"), ("1985", "started at Princeton")]
for i, (v, l) in enumerate(stats):
    x = 0.7 + i * 3.1
    rect(s, x, 1.9, 2.8, 1.3, fill=PANEL)
    txt(s, x, 2.05, 2.8, 0.6, [[(v, 26, CYAN, True)]], align=PP_ALIGN.CENTER)
    txt(s, x, 2.65, 2.8, 0.4, [[(l, 12, MUTED, False)]], align=PP_ALIGN.CENTER)
bullets(s, 0.7, 3.7, 6.0, 3.2, [
    ("Synset = ", "a set of synonyms standing for one concept: {car, auto, automobile, motorcar}."),
    ("Organised by meaning ", "— every synset links to others via semantic relations, forming a giant graph."),
    ("POS coverage: ", "nouns, verbs, adjectives, adverbs each with their own relation patterns."),
    ("Freely available ", "through NLTK: `from nltk.corpus import wordnet`."),
], size=14)
rect(s, 7.2, 3.7, 5.4, 3.1, fill=PANEL)
txt(s, 7.55, 3.95, 4.8, 0.4, [[("“car” = 5 synsets", 15, CYAN, True)]])
car_rows = [("car.n.01", "motor vehicle"), ("car.n.02", "railway carriage"),
            ("car.n.03", "airship gondola"), ("car.n.04", "elevator cab"), ("cable_car.n.01", "cable car")]
for i, (sid, g) in enumerate(car_rows):
    txt(s, 7.55, 4.45 + i * 0.45, 4.8, 0.4,
        [[(sid + "  ", 12, VIOLET, True), (g, 12, TEXT, False)]])

# ================================================================ 5 hyper/hypo
s = new_slide()
header(s, "Relation I", "Hypernymy & Hyponymy — “is-a”")
bullets(s, 0.7, 1.9, 4.4, 4.6, [
    ("Hypernym: ", "the broader category — animal is a hypernym of dog."),
    ("Hyponym: ", "the narrower kind — beagle is a hyponym of dog."),
    ("Transitive ", "and forms the noun taxonomy of WordNet — every noun climbs to the root {entity}."),
    ("WSD uses it: ", "senses sharing a nearby hypernym are usually the right neighbourhood."),
], size=14)
chain = [("entity", CYAN), ("physical entity", CYAN), ("animal", CYAN), ("dog", VIOLET), ("beagle", ROSE)]
for i, (label, c) in enumerate(chain):
    y = 1.9 + i * 1.0
    node(s, 6.4, y, 3.4, 0.72, label, fill=PANEL2, line=c, size=15)
    if i < len(chain) - 1:
        arrow(s, 8.1, y + 0.72, 8.1, y + 1.0, color=CYAN)
txt(s, 10.1, 3.1, 2.9, 0.9, [[("↑ HYPERNYM (broader)", 12, CYAN, True)]])
txt(s, 10.1, 4.0, 2.9, 0.9, [[("↓ HYPONYM (narrower)", 12, ROSE, True)]])

# ================================================================ 6 mero/holo
s = new_slide()
header(s, "Relation II", "Meronymy & Holonymy — “part-of”")
bullets(s, 0.7, 1.9, 4.4, 3.4, [
    ("Meronym: ", "X is a part of Y — wheel is a meronym of car."),
    ("Holonym: ", "the inverse — car is a holonym of wheel."),
    ("Three subtypes ", "in WordNet (right panel)."),
    ("Unlike is-a, ", "part-of is only partly transitive — a finger is not a part of a person directly."),
], size=14)
parts = [("Part meronym", "finger → hand, wheel → car", CYAN),
         ("Member meronym", "tree → forest, juror → jury", VIOLET),
         ("Substance meronym", "water → ice, aluminium → aircraft", AMBER)]
for i, (t_, ex, c) in enumerate(parts):
    y = 1.95 + i * 1.5
    rect(s, 5.7, y, 6.9, 1.3, fill=PANEL, line=c)
    txt(s, 6.05, y + 0.18, 6.3, 0.45, [[(t_, 16, c, True)]])
    txt(s, 6.05, y + 0.68, 6.3, 0.45, [[("e.g.  " + ex, 13, TEXT, False)]])

# ================================================================ 7 other relations
s = new_slide()
header(s, "Relation III", "Antonyms, verb relations & more")
cols = [
    ("Antonymy", "opposite senses — hot ↔ cold, rise ↔ fall", ROSE),
    ("Troponymy", "verb “manner-of” — stroll is a way to walk", CYAN),
    ("Entailment", "verb necessity — snore ⇒ sleep; buy ⇒ pay", VIOLET),
    ("Similar to", "adjective clusters — dry ≈ thirsty ≈ cold", AMBER),
    ("Pertainym", "adj of a noun — dental ⊥ tooth", GREEN),
    ("Derivation", "morphological family — logic → logical → logician", CYAN),
]
for i, (t_, d, c) in enumerate(cols):
    x = 0.7 + (i % 3) * 4.15; y = 2.0 + (i // 3) * 2.35
    rect(s, x, y, 3.95, 2.05, fill=PANEL, line=c)
    txt(s, x + 0.3, y + 0.3, 3.4, 0.5, [[(t_, 17, c, True)]])
    txt(s, x + 0.3, y + 0.9, 3.4, 1.0, [[(d, 13, TEXT, False)]], line_spacing=1.15)

# ================================================================ 8 architecture
s = new_slide()
header(s, "Implementation", "System architecture")
steps = [
    ("Browser UI", "Tailwind CSS SPA — search, sense sidebar,\nrelation cards, EN/MM toggle", CYAN),
    ("Flask REST API", "/api/word?q=bank → JSON\n/api/suggest → autocomplete", VIOLET),
    ("NLTK WordNet", "wn.synsets(w) → hypernyms(),\nhyponyms(), meronyms(), …", ROSE),
]
for i, (t_, d, c) in enumerate(steps):
    x = 0.8 + i * 4.3
    rect(s, x, 2.6, 3.7, 2.2, fill=PANEL, line=c)
    txt(s, x, 2.85, 3.7, 0.5, [[(t_, 18, c, True)]], align=PP_ALIGN.CENTER)
    txt(s, x + 0.3, 3.45, 3.1, 1.2, [[(d, 12.5, TEXT, False)]], align=PP_ALIGN.CENTER, line_spacing=1.2)
    if i < 2:
        arrow(s, x + 3.7, 3.7, x + 4.3, 3.7, color=CYAN)
txt(s, 0.8, 5.4, 11.7, 1.4,
    [[("Data flow: ", 14, CYAN, True),
      ("user types a word → Flask resolves synsets (with morphological fallback) → "
       "each synset is serialised with ~15 relation types → the UI renders clickable "
       "relation cards; clicking any chip explores that synset.", 14, TEXT, False)]],
    line_spacing=1.25)

# ================================================================ 9 features
s = new_slide()
header(s, "The app", "Feature walkthrough")
feats = [
    ("Sense sidebar", "every synset listed with POS badge + gloss preview"),
    ("Is-a breadcrumb", "full hypernym path from {entity} down to the sense"),
    ("15+ relation sections", "hypernym, hyponym, meronym (part/member/substance), holonym, antonym, entailment, cause, similar-to, pertainym, derived forms, domains"),
    ("Graph explorer", "click any related word to jump to its own senses"),
    ("Autocomplete", "prefix suggestions from all 155k WordNet lemmas"),
    ("Deep links", "word stored in URL hash — shareable searches"),
]
for i, (t_, d) in enumerate(feats):
    x = 0.7 + (i % 2) * 6.1; y = 1.95 + (i // 2) * 1.75
    rect(s, x, y, 5.9, 1.55, fill=PANEL)
    txt(s, x + 0.35, y + 0.2, 5.3, 0.45, [[(t_, 16, CYAN, True)]])
    txt(s, x + 0.35, y + 0.7, 5.3, 0.8, [[(d, 12, MUTED, False)]], line_spacing=1.12)

# ================================================================ 10 bilingual
s = new_slide()
header(s, "Bilingual design", "English / မြန်မာ interface")
rect(s, 0.7, 2.0, 5.9, 4.3, fill=PANEL)
txt(s, 1.05, 2.3, 5.2, 0.5, [[("English", 18, CYAN, True)]])
bullets(s, 1.05, 2.9, 5.3, 3.2, [
    "Full technical vocabulary",
    "Relation names in linguistics terms",
    "Glosses & examples kept in English",
], size=14)
rect(s, 6.85, 2.0, 5.75, 4.3, fill=PANEL)
txt(s, 7.2, 2.3, 5.1, 0.5, [[("မြန်မာ", 18, VIOLET, True, MM_FONT)]])
txt(s, 7.2, 2.95, 5.1, 3.2, [
    [("•  ", 14, VIOLET, True, MM_FONT), ("UI စာသားအစုံအလင် ဘာသာပြန်ထား", 14, TEXT, False, MM_FONT)],
    [("•  ", 14, VIOLET, True, MM_FONT), ("နာမ် / ကြိယာ / နာမ်ပုဒ် / ကြိယာနမ်းပုဒ် POS labels", 14, TEXT, False, MM_FONT)],
    [("•  ", 14, VIOLET, True, MM_FONT), ("Noto Sans Myanmar + Myanmar Text fonts", 14, TEXT, False)],
], space_after=10, line_spacing=1.15)

# ================================================================ 11 stack
s = new_slide()
header(s, "Under the hood", "Technology stack")
stack = [
    ("Backend", "Python 3 · Flask — REST endpoint serialising synsets to JSON", CYAN),
    ("Lexical data", "NLTK + WordNet 3.1 (Open Multilingual Wordnet loaded)", VIOLET),
    ("Frontend", "Tailwind CSS · vanilla JS — glassmorphism dark UI", ROSE),
    ("Slides", "python-pptx — this deck is generated by code", AMBER),
]
for i, (t_, d, c) in enumerate(stack):
    y = 1.95 + i * 1.25
    rect(s, 0.7, y, 11.9, 1.05, fill=PANEL, line=c)
    txt(s, 1.05, y + 0.28, 2.6, 0.5, [[(t_, 16, c, True)]])
    txt(s, 3.8, y + 0.32, 8.5, 0.5, [[(d, 14, TEXT, False)]])

# ================================================================ 12 closing
s = new_slide()
header(s, "Wrap-up", "Conclusion & future work")
bullets(s, 0.7, 2.0, 6.0, 4.4, [
    ("Built: ", "a working WSD explorer on real WordNet data — 18 senses of “bank”, live."),
    ("Demonstrates: ", "polysemy, synsets, is-a and part-of networks, verb entailment."),
    ("Bilingual UX: ", "full မြန်မာ interface layer over English lexical data."),
], size=15)
rect(s, 7.1, 2.0, 5.5, 4.4, fill=PANEL)
txt(s, 7.45, 2.3, 5.0, 0.5, [[("Future work", 17, CYAN, True)]])
bullets(s, 7.45, 2.95, 4.8, 3.2, [
    "Disambiguate whole sentences (context-aware WSD)",
    "Lesk / similarity ranking to suggest the best sense",
    "Burmese lemmas via Open Multilingual Wordnet",
    "Visual D3 graph of the relation neighbourhood",
], size=13, color=TEXT)
txt(s, 0.7, 6.8, 12, 0.4, [[("Thank you — devin.ai/devin", 11, MUTED, False)]], align=PP_ALIGN.RIGHT)

prs.save("WSD_Lexical_Explorer.pptx")
print("Saved WSD_Lexical_Explorer.pptx —", len(prs.slides._sldIdLst), "slides")

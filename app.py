"""
Bilingual WSD & Lexical Relation Explorer — Flask backend.

Serves the single-page UI and exposes a JSON API backed by NLTK's WordNet:
  GET /                -> explorer UI
  GET /api/word?q=...  -> all senses (WSD) + lexical relations for a word
  GET /api/suggest?q=..-> lemma prefix suggestions for the search box
"""

import re
from bisect import bisect_left
from functools import lru_cache

from flask import Flask, jsonify, render_template, request
from nltk.corpus import wordnet as wn
from nltk.wsd import lesk

app = Flask(__name__)

POS_NAMES = {
    "n": "noun",
    "v": "verb",
    "a": "adjective",
    "s": "adjective",
    "r": "adverb",
}

# Cap each relation list so very broad synsets (e.g. "entity") stay usable.
MAX_RELATED = 60

WORD_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")

# Function words are still disambiguated but displayed dimmed in sentence mode.
STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "than", "so", "as",
    "of", "in", "on", "at", "to", "for", "with", "by", "from", "about",
    "into", "over", "under", "through", "up", "down", "off", "out",
    "i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us",
    "them", "my", "your", "his", "its", "our", "their", "this", "that",
    "these", "those", "who", "whom", "whose", "which", "what", "when",
    "where", "why", "how", "all", "any", "both", "each", "few", "more",
    "most", "other", "some", "such", "no", "not", "only", "own", "same",
    "too", "very", "just", "also", "is", "am", "are", "was", "were", "be",
    "been", "being", "do", "does", "did", "have", "has", "had", "having",
    "will", "would", "shall", "should", "may", "might", "must", "can",
    "could", "there", "here", "again", "once", "because", "until", "while",
    "during", "before", "after", "between", "nor", "either", "neither",
}


def card(synset):
    """Compact serialisation of a synset for relation lists."""
    return {
        "id": synset.name(),
        "label": synset.name().split(".")[0].replace("_", " "),
        "definition": synset.definition(),
        "pos": synset.pos(),
        "pos_name": POS_NAMES.get(synset.pos(), synset.pos()),
    }


def cards(synsets, limit=MAX_RELATED):
    return [card(s) for s in synsets[:limit]]


def lemma_entries(synset, getter):
    """Serialise a lemma-level relation (antonyms, pertainyms, DRDFs).

    `getter(lemma)` returns a list of Lemma objects. Results are deduplicated
    on (lemma name, synset id) pairs.
    """
    seen, out = set(), []
    for lemma in synset.lemmas():
        for rel in getter(lemma):
            key = (rel.name(), rel.synset().name())
            if key in seen:
                continue
            seen.add(key)
            out.append(
                {
                    "name": rel.name().replace("_", " "),
                    "synset": card(rel.synset()),
                }
            )
    return out[:MAX_RELATED]


def sense_payload(synset):
    """Full WSD record for one synset."""
    paths = synset.hypernym_paths()
    path = [card(s) for s in paths[0]] if paths else []

    meronyms = {
        "part": cards(synset.part_meronyms()),
        "member": cards(synset.member_meronyms()),
        "substance": cards(synset.substance_meronyms()),
    }
    holonyms = {
        "part": cards(synset.part_holonyms()),
        "member": cards(synset.member_holonyms()),
        "substance": cards(synset.substance_holonyms()),
    }

    hyponyms = synset.hyponyms()
    return {
        "id": synset.name(),
        "pos": synset.pos(),
        "pos_name": POS_NAMES.get(synset.pos(), synset.pos()),
        "lexname": synset.lexname().split(".", 1)[-1],
        "lemmas": [l.name().replace("_", " ") for l in synset.lemmas()],
        "definition": synset.definition(),
        "examples": synset.examples(),
        "hypernym_path": path,
        "hypernyms": cards(synset.hypernyms() + synset.instance_hypernyms()),
        "hyponyms": cards(hyponyms + synset.instance_hyponyms()),
        "hyponyms_total": len(hyponyms) + len(synset.instance_hyponyms()),
        "meronyms": meronyms,
        "holonyms": holonyms,
        "antonyms": lemma_entries(synset, lambda l: l.antonyms()),
        "pertainyms": lemma_entries(synset, lambda l: l.pertainyms()),
        "derivationally_related_forms": lemma_entries(
            synset, lambda l: l.derivationally_related_forms()
        ),
        "also_sees": cards(synset.also_sees()),
        "similar_tos": cards(synset.similar_tos()),
        "entailments": cards(synset.entailments()),
        "causes": cards(synset.causes()),
        "verb_groups": cards(synset.verb_groups()),
        "attributes": cards(synset.attributes()),
        "domains": {
            "topic": cards(synset.topic_domains()),
            "region": cards(synset.region_domains()),
            "usage": cards(synset.usage_domains()),
        },
    }


def lookup(word):
    """Resolve a query to synsets, falling back to morphology (cars -> car)."""
    normalised = word.strip().lower().replace(" ", "_")
    if not normalised:
        return "", []
    synsets = wn.synsets(normalised)
    if not synsets:
        for pos in ("n", "v", "a", "r"):
            base = wn.morphy(normalised, pos)
            if base and base != normalised:
                synsets = wn.synsets(base)
                if synsets:
                    normalised = base
                    break
    return normalised, synsets


@lru_cache(maxsize=1)
def lemmata():
    return sorted({name for name in wn.all_lemma_names()})


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/word")
def api_word():
    query = request.args.get("q", "")
    word, synsets = lookup(query)
    if not word:
        return jsonify({"error": "empty query"}), 400
    return jsonify(
        {
            "word": word.replace("_", " "),
            "count": len(synsets),
            "senses": [sense_payload(s) for s in synsets],
        }
    )


@app.route("/api/sentence")
def api_sentence():
    """Disambiguate every token of a sentence.

    Each token is resolved to synsets like /api/word, and NLTK's Lesk
    algorithm additionally guesses the most likely sense using the whole
    sentence as context.
    """
    sentence = request.args.get("q", "").strip()
    if not sentence:
        return jsonify({"error": "empty query"}), 400

    texts = [m.group(0) for m in WORD_RE.finditer(sentence)][:60]
    context = [t.lower() for t in texts]
    tokens = []
    for text in texts:
        word, synsets = lookup(text)
        is_stop = text.lower() in STOPWORDS
        best = None
        if synsets and not is_stop:
            try:
                guess = lesk(context, word)
                best = guess.name() if guess else None
            except Exception:
                pass
        tokens.append(
            {
                "text": text,
                "word": word.replace("_", " ") if word else text,
                "is_stopword": is_stop,
                "count": len(synsets),
                "best": best,
                "senses": [sense_payload(s) for s in synsets],
            }
        )
    return jsonify({"sentence": sentence, "tokens": tokens})


@app.route("/api/suggest")
def api_suggest():
    q = request.args.get("q", "").strip().lower().replace(" ", "_")
    if len(q) < 2:
        return jsonify([])
    words = lemmata()
    idx = bisect_left(words, q)
    out = []
    while idx < len(words) and words[idx].startswith(q) and len(out) < 8:
        out.append(words[idx].replace("_", " "))
        idx += 1
    return jsonify(out)


if __name__ == "__main__":
    lemmata()  # warm the suggestion index before serving
    app.run(debug=False, host="127.0.0.1", port=5000)

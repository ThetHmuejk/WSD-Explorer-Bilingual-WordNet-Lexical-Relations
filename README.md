# Bilingual WSD & Lexical Relation Explorer

A web app that performs **Word Sense Disambiguation (WSD)** over Princeton's
**WordNet**: type an English word and explore every sense together with its
lexical relations — hypernyms, hyponyms, meronyms, holonyms, antonyms,
entailments, derived forms and more. UI is bilingual (English / မြန်မာ).

## Setup

```bash
pip install -r requirements.txt
python -c "import nltk; nltk.download('wordnet')"
```

## Run

```bash
python app.py
# open http://127.0.0.1:5000
```

## API

| Endpoint | Description |
|---|---|
| `GET /api/word?q=bank` | All senses + relations (JSON) |
| `GET /api/suggest?q=ba` | Lemma prefix suggestions |

## Slides

```bash
python make_slides.py   # generates WSD_Lexical_Explorer.pptx
```

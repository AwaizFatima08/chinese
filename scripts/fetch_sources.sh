#!/bin/bash
# fetch_sources.sh — downloads the open data the content pipeline needs into data/raw/.
# Sources (see docs/content-pipeline.md for licences):
#   complete-hsk-vocabulary (MIT)         — HSK word lists with pinyin + CC-CEDICT meanings
#   makemeahanzi graphics.txt (Arphic PL) — stroke paths + medians for stroke-order writing
#   makemeahanzi dictionary.txt (LGPL)    — per-character readings, build-time fallback only
#   Tatoeba cmn/eng exports (CC BY 2.0 FR) — example sentences
set -e
RAW="$(cd "$(dirname "$0")/.." && pwd)/data/raw"
mkdir -p "$RAW"
cd "$RAW"
curl -sS -L -o complete.min.json https://raw.githubusercontent.com/drkameleon/complete-hsk-vocabulary/main/complete.min.json
curl -sS -L -o mmah_COPYING https://raw.githubusercontent.com/skishore/makemeahanzi/master/COPYING
curl -sS -L -o mmah_APL_LICENSE https://raw.githubusercontent.com/skishore/makemeahanzi/master/APL/english/ARPHICPL.TXT
curl -sS -L -o mmah_dictionary.txt https://raw.githubusercontent.com/skishore/makemeahanzi/master/dictionary.txt
curl -sS -L -o mmah_graphics.txt https://raw.githubusercontent.com/skishore/makemeahanzi/master/graphics.txt
curl -sS -L -o cmn_sentences.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/cmn/cmn_sentences.tsv.bz2
curl -sS -L -o cmn-eng_links.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/cmn/cmn-eng_links.tsv.bz2
curl -sS -L -o eng_sentences.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/eng/eng_sentences.tsv.bz2
ls -la "$RAW"

# ---- German pack (data/raw/de) ----------------------------------------------
#   AI-assisted CEFR vocabulary (MIT), noun genders from WiktionaryDE (CC BY-SA 4.0),
#   Tatoeba German sentences and German-English links (CC BY 2.0 FR).
#   Build with: python3 -m venv .venv && .venv/bin/pip install wordfreq &&
#               .venv/bin/python scripts/build_content_de.py
mkdir -p "$RAW/de"
cd "$RAW/de"
for L in A1 A2 B1 B2 C1 C2; do
  curl -sSL -o "German_$L.csv" "https://raw.githubusercontent.com/AMevans12/Anki-Flash-Cards-Deutsch-ZhongWen/main/german/csv/German_$L.csv"
done
curl -sSL -o amevans_LICENSE.txt https://raw.githubusercontent.com/AMevans12/Anki-Flash-Cards-Deutsch-ZhongWen/main/LICENSE
curl -sSL -o german_nouns.csv https://raw.githubusercontent.com/gambolputty/german-nouns/main/german_nouns/nouns.csv
curl -sSL -o german_nouns_LICENSE.txt https://raw.githubusercontent.com/gambolputty/german-nouns/main/LICENSE
curl -sSL -o deu_sentences.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/deu/deu_sentences.tsv.bz2
curl -sSL -o deu-eng_links.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/deu/deu-eng_links.tsv.bz2
ls -la "$RAW/de"

# English speaking practice: CMU Pronouncing Dictionary (IPA and stress)
mkdir -p data/raw/en
[ -f data/raw/en/cmudict.dict ] || curl -sL -o data/raw/en/cmudict.dict https://raw.githubusercontent.com/cmusphinx/cmudict/master/cmudict.dict
[ -f data/raw/en/cmudict-LICENSE ] || curl -sL -o data/raw/en/cmudict-LICENSE https://raw.githubusercontent.com/cmusphinx/cmudict/master/LICENSE

# ---- Korean pack (data/raw/ko) ------------------------------------------------
#   Korean Basic Dictionary bulk JSON (National Institute of Korean Language, CC BY-SA)
#   and Tatoeba Korean sentences with English links (CC BY 2.0 FR).
#   Build with: .venv/bin/pip install wordfreq mecab-python3 mecab-ko-dic &&
#               .venv/bin/python scripts/build_content_ko.py
mkdir -p data/raw/ko/krdict_dl
cd data/raw/ko
[ -f krdict_dl/krdict_json.zip ] || curl -sSL -A "Mozilla/5.0" -o krdict_dl/krdict_json.zip "https://krdict.korean.go.kr/dicBatchDownload?seq=220"
[ -d krdict_dl/extracted ] || unzip -q krdict_dl/krdict_json.zip -d krdict_dl/extracted
curl -sSL -o kor_sentences.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/kor/kor_sentences.tsv.bz2
curl -sSL -o kor-eng_links.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/kor/kor-eng_links.tsv.bz2
cd ../../..

# ---- French pack (data/raw/fr) ------------------------------------------------
#   Lexique 3.83 (CC BY-SA 4.0: frequencies and every inflected form), English Wiktionary's
#   French entries as data (kaikki.org, CC BY-SA 4.0: meanings, gender, plurals; ~590 MB) and
#   Tatoeba French sentences with English links (CC BY 2.0 FR).
#   FLELex (the CEFR-graded French list) is CC BY-NC-SA and must not be used in this app.
#   Build with: .venv/bin/python scripts/build_content_fr.py   (see docs/french.md)
mkdir -p "$RAW/fr"
cd "$RAW/fr"
[ -f Lexique383.zip ] || curl -sSL -o Lexique383.zip http://www.lexique.org/databases/Lexique383/Lexique383.zip
[ -d lexique ] || unzip -q Lexique383.zip -d lexique
[ -f kaikki-French.jsonl ] || curl -sSL -o kaikki-French.jsonl https://kaikki.org/dictionary/French/kaikki.org-dictionary-French.jsonl
curl -sSL -o fra_sentences.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/fra/fra_sentences.tsv.bz2
curl -sSL -o fra-eng_links.tsv.bz2 https://downloads.tatoeba.org/exports/per_language/fra/fra-eng_links.tsv.bz2
ls -la "$RAW/fr"

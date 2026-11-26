# French pack (fr) — CEFR A1–C2

Added 2026-11-24/26 on branch `feature/french`; ships in 1.3.0 (build 4), see `revision-4.md`.

## What it is
Same line as German and Korean: six levels (A1–C2), units of four vocabulary lessons + a grammar lesson + a checkpoint, spaced repetition, speaking, typing, word-order and sentence exercises.

| Level | Name | Words | Where they come from |
|---|---|---|---|
| a1 | First steps | 600 | authored core (190: greetings, pronouns, numbers, calendar, colours, reflexive verbs) + topic list + most frequent |
| a2 | Everyday life | 700 | authored core (83) + topic list + frequency |
| b1 | On your own | 900 | frequency |
| b2 | Fluent talk | 1,200 | frequency |
| c1 | Skilled use | 1,500 | frequency |
| c2 | Mastery | 1,200 | frequency (the rarer remainder) |

6,100 words, 60 grammar points (12/12/12/10/14, ids `f1-01` … `f6-06`), example sentences from Tatoeba and from the authored core list.

## Research: which sources, and which not
| Source | Licence | Used? | Why |
|---|---|---|---|
| **Lexique 3.83** (New, Pallier, Brysbaert, Ferrand) | CC BY-SA 4.0 | **yes** | Frequencies per lemma from film subtitles and books, and *every inflected form* of every lemma. The forms table is what links a sentence token (`mangeons`) to its word (`manger`) without hand-written conjugation tables. |
| **English Wiktionary's French entries** (kaikki.org / wiktextract) | CC BY-SA 4.0 (+GFDL) | **yes** | English meanings, noun gender, irregular plurals, feminine forms, verb auxiliary and a reflexive infinitive. 590 MB JSONL, parsed once and cached (`data/raw/fr/wikt_cache.json`). Lexique's own gender column is often blank, so Wiktionary decides gender. |
| **Tatoeba** French–English | CC BY 2.0 FR | **yes** | ~371,000 French sentences with an English translation. |
| **FLELex** (UCLouvain, CEFR-graded French lexicon, A1–C2) | **CC BY-NC-SA 4.0** | **no** | The only open-looking CEFR-graded French list, but non-commercial; Lingo15 shows ads. Not downloaded into the build. |
| UniversalCEFR readme_fr (sentence level) | CC BY-SA-NC 4.0 | no | Non-commercial too. |
| wordfreq (`fr`) | Apache 2.0 / CC BY-SA | not needed | Lexique's lemma frequencies sum over all forms, which suits lemma ranking better. |

Consequence: **no open French source carries CEFR tags**, so levels come from usage. The per-lemma score is `0.5·log10(films) + 0.5·log10(books)` (film subtitles are spoken French, books are written); dark vocabulary (death, war, weapons) is pushed back by 1.2 points so it falls in later levels. The quota per level (600/700/900/1200/1500/1200) is filled from the top after the authored core and the topic list `must.txt`. This is not an official CEFR list; the level names say "CEFR" as the German pack does, and the descriptions are general.

## Build
```
scripts/fetch_sources.sh                         # French block: Lexique, Wiktionary (590 MB), Tatoeba -> data/raw/fr (gitignored)
.venv/bin/pip install wordfreq                   # only imported by the German script; French needs just the standard library
.venv/bin/python scripts/build_content_fr.py     # -> assets/content/fr/
```
Deterministic. Inputs under `content_src/fr/`:
- `core.txt`, `must.txt` — authored words (core has its own example sentence; must takes meaning, gender and examples from the data).
- `meanings.txt`, `drop.txt`, `notes.txt`, `gender.txt`, `bad_sentences.txt`, `good_sentences.txt` — outputs of the review pass (below), committed so the build is reproducible without the reviewers.
- `grammar_a1.py … grammar_c.py` (+ `grammar_lib.py`), `pack.json`.

## Design decisions
- **Nouns are shown with the indefinite article** (`un chat`, `une maison`, `un homme`), not le/la: elision (`l'homme`) hides gender and the indefinite pair never elides. The article question offers `un`/`une`; colours are un = blue, une = red (settings explain it). Plural-only nouns show `les …` with no quiz (`les vacances`); nouns used for both genders show the bare word with a note (`un élève (m) · une élève (f)`).
- **Notes under words:** irregular plural (`Plural: les yeux`), feminine form (`Feminine: une étudiante`; for adjectives `Feminine: heureuse · Plural: beaux`), `Irregular verb`, `Auxiliary: être` for the movement verbs, and `Reflexive verb`. Verbs that Wiktionary lists only as pronominal are taught reflexive (`se souvenir`).
- **Typing** accepts a missing accent and then shows "Mind the accents" (`typingFold: accents`); an accent key row (é è ê à â ç î ï ô ù û œ) sits above the field. Letters ae/oe for œ are accepted.
- **Speech** is judged on normalised text (`TextTools`, locale `fr`): accents ignored, elisions split (`l'école` → `l`, `école`), digits spoken as words, wrong article (`une chat`) is "close", the definite article is tolerated.
- **Tiles** keep elisions in one tile (`j'aime`); the first tile's capital is lowered when it is a closed-class word (`J'aime` → `j'aime`, `L'Italie` stays except the first letter).
- **Sentences** use typographic spacing before `? ! : ;` (non-breaking space). Tatoeba names (Tom, Marie), capitalised words inside a sentence, digits, and violent/sexual/vulgar content are filtered; levels 1–4 also limit the rank of the other words in a sentence.
- **Pack fields** added for this (also set on German): `articles`, `specialKeys`, `typingFold`. See `docs/add-a-language.md`.

## Matching words to sentences
`analyse_sentence` reads every token through Lexique's forms table (splitting `l'homme`, `vas-tu`). A word is linked to a sentence only through a *strict* reading: the reading holds ≥ 60 % of the form's frequency, or the word is a noun right after a determiner, a verb right after a subject pronoun, or an adjective with ≥ 15 % (participles). This replaced a looser rule after reviewers found rare nouns linked to verb forms (`traites`, `enseigne`, `compter`, `montre`/`montrer`).

## Review pass (done 2026-11-24/26)
No French speaker has reviewed the pack; instead every word and every example sentence went through AI sub-agent review (Claude Sonnet), then a corrected rebuild:
1. **21 batches of 300 words** each checked for: wrong or clumsy English (3,265 words got new meanings, plus 21 hand fixes in `meanings_fix.txt`), unsuitable words (82 dropped: vulgar, slang, archaic, regional, participles, proper names), wrong gender (7), wrong notes (85) and bad example sentences (translation wrong, nonsense, not illustrating the word, crude).
2. Replacement sentences were reviewed again in rounds (the first rounds rejected ~30 % of the new candidates); **the build links examples only from sentences a reviewer passed** (`good_sentences.txt`, ~9,400; ~1,700 rejected in `bad_sentences.txt`) and the strict matcher. Rescue rounds found extra candidates for words that had none, and 19 sentences were authored by hand (`examples.txt`).
3. A level audit moved 492 rare or dark words to later levels (`later.txt`) and added topic words to A1/A2 (`must.txt`).
4. Grammar: five authoring agents wrote the 60 points; two more verified every sentence, option and answer and fixed 13 errors (for example, distractors that were also valid French).
`scripts/fr_apply_review.py` and `scripts/fr_apply_audit.py` turn reviewer JSON into the `content_src/fr` files. The reviewer batches themselves are not kept.

Final numbers: 6,100 words (5,772 with an example sentence, 291 without), 60 grammar points.

## Known limits / to review before release
- **A French speaker should review**, at least levels A1–B1 (about 2,200 words) and the A1–A2 grammar. The AI review improves the data but does not replace that.
- Meanings are one English gloss per word (up to 3 alternatives); polysemous words show the main meaning only.
- Some words have no example sentence (see the build log, `words without any example`); the app copes.
- Pronunciation: no IPA shown. French spelling is far from its sound, so the teacher voice and the Speak exercise matter more; an IPA line from Wiktionary (`sounds[].ipa`) is parsed into the cache and could be added as the word's `y` field with `hasRomanization: true`.
- The phone needs a French TTS voice (Google Text-to-Speech) and French speech recognition (needs the internet unless the offline pack is installed).
- Levels follow usage frequency, not an official word list; some everyday words (food, clothes) may sit later than in a course book, which is why `must.txt` pins about 320 topic words to A1/A2.
- Colour for gender: only two genders, so a word's colour is exactly masculine/feminine.

## Tests
`test/french_tools_test.dart` (speech matching, accents, elision, digits, tiles, accent folding in typing) and the French groups in `test/exercise_builder_test.dart` (pack shape, every lesson builds and stays under 15 minutes, un/une questions, 60 grammar points).

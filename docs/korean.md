# Korean pack (ko) — TOPIK 1–6, basic to skilled

Added 2026-10-28 on branch `feature/korean`; ships in the next release (1.2.0), after 1.1.0 clears Play review.

## What it is
Same line as Chinese and German: six levels, units of vocabulary lessons + a grammar lesson + a checkpoint, spaced repetition, speaking, typing, word-order and sentence exercises.

| Level | Name | Words | Source pool |
|---|---|---|---|
| t1 | TOPIK 1 · First steps | 650 | dictionary 초급 + authored core list (85 words, in teaching order) |
| t2 | TOPIK 2 · Everyday life | 900 | 초급 |
| t3 | TOPIK 3 · On your own | 1,200 | 중급 |
| t4 | TOPIK 4 · Fluent talk | 1,400 | 중급 |
| t5 | TOPIK 5 · Skilled use | 1,700 | 고급 |
| t6 | TOPIK 6 · Mastery | 1,700 | 고급 (rarer remainder) |

7,550 words, 60 grammar points (10 per level), ~7,100 example sentences; 322 words have none.

## Sources and licences (all text; credited in About)
- **Korean Basic Dictionary (한국어기초사전)**, National Institute of Korean Language, bulk JSON export from krdict.korean.go.kr (`dicBatchDownload?seq=220`). Provides headwords, the learner level (초급/중급/고급), part of speech, English equivalents, pronunciation respelling and Sino-Korean origin. **CC BY-SA** (stated on its Copyright Policy page; copy in `assets/licenses/ko-krdict-cc-by-sa.txt`). Share-alike applies to the pack's derived text: the pack data stays CC BY-SA and is attributed in About; app code is unaffected.
- **Tatoeba** Korean–English pairs (CC BY 2.0 FR), 2,300+ words get one.
- **Dictionary example sentences** (CC BY-SA) for the 4,850 words Tatoeba does not cover, with English translations written by AI sub-agents (`content_src/ko/dict_sentences_en.json`, 4,941 sentences; about 90 violent or sexual ones were left untranslated and are not used). Spot-checked, not reviewed by a Korean speaker.
- **wordfreq** with **mecab-ko-dic**: frequency ordering inside a level.
- Authored by HomiLabs: `content_src/ko/core.txt` (level-1 words first), `sentences.txt` (59 polite starter sentences), `grammar_*.py` (60 points), `dict_sentences_en.json` (English translations of dictionary example sentences, AI-assisted).

## Build
```
scripts/fetch_sources.sh                      # downloads the dictionary and Tatoeba into data/raw/ko (gitignored)
.venv/bin/pip install wordfreq mecab-python3 mecab-ko-dic
.venv/bin/python scripts/build_content_ko.py  # -> assets/content/ko/
```
Deterministic. `data/raw/ko/pending_translation.json` lists dictionary sentences that still need an English translation; put translations into `content_src/ko/dict_sentences_en.json` (Korean → English) and rebuild.

## How the language differs in the app
- **Romanization** (Revised Romanization) shown under words like pinyin; built from the dictionary's pronunciation respelling (`scripts/ko_romanize.py`) so sound changes show (감사합니다 → gamsahamnida). Sentences and grammar examples use the same rules; `lib/core/util/hangul.dart` does it in the app for tiles.
- **Speech** is judged by `KoreanTools` (`language_tools.dart`): compares jamo, so one wrong letter inside a syllable is "close"; verb stems accept conjugated forms (먹다 ← 먹어요).
- **Typing** replaces stroke writing: type the Hangul of the word you hear. Needs a Korean keyboard on the phone, so the view tells the learner and offers Skip.
- **No tones, no genders, no strokes.** `hasTones/hasGender/hasStrokeWriting` are false, `hasRomanization` and `typingPractice` true.
- Sino-Korean origin (Hanja) is stored as the word's alternate text and noted under the word.

## Known limits / to review
- Vocabulary, translations and grammar are machine-assisted; a Korean speaker should review before release (level 1–2 first). Meaning shown is the dictionary's first English equivalent; 7 homonym traps were filtered by rule (one-syllable words outside a short whitelist).
- Dictionary example sentences are in plain written style (-다), not polite -요; levels 1–2 prefer polite Tatoeba/authored sentences.
- The phone needs a Korean TTS voice (Google Text-to-Speech has one) and speech recognition for Korean; self-check fallback exists.
- Level difficulty follows the dictionary's three-way grading, not TOPIK's exact word lists.

## Matching words to sentences (fixed 2026-10-29)
A word is linked to a sentence only if a token in it is a real form of the word (`token_has` in `build_content_ko.py`). One-syllable verb stems are ambiguous (좋→조금, 크→카드, 입→이거), so they need a conjugated form plus a known ending; irregular stems that drop a final consonant (듣→들어, 덥→더워) count only before an ending syllable; 이다 matches only copula endings. `test/korean_flow_test.dart` guards the worst cases.

## Automated tests added
`test/korean_flow_test.dart`: word-order tiles rebuild every Korean sentence, one-syllable words are not linked to unrelated sentences, every sentence has a translation and romanization, ten full lessons (stars, words, time), typing Hangul (right, wrong, Skip, no German letter keys). Question builder test: no two options mean the same.

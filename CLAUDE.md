# Lingo15 — learn languages in 15 minutes a day

Flutter **Android** app (package `com.homilabs.lingo15`, never change after the first Play upload). Four languages are in the app: Chinese (HSK 1–6), German (CEFR A1–C2), Korean (TOPIK 1–6, version 1.2.0, see `docs/revision-3.md`) and French (CEFR A1–C2, branch `feature/french`, see `docs/french.md`); built to host more. Free, supported by AdMob ads. Working title: change `android:label`, `app_en.arb` (`appName`) and the icon script if renamed.

## Locations
- Root: `/mnt/storage/projects/Chinese`
- Local backup: `/mnt/storage/project_backups/Chinese_Backup/`
- GitHub: `AwaizFatima08/chinese` (public)
- Google Drive folder id: `1x041WOlOutqVFM0MU0uJXa1xGP-_5IRU` (rclone remote `gdrive`)
- Backup: `bash scripts/backup.sh` (tar + git push + Drive sync; commit first)

## Design rules (locked)
- **15 minutes a day, hard ceiling.** Lessons are 4–11 min, built from short steps; at 15 minutes of study today the lesson runner suggests stopping (`dailyCapSeconds` in `lesson_screen.dart`). Daily goal choices are 5/10/15 only.
- **Language packs.** Everything language-specific lives in `assets/content/<id>/` and the `LanguagePack` metadata (`pack.json`). App code never mentions Chinese except through the pack (TTS/STT locale, romanization label, tones, stroke writing). See `docs/add-a-language.md`.
- **Verbal teaching.** The teacher voice is the device TTS (`core/services/speaker.dart`); the learner's speech is checked with on-device recognition (`listener.dart`) and judged by sound (`PinyinLookup`), with a self-check fallback when recognition is unavailable.
- **Ads:** banner only on the four main tabs; interstitial only on the lesson-complete screen, never after the first lesson of the day, at most one per two lessons and 4 minutes apart (`InterstitialPolicy`, `AdGate`); rewarded ad only to repair a missed-day streak. Debug builds use Google's test ids; **release builds show no ads unless real ids are passed with `--dart-define`** (`docs/ads.md`).
- Strings are in `lib/l10n/app_en.arb`, generated from the table in `scripts/gen_arb.py`. Edit the table, run `python3 scripts/gen_arb.py && flutter gen-l10n`.

## Code map (`lib/`)
- `core/`: `providers.dart` (composition root), `services/` (speaker, listener, ad_service, system_settings), `theme/`, `util/pinyin.dart`, `widgets/`.
- `data/`: SQLite (`app_database.dart`, `ProgressRepository` interface with SQLite and in-memory versions), `srs.dart` (Leitner boxes), `settings.dart`.
- `languages/`: models, `LanguageContent` loader, `PinyinLookup` (segmenting, speech match).
- `features/`: `home` (Today + shell), `path`, `lesson` (exercise models, `ExerciseBuilder`, session notifier, views), `writing` (stroke board + matcher), `progress`, `words`, `settings`, `onboarding`, `about`, `ads`.

## German pack (added 2026-10-17)
- Pipeline: `scripts/build_content_de.py` (needs `wordfreq` in a venv: `python3 -m venv .venv && .venv/bin/pip install wordfreq`). Inputs from `scripts/fetch_sources.sh` into `data/raw/de/`: AI-assisted CEFR vocabulary (MIT), WiktionaryDE noun genders (CC BY-SA 4.0), Tatoeba. Authored: `content_src/de/core.txt` (function words and missing basics), `grammar_*.py` (60 points, helpers in `grammar_lib.py`), `pack.json`.
- Level policy: the AI CEFR tag picks the pool, wordfreq picks the most frequent words up to a quota (A1 600 … C1 1500; C2 is the rarer C1 remainder). Nouns carry the article in `text` (`der Hund`), plural in `note`.
- German-specific exercises: article choice (der/die/das), spelling by typing (accepts ae/oe/ue/ss), gender colours. Speech is judged on text by `TextTools` (`language_tools.dart`).
- The vocabulary and examples are AI-assisted: have a German speaker review before release. Known weak spots: C1/C2 tail words are rare, some Tatoeba matches are loose for irregular verbs.
- Gender rule: first-listed gender, example sentence, then `GENDER_OVERRIDE` in the script. Add to the override table when a common noun shows the wrong article.

## Account and cloud backup (added 2026-10-17, version 1.1.0)
Optional Google sign-in with a merge-based backup in Firestore, see `docs/firebase.md` and `docs/revision-2.md`. Code: `lib/data/backup.dart` (pure merge), `lib/core/services/{auth_service,cloud_store,firebase_setup}.dart`, `lib/features/account/`. Needs `android/app/google-services.json` (gitignored); without it Firebase init fails quietly and the account section is hidden. Public pages: tools.homilabs.org/lingo15/.

## Korean pack (merged into main for 1.2.0)
TOPIK 1–6, 7,550 words from the Korean Basic Dictionary (CC BY-SA, credited in About), 60 grammar points, Hangul typing, jamo-based speech judging (`KoreanTools`). Details and build steps: `docs/korean.md`; pipeline `scripts/build_content_ko.py` (needs the venv with wordfreq + mecab-ko-dic); English translations of dictionary sentences in `content_src/ko/dict_sentences_en.json`.

## French pack (branch feature/french, 2026-11-25)
CEFR A1–C2, 6,100 words, 60 grammar points. Sources: Lexique 3.83 (CC BY-SA, frequencies + all word forms), English Wiktionary via kaikki.org (CC BY-SA, meanings/gender/plurals), Tatoeba; FLELex is non-commercial and must not be used. Pipeline `scripts/build_content_fr.py` (needs `data/raw/fr`, 590 MB Wiktionary file, see `scripts/fetch_sources.sh`). Nouns show `un`/`une`; typing accepts missing accents; examples come only from sentences an AI reviewer passed (`content_src/fr/good_sentences.txt`). Details, review pass and limits: `docs/french.md`. A French speaker still has to review it before release.

## Speak English (shipped in 1.1.0)
Speak tab (`lib/features/speak/`, `docs/speak.md`): offline pronunciation, stress, vocabulary, sentence, twister, scripted role-play and accent/intonation practice (`prosody.dart` compares the learner's recording with the TTS model voice: pitch, rhythm, pace; `record` package for capture). Content authored in `content_src/speak/*.py` -> `python3 scripts/build_speak_content.py` -> `assets/speak/*.json` (IPA from CMUdict, credited in About). Progress is stored as language `en`. No live AI by decision; on-device LLM is a documented later experiment.

## Content pipeline
`scripts/fetch_sources.sh` → `data/raw/` (gitignored) → `python3 scripts/build_content.py` → `assets/content/zh/` (committed). Authored files: `content_src/zh/pack.json`, `content_src/zh/grammar.json`. Output is deterministic; lesson ids are stored in users' progress, so never reorder words by hand. Sources and licences: `assets/licenses/`, About screen.

## Commands
- Tests: `flutter test` (154, both languages, includes whole lessons played through the UI at 339 dp / 1.3× text) · Analyze: `flutter analyze`
- Debug build: `nice -n 10 flutter build apk --debug`
- Release: see `docs/release.md`
- Icons: `python3 tool/make_icons.py`

## Machine notes
- **One heavy job at a time: never Gradle and the emulator together** (Homi's rule). Check `ps` for a running emulator before building.
- Phones: Samsung A12 (`192.168.100.111`) and Galaxy Tab S9 FE (`192.168.100.114`, tablet check) over wireless adb; a third unrelated phone (CPH2743) may show in `adb devices` via mDNS: **always pass `-s <serial>`**. Use `~/Android/Sdk/platform-tools/adb` (the `/usr/bin/adb` is too old). Port changes whenever wireless debugging is toggled; see the memory note `a12-wireless-adb`. The A12 runs 1.3× font and zoomed display (≈339 dp wide): design for that.
- Don't call `ref.read` inside `dispose()`; keep services in fields assigned in `initState`.
- `git`: commit before experiments; a bad scripted replace once wiped a file.

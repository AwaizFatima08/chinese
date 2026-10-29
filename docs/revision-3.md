# Revision 3 (1.2.0, build 3): Korean — checklist before sending to Google Play

Prepared 2026-10-29. **Not uploaded.** Version 1.1.0 (build 2) is the live release.

## What is new
Korean (TOPIK 1–6, 7,550 words, 60 grammar points, Hangul typing, romanization, spoken practice), see `korean.md`. Also: question options never mean the same thing, Progress shows "Lessons done" for languages without handwriting, long romanization fits at large text.

## Before uploading (people, not code)
- [ ] Say a Korean word into a speaking step on a real phone (Google's Korean recogniser needs the internet on some phones).
- [ ] Type a Hangul word with a Korean keyboard in a typing step.
- [ ] Listen to the voice; read a TOPIK 1–2 lesson and a TOPIK 3 lesson.
- [ ] A Korean speaker skims the grammar notes (`content_src/ko/grammar_*.py`) and a sample of the translated sentences (`content_src/ko/dict_sentences_en.json`). If no reviewer: consider shipping with TOPIK 1–3 only (cut levels in `languages.json`/pack) or label the higher levels "beta".
- [ ] Optional: screenshots of Korean for the listing (`store/phone/`).

## Build (done 2026-10-29)
`scripts/build_release.sh` → `build/app/outputs/bundle/release/app-release.aab` (versionCode 3, real AdMob ids, upload-key signed). Test the release APK on a phone (do not tap the ads: they are real).

## Play Console changes (when uploading 1.2.0)
- **Release notes (en-US):** "New: Korean, from TOPIK 1 to TOPIK 6, with romanization, Hangul typing, grammar notes and spoken practice. Better question choices and a clearer progress screen."
- **Store listing** (Grow users > Store presence > Store listings > Default): short and full description in `play-listing.md` (Korean added). App name stays "Lingo15: Learn A Language".
- **Data safety / privacy policy:** no change. Korean uses the same microphone, text-to-speech and (optional) account features; nothing new is collected or shared.
- **Content rating / target audience / ads:** unchanged. Korean sentences were filtered for violent, sexual and romantic content.
- **Licences:** the Korean pack data is CC BY-SA (Korean Basic Dictionary) with Tatoeba (CC BY); credits are in About and `assets/licenses/ko-*.txt`.
- Staged roll-out is sensible for a big content release: 20% then 100%.

## Rollback
Each language keeps its own progress, so a Korean problem cannot hurt Chinese or German progress. The previous bundle 1.1.0 (2) stays available in Play Console > Latest releases.

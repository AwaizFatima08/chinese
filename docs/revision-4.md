# Revision 4 (1.3.0, build 4): French and a new look — checklist before sending to Google Play

Prepared 2026-11-26. **Uploaded and submitted for review by Homi on 2026-11-27** (listing text and release notes updated). If 1.2.0 (build 3, Korean) was never submitted, this bundle replaces it: it contains everything in 1.2.0.

## What is new
- **French** (CEFR A1–C2, 6,100 words, 60 grammar points, accent keys, speech and typing), see `french.md`.
- **New graphics** made with Z-Image-Turbo on homidev (register: `assets/ASSET-REGISTER.md`): launcher icon (white speech bubble with "15"; adaptive, round and themed/monochrome versions), welcome picture, one emblem per language, trophy on lesson-complete, sprout on the empty review card, new feature graphic. `tool/make_icons.py --from <cutout>` and `tool/make_store_graphic.py` rebuild them.

## Before uploading (people, not code)
- [ ] Phone check on a real device: a French lesson (voice, say a word, type `élève` with and without the accent), the new welcome screen, language list and trophy at 1.3× text.
- [ ] A French speaker skims A1–B1 words and the A1–A2 grammar (`content_src/fr/`). No reviewer: label the upper levels "beta" or ship A1–B1 first.
- [ ] Fresh phone screenshots including French (`store/phone/` is still the old German/Chinese set).
- [ ] Look at the launcher icon on the phone (round, square and themed icon settings).

## Build
`jobq run --name lingo15-aab -- bash scripts/build_release.sh` → `build/app/outputs/bundle/release/app-release.aab` (versionCode 4, real AdMob ids, upload-key signed). Then `./gradlew --stop` in `android/`. Test the release APK on a phone (do not tap the ads: they are real). Do not commit the AAB.

## Play Console changes (when uploading 1.3.0)
- **Release notes (en-US):** "New: French, from A1 to C2, with accent keys, spoken practice and grammar notes. A fresh look: new app icon and illustrations."
- **Store listing:** descriptions in `play-listing.md` (French added). Upload `store/play_icon_512.png` (icon), `store/feature_graphic.png` (feature graphic) and new phone screenshots.
- **Data safety / privacy / content rating / ads:** unchanged. French uses the same microphone, text-to-speech and optional account features. Sentences were filtered for violent, sexual and vulgar content.
- **Licences:** French data is CC BY-SA (Lexique 3.83, Wiktionary) with Tatoeba (CC BY); credits are in About and `assets/licenses/fr-*.txt`. The images are Apache-2.0 (Z-Image-Turbo) and MIT (BiRefNet), commercial use allowed, no attribution needed.
- Staged roll-out: 20 % then 100 %.

## Rollback
Each language keeps its own progress. The previous bundle stays available in Play Console > Latest releases.

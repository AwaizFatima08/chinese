# 1.3.1 (build 5): typing fixes — hotfix checklist

Prepared 2026-12-02 on branch `hotfix/1.3.1`, made from `main` (1.3.0+4). **Submitted for review on 2026-12-02** (production, full roll-out, all targeted countries, managed publishing off). 1.3.0 had already been published on 2026-11-27, so this is a normal update. Only fixes the Oppo phone check found in 1.3.0's code (`revision-5.md`); no new content.

## What is fixed
- **Typing field opened the wrong keyboard on ColorOS** (Oppo, Realme, OnePlus). The field went to Android as a password field, so the phone swapped in its English-only security keyboard: Korean learners could not type Hangul, and screenshots came out black. The field now opens the learner's own keyboard; autocorrect stays off.
- **French accent keys overflowed.** The 12 keys sat in one row and the last ones were cut off on a small phone; they now wrap onto two rows.
- **Check stayed disabled** when the answer was typed only with the accent keys.
- **One-word answer options** in the 2×2 grid could wrap and overflow at large text; they now shrink to fit.

Tests: `test/accent_keys_test.dart` (French and German keys at 339 dp and 1.3× text; not a password field). 174 tests pass, analyze clean.

## Build
`jobq run --name lingo15-v1.3.1-aab -- bash -c 'bash scripts/build_release.sh --obfuscate --split-debug-info=build/symbols && cd android && ./gradlew --stop'`
Output copied to `releases/v1.3.1-5/` (gitignored): `app-release.aab` and `symbols.zip`. Keep `symbols.zip`: it is the only way to read Dart crash traces from this obfuscated build.

## Play Console
- **Release notes (en-US):**
  "Typing practice fixes: your own keyboard now opens on Oppo, Realme and OnePlus phones, so you can type Korean. All French accent keys show on small screens, Check works when you type with the accent keys, and answer buttons fit at large text sizes."
- **Store listing, Data safety, content rating, ads:** unchanged.
- Roll-out: 100 % straight away (only 4 active installs, so staging adds nothing).

## After
- Done: `hotfix/1.3.1` merged into `main` and `main` into `feature/es-hu`; 1.4.0 is build **6**.

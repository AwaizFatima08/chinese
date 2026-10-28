# Korean on a real device: test plan (queued 2026-10-28)

Build: `nice -n 10 flutter build apk --debug` (done once at 12:45 on 2026-10-28 with the pack of that time; rebuild after pulling `feature/korean`). Devices: Galaxy Tab S9 FE (tablet) first, then the A12 (1.3× font, 339 dp). Oppo CPH2743 only if Homi connects it and says so; debug build only, uninstall afterwards.
Rules: `adb -s <serial>` always; one heavy job at a time; no emulator while Gradle runs; the S9 may be in use by another app's test: check `dumpsys window | grep mCurrentFocus` before touching it.

## Before the test
- [ ] Korean TTS voice present (Settings > General management > Text-to-speech > Google > Install voice data > Korean) and Korean speech recognition (Google app). Note which engine speaks Korean: `DeviceSpeaker` tries other engines when the default has none.
- [ ] A Korean keyboard installed (Gboard 한국어), for the typing steps.

## Checklist
1. Onboarding: Korean offered, level picker shows TOPIK 1–6, finish.
2. Today / Path: "TOPIK 1", 147 lessons in 28 units; the unit list scrolls smoothly; level switch to TOPIK 4 and back.
3. Lesson 1 (안녕하세요 …): Listen / Slow play in Korean; meaning, romanization, note, example with translation; recall questions; Speak steps (say 안녕하세요: judged "clear" with a real voice, "close" for a near miss); typing step with the Korean keyboard (accepts 안녕하세요, shows the hint and Skip); word-order sentence with Hangul tiles and romanization above tiles; checkpoint.
4. Grammar lesson (TOPIK 1 unit 1: 이에요/예요, 은/는): explanation readable at 1.3× text; quiz options not clipped.
5. Words tab: search in Hangul, romanization and English; detail sheet shows Sino-Korean origin (Hanja) where present.
6. Review (spaced repetition): learn a lesson, return next day (or advance the clock) and check the warm-up review.
7. Settings: romanization toggle labelled "Romanization", no tone colours or gender colours shown.
8. About: Korean credits (Korean Basic Dictionary CC BY-SA, Tatoeba, wordfreq) and the licence dialog opens `ko-krdict-cc-by-sa.txt`.
9. Time: a TOPIK 5 lesson must stay under 15 minutes of steps; no overflow at 339 dp / 1.3×.
10. Switch Korean → Chinese → German → Korean: progress of each language kept, Speak tab unaffected.

## Record
Result per item, any wrong meaning or sentence (word, lesson id), and device/engine used, in `docs/korean.md` under "Device test results".

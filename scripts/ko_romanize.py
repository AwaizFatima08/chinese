"""Revised Romanization of Korean (국어의 로마자 표기법) for Hangul strings.

Give it the dictionary's pronunciation respelling (sound changes already applied,
e.g. 첫날 → 천날) for the best result; plain spelling also works, with the basic
rules only (final consonants, resyllabification before a vowel, ㄹㄹ → ll)."""
import re

INITIALS = ["g", "kk", "n", "d", "tt", "r", "m", "b", "pp", "s", "ss", "", "j", "jj", "ch", "k", "t", "p", "h"]
MEDIALS = ["a", "ae", "ya", "yae", "eo", "e", "yeo", "ye", "o", "wa", "wae", "oe", "yo", "u", "wo", "we", "wi", "yu", "eu", "ui", "i"]
# Final jamo as pronounced at the end of a syllable (28 slots).
FINALS = ["", "k", "k", "k", "n", "n", "n", "t", "l", "k", "m", "l", "l", "l", "p", "l", "m", "p", "p", "t", "t", "ng", "t", "t", "k", "t", "p", "t"]
# The same final when the next syllable starts with a vowel (ㅇ): it moves over.
FINAL_AS_INITIAL = ["", "g", "kk", "ks", "n", "nj", "nh", "d", "r", "lg", "lm", "lb", "ls", "lt", "lp", "lh", "m", "b", "bs", "s", "ss", "ng", "j", "ch", "k", "t", "p", "h"]


def decompose(ch: str):
    code = ord(ch) - 0xAC00
    if code < 0 or code > 11171:
        return None
    return code // 588, (code % 588) // 28, code % 28


TENSE_TO_PLAIN = {1: 0, 4: 3, 8: 7, 10: 9, 13: 12}  # ㄲ→ㄱ ㄸ→ㄷ ㅃ→ㅂ ㅆ→ㅅ ㅉ→ㅈ


NASAL_OF = {1: 21, 2: 21, 3: 21, 24: 21, 9: 21,  # ㄱ-type finals → ㅇ
            7: 4, 19: 4, 20: 4, 22: 4, 23: 4, 25: 4, 27: 4,  # ㄷ-type finals → ㄴ
            17: 16, 26: 16, 18: 16}  # ㅂ-type finals → ㅁ
ASPIRATE = {0: 15, 3: 16, 7: 17, 12: 14}  # initial ㄱ ㄷ ㅂ ㅈ → ㅋ ㅌ ㅍ ㅊ
FINAL_ASPIRATE = {1: 15, 7: 16, 17: 17, 22: 14}  # final ㄱ ㄷ ㅂ ㅈ + initial ㅎ → initial ㅋ ㅌ ㅍ ㅊ


def _assimilate(chars: list[str]) -> list[str]:
    """Standard sound changes Revised Romanization reflects: nasalisation
    (합니다 → 함니다), liquidisation (신라 → 실라), ㄹ → ㄴ after ㅁ/ㅇ, ㅎ with
    plain stops → aspirates, silent ㅎ before a vowel."""
    out = list(chars)
    for i in range(len(out) - 1):
        a, b = decompose(out[i]), decompose(out[i + 1])
        if not a or not b:
            continue
        ai, am, af = a
        bi, bm, bf = b
        if af and bi in (2, 6) and af in NASAL_OF:  # before ㄴ/ㅁ
            af = NASAL_OF[af]
        elif af and bi == 5:  # before ㄹ
            if af == 8:
                pass  # ㄹㄹ handled as ll
            elif af == 4:  # ㄴ + ㄹ → ㄹㄹ
                af = 8
            elif af in (16, 21):  # ㅁ/ㅇ + ㄹ → ㄴ
                bi = 2
            elif af in NASAL_OF:  # 독립 → 동닙
                af = NASAL_OF[af]
                bi = 2
        elif af == 27:  # final ㅎ
            if bi == 11:
                af = 0  # 좋아 → 조아
            elif bi in ASPIRATE:
                bi = ASPIRATE[bi]
                af = 0
        elif bi == 18 and af in FINAL_ASPIRATE:  # ㅎ initial after a plain stop
            bi = FINAL_ASPIRATE[af]
            af = 0
        elif af == 8 and bi == 2:  # ㄹ + ㄴ → ㄹㄹ (설날 → 설랄)
            bi = 5
        elif bi == 11 and bm == 20 and af in (7, 25):  # palatalisation: 같이 → 가치, 굳이 → 구지
            bi = 14 if af == 25 else 12
            af = 0
        out[i] = chr(0xAC00 + ai * 588 + am * 28 + af)
        out[i + 1] = chr(0xAC00 + bi * 588 + bm * 28 + bf)
    return out


def romanize(text: str, spelling: str | None = None) -> str:
    """[text] is the pronunciation respelling (or the spelling itself). Revised
    Romanization keeps assimilations but not tensification, so when [spelling]
    is given and a syllable's initial was tensed by pronunciation only, the
    plain initial of the spelling is used (체육관 [체육꽌] → cheyukgwan)."""
    out = []
    chars = list(text)
    spell = list(spelling) if spelling and len(spelling) == len(chars) else None
    chars = _assimilate(chars)
    for i, ch in enumerate(chars):
        d = decompose(ch)
        if d is None:
            if re.match(r"[\s\-·]", ch):
                out.append(" " if ch.isspace() else "-")
            elif ch in "ː" or ch in "'":
                continue
            else:
                out.append(ch)
            continue
        ini, med, fin = d
        nxt = decompose(chars[i + 1]) if i + 1 < len(chars) else None
        if spell is not None and ini in TENSE_TO_PLAIN:
            sd = decompose(spell[i])
            if sd and sd[0] == TENSE_TO_PLAIN[ini]:
                ini = sd[0]
        initial = INITIALS[ini]
        prev = decompose(chars[i - 1]) if i > 0 else None
        if ini == 5 and prev and prev[2] == 8:  # ㄹ after a final ㄹ: ll
            initial = "l"
        out.append(initial + MEDIALS[med])
        if fin:
            if nxt and nxt[0] == 11:  # next syllable starts with a vowel
                out.append(FINAL_AS_INITIAL[fin])
            else:
                out.append(FINALS[fin])
    return "".join(out)


if __name__ == "__main__":
    import sys
    for w in sys.argv[1:] or ["한국어", "천날", "음악", "달라", "밥이", "안녕하세요"]:
        print(w, romanize(w))
    print("체육관", romanize("체육꽌", "체육관"), "학교", romanize("학꾜", "학교"))
    for w in ["감사합니다", "신라", "독립", "좋아요", "입학", "설날", "축하", "같이", "국민", "밥물"]:
        print(w, romanize(w))

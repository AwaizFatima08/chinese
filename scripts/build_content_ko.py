#!/usr/bin/env python3
"""build_content_ko.py — builds the Korean (ko) content pack for Lingo15.

Inputs (data/raw/ko, see scripts/fetch_sources.sh):
  krdict_dl/extracted/*.json   Korean Basic Dictionary bulk export (NIKL, CC BY-SA):
                               headwords, learner level (초급/중급/고급), part of speech,
                               English equivalents and definitions, pronunciation, Sino-Korean origin
  kor_sentences / kor-eng_links / ../eng_sentences   Tatoeba (CC BY 2.0 FR)
Authored: content_src/ko/core.txt (level-1 words first), sentences.txt (polite starter
sentences), grammar_*.py, pack.json.

Output: assets/content/ko/ (pack, vocab, sentences, grammar, levels/*.json).

Level policy (six levels named after TOPIK 1-6): the dictionary's learner level picks
the pool (초급 → 1-2, 중급 → 3-4, 고급 → 5-6); within a pool the most frequent words
(wordfreq with mecab-ko-dic) come first, up to a per-level quota; a level that runs
short is topped up from the next pool. Deterministic: same inputs, same output
(lesson ids are stored in users' progress).

Needs: .venv with wordfreq, mecab-python3, mecab-ko-dic.
"""
from __future__ import annotations

import bz2
import glob
import json
import math
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import packlib  # noqa: E402
from packlib import log  # noqa: E402
from ko_romanize import romanize, decompose  # noqa: E402

try:
    from wordfreq import zipf_frequency
except ImportError:  # pragma: no cover
    sys.exit("pip install wordfreq mecab-python3 mecab-ko-dic (use the venv)")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw", "ko")
SRC = os.path.join(ROOT, "content_src", "ko")
OUT = os.path.join(ROOT, "assets", "content", "ko")

LEVELS = ["t1", "t2", "t3", "t4", "t5", "t6"]
QUOTA = {1: 650, 2: 900, 3: 1200, 4: 1400, 5: 1700, 6: 1700}
WORDS_PER_LESSON = {1: 6, 2: 7, 3: 8, 4: 8, 5: 9, 6: 9}
VOCAB_MINUTES = {1: 10, 2: 10, 3: 10, 4: 11, 5: 11, 6: 11}
LEVEL_META = {
    1: ("TOPIK 1", "First steps", "Greetings, numbers, family, food and everyday basics in polite Korean."),
    2: ("TOPIK 2", "Everyday life", "Shopping, travel, work and simple conversation."),
    3: ("TOPIK 3", "On your own", "Cope with most daily and social situations."),
    4: ("TOPIK 4", "Fluent talk", "Discuss news, work and opinions with detail."),
    5: ("TOPIK 5", "Skilled use", "Formal, abstract and professional Korean."),
    6: ("TOPIK 6", "Mastery", "Rarer and specialised words for near-native command."),
}
DICT_LEVEL = {"초급": 1, "중급": 2, "고급": 3}
POOL_OF_LEVEL = {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3}
POS = {"명사": "noun", "동사": "verb", "형용사": "adjective", "부사": "adverb", "관형사": "determiner",
       "대명사": "pronoun", "수사": "number", "감탄사": "interjection", "조사": "particle"}
POS_RANK = {"noun": 0, "verb": 1, "adjective": 2, "adverb": 3, "pronoun": 4, "number": 5,
            "determiner": 6, "interjection": 7, "particle": 8}
HANGUL = re.compile(r"^[가-힣]+$")
CJK = re.compile(r"[一-鿿]")
# Crude or sensitive words: never taught, and sentences containing them are skipped.
KO_BLOCK = re.compile(r"(키스|입맞춤|섹시|야한|씨발|시발|씹|좆|개새끼|병신|섹스|성교|자살|강간|성폭행|살인|마약|창녀|매춘|포르노|음란|테러|학살|고문)")
EN_BLOCK = re.compile(r"\b(vulgar|offensive|slur|derogatory|obscene|sexual|prostitut|rape|porn|erotic|genital|penis|vagina)\b", re.I)
PARTICLES = ["은", "는", "이", "가", "을", "를", "에", "의", "도", "와", "과", "로", "으로", "에서", "에게", "한테",
             "부터", "까지", "만", "이나", "나", "처럼", "보다", "하고", "밖에", "마다", "께", "께서", "이랑", "랑",
             "이에요", "예요", "입니다", "이야", "야", "요"]
NAMES = re.compile(r"(톰|메리|메어리|마이크|존|사미|무이리엘|레일라)")


# ------------------------------------------------------------------ helpers
def feats(o) -> dict:
    f = o.get("feat", [])
    if isinstance(f, dict):
        f = [f]
    return {x.get("att"): x.get("val", "") for x in f}


def aslist(x):
    return x if isinstance(x, list) else ([] if x is None else [x])


def zipf(word: str, pos: str) -> float:
    z = zipf_frequency(word, "ko")
    if pos in ("verb", "adjective") and word.endswith("다") and len(word) > 2:
        z = max(z, zipf_frequency(word[:-1], "ko"))
    return z or 1.0


LEMMA_COUNTS = os.path.join(RAW, "lemma_counts.json")


def lemma_counts(rows: list[dict]) -> dict[str, int]:
    """How often each word is used, counted by the MeCab Korean tagger over the dictionary's example
    sentences and Tatoeba (~150k sentences). Keys are "form|N/V/A/M" (noun, verb stem, adjective stem,
    adverb) and "form|XV" (a noun followed by the verb-maker 하/되). Cached in data/raw/ko."""
    if os.path.exists(LEMMA_COUNTS):
        with open(LEMMA_COUNTS, encoding="utf-8") as f:
            return json.load(f)
    import MeCab
    import mecab_ko_dic
    tagger = MeCab.Tagger(getattr(mecab_ko_dic, "MECAB_ARGS", ""))
    sentences = [ex for r in rows for ex in r["dict_examples"]]
    with bz2.open(os.path.join(RAW, "kor_sentences.tsv.bz2"), "rt", encoding="utf-8") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 3:
                sentences.append(parts[2])
    cnt: dict[str, int] = defaultdict(int)
    for sentence in sentences:
        node = tagger.parseToNode(sentence)
        prev = None
        while node:
            tag = node.feature.split(",")[0]
            surf = node.surface
            if surf:
                if tag == "NNG":  # common nouns only: names (지수) are not vocabulary
                    cnt[f"{surf}|N"] += 1
                elif tag == "VV":
                    cnt[f"{surf}|V"] += 1
                elif tag == "VA":
                    cnt[f"{surf}|A"] += 1
                elif tag == "MAG":
                    cnt[f"{surf}|M"] += 1
                elif tag.startswith("XSV") and prev:
                    cnt[f"{prev}|XV"] += 1
                prev = surf if tag == "NNG" else (prev if tag.startswith("XSV") else None)
            node = node.next
    with open(LEMMA_COUNTS, "w", encoding="utf-8") as f:
        json.dump(cnt, f, ensure_ascii=False)
    log(f"lemma counts: {len(cnt)} forms from {len(sentences)} sentences")
    return cnt


def usage(r: dict, counts: dict[str, int]) -> int:
    """Corpus count of a headword's own use (not the use of a look-alike string)."""
    lem, pos = r["lemma"], r["pos"]
    g = counts.get
    if pos == "noun":
        return g(f"{lem}|N", 0)
    if pos in ("verb", "adjective"):
        if lem.endswith(("하다", "되다")) and len(lem) > 2:
            base = lem[:-2]
            n = g(f"{base}|XV", 0)
            return n // 2 if lem.endswith("되다") else n  # passives are less useful than the active verb
        return g(f"{lem[:-1]}|{'V' if pos == 'verb' else 'A'}", 0)
    if pos == "adverb":
        return g(f"{lem}|M", 0)
    return 0


def split_meanings(text: str) -> list[str]:
    out = []
    for m in re.split(r"\s*[;,]\s*", text.strip()):
        m = m.strip()
        if m and m not in out:
            out.append(m)
    return out[:4]


def syl(ini: int, med: int, fin: int) -> str:
    return chr(0xAC00 + ini * 588 + med * 28 + fin)


def stems(lemma: str, pos: str, weak: bool = False) -> list[str]:
    """Prefixes a sentence token may start with when it contains [lemma]."""
    if pos not in ("verb", "adjective") or not lemma.endswith("다") or len(lemma) < 2:
        return [lemma]
    stem = lemma[:-1]
    out = [stem]
    weak_out: list[str] = []
    if stem.endswith("하"):
        out += [stem[:-1] + "해", stem[:-1] + "했", stem[:-1] + "합"]
    last = decompose(stem[-1])
    if last:
        ini, med, fin = last
        base = stem[:-1]
        if fin == 0:
            # 가다 → 가요/갔다, 오다 → 와요, 쓰다 → 써요, 주다 → 줘요, 되다 → 돼요, 하다 handled above
            out.append(base + syl(ini, med, 20))  # +ㅆ past
            contracted = []
            if med == 18:  # ㅡ drop: 쓰 → 써/썼, 크 → 커
                contracted += [syl(ini, 4, 0), syl(ini, 0, 0)]
            if med == 8:  # 오 → 와
                contracted.append(syl(ini, 9, 0))
            if med == 13:  # 우 → 워
                contracted.append(syl(ini, 14, 0))
            if med == 20 and ini != 11:  # 이 → 여 (기다리다 → 기다려)
                contracted.append(syl(ini, 6, 0))
            if med == 11:  # 되 → 돼
                contracted.append(syl(ini, 10, 0))
            for c in contracted:  # 봐, 와, 써, 줘, 돼 and their past forms 봤, 왔, 썼, 줬, 됐
                out += [base + c, base + chr(ord(c) + 20)]
        else:
            # Irregular verbs drop or change their final consonant before a vowel ending
            # (덥→더워, 듣→들어, 짓→지어, 그렇→그래). These forms are ambiguous (입→이), so they are
            # "weak": only counted when a vowel-initial syllable follows.
            if fin == 17:
                weak_out.append(base + syl(ini, med, 0))
            if fin == 7:
                weak_out.append(base + syl(ini, med, 8))
            if fin == 19:
                weak_out.append(base + syl(ini, med, 0))
            if fin == 27:
                weak_out.append(base + syl(ini, med, 0))
            if fin == 8 and len(stem) >= 2 and stem[-1] == "르":  # 모르다 → 몰라
                pass
        if len(stem) >= 2 and stem.endswith("르"):  # 르 irregular: 모르 → 몰라/몰ㄹ
            prev = decompose(stem[-2])
            if prev:
                out.append(stem[:-2] + syl(prev[0], prev[1], 8))
    return weak_out if weak else out


# Endings that may follow a conjugated one-syllable verb stem inside one token.
ENDINGS = {"", "요", "다", "는", "은", "을", "고", "지", "서", "면", "도", "야", "죠", "네", "니", "나", "까",
           "자", "세요", "어요", "아요", "습니다", "니다", "ㅂ니다", "으니", "으면", "으며", "어서", "아서", "지만",
           "는데", "은데", "게", "기", "고요", "지요", "어", "아", "으세요", "으셨", "셨", "시", "으시", "려고",
           "려면", "러", "라고", "냐고", "다고", "자고", "습니까", "니까", "ㄴ데", "던", "을까", "을까요", "까요",
           "었어요", "았어요", "었다", "았다", "었고", "았고", "었는데", "았는데", "었습니다", "았습니다", "었으면",
           "었던", "았던", "었어", "았어", "었지만", "았지만", "으니까", "으러", "으려고", "으면서", "면서", "어도",
           "아도", "어야", "아야", "어요?", "아요?", "어?", "아?", "어라", "아라", "을", "ㄹ"}
ENDING_SYLLABLES = set("아어워와우운울으은을애에여웠았었오")
COPULA = ("이에요", "예요", "입니다", "입니까", "이다", "이었", "였", "이야", "이라", "인데", "이고", "이며", "이죠", "이니")


def token_has(token: str, lemma: str, pos: str) -> bool:
    if lemma == "이다":
        return token.endswith(COPULA)
    if pos in ("verb", "adjective"):
        forms = [f for f in stems(lemma, pos) if f]
        weak = [f for f in stems(lemma, pos, weak=True) if f]
        for f in weak:  # irregular stem + a vowel-initial ending syllable (듣 → 들어, 덥 → 더워)
            if token.startswith(f) and len(token) > len(f):
                if token[len(f)] in ENDING_SYLLABLES:
                    return True
        if len(lemma) > 2:  # two-syllable stems or longer: a shared prefix is distinctive enough
            return any(token.startswith(f) for f in forms)
        # One-syllable stems collide with many words (좋→조금, 크→카드, 입→이거), so the
        # token must be a conjugated form followed only by a normal ending.
        for f in forms:
            if token.startswith(f) and token[len(f):] in ENDINGS:
                return True
            # syllable-final consonants merge with the ending: 갑니다 (가+ㅂ니다), 간/갈 (가+ㄴ/ㄹ)
            d = decompose(f[-1]) if f else None
            if d and d[2] == 0 and token.startswith(f[:-1]):
                for fin, rest in ((17, "니다"), (4, ""), (8, ""), (4, "데"), (17, "니까")):
                    merged = f[:-1] + syl(d[0], d[1], fin)
                    if token == merged + rest or token.startswith(merged) and token[len(merged):] in ENDINGS:
                        return True
        return False
    if token == lemma:
        return True
    if pos in ("interjection", "adverb", "determiner", "particle"):
        return False  # these never take particles (네 "yes" is not the 네가 of "you")
    if not token.startswith(lemma):
        return False
    rest = token[len(lemma):]
    if len(lemma) >= 2:
        return True
    return rest in PARTICLES  # one-syllable nouns need a particle, not another word


EDGE = re.compile(r"^[\s\"'“”‘’()\[\]{}.,;:!?…~\-]+|[\s\"'“”‘’()\[\]{}.,;:!?…~\-]+$")


def tokens(text: str) -> list[str]:
    out = []
    for raw in text.split():
        t = EDGE.sub("", raw)
        if t:
            out.append(t)
    return out


DICT_SENTENCE_MAX = {1: 7, 2: 9, 3: 11, 4: 13, 5: 15, 6: 17}
TRANSLATIONS = os.path.join(SRC, "dict_sentences_en.json")
PENDING = os.path.join(RAW, "pending_translation.json")


def load_translations() -> dict[str, str]:
    """Korean dictionary example → English, written by hand/AI-assisted and reviewed."""
    if not os.path.exists(TRANSLATIONS):
        return {}
    with open(TRANSLATIONS, encoding="utf-8") as f:
        return json.load(f)


def dict_candidates(w: dict, extra: int = 0) -> list[str]:
    """Dictionary example sentences for [w] that suit its level, shortest first. [extra] widens the
    length limit for basic words whose dictionary examples are all long (동생, 몸, 마을)."""
    out = []
    for ex in w["_dict_examples"]:
        toks = tokens(ex)
        if not (3 <= len(toks) <= DICT_SENTENCE_MAX[w["lvl"]] + extra) or len(ex) > 70 + 6 * extra:
            continue
        if re.search(r"[A-Za-z0-9]", ex) or KO_BLOCK.search(ex) or NAMES.search(ex):
            continue
        if not any(token_has(t, w["l"], w["pos"][0]) for t in toks):
            continue
        out.append(ex)
    return sorted(set(out), key=lambda e: (len(e), e))


# ------------------------------------------------------------------- loading
def load_dictionary() -> list[dict]:
    """One row per teachable headword: the lowest-level, first-listed sense."""
    rows: dict[str, dict] = {}
    for path in sorted(glob.glob(os.path.join(RAW, "krdict_dl", "extracted", "*.json"))):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for e in data["LexicalResource"]["Lexicon"]["LexicalEntry"]:
            fe = feats(e)
            if fe.get("lexicalUnit") != "단어":
                continue
            lvl = DICT_LEVEL.get(fe.get("vocabularyLevel", ""))
            pos = POS.get(fe.get("partOfSpeech", ""))
            if not lvl or not pos:
                continue
            lem = e.get("Lemma")
            lem = lem[0] if isinstance(lem, list) else lem
            lemma = feats(lem).get("writtenForm", "")
            if not HANGUL.match(lemma) or KO_BLOCK.search(lemma):
                continue
            senses = aslist(e.get("Sense"))
            if not senses:
                continue
            s0 = senses[0]
            en = [feats(q) for q in aslist(s0.get("Equivalent")) if feats(q).get("language") == "영어"]
            if not en or not en[0].get("lemma", "").strip() or en[0]["lemma"].lstrip().startswith("("):
                continue  # no usable English equivalent for the first sense
            if EN_BLOCK.search(en[0].get("lemma", "") + " " + en[0].get("definition", "")):
                continue
            prons = [feats(w).get("pronunciation", "") for w in aslist(e.get("WordForm"))
                     if feats(w).get("type") == "발음"]
            pron = (prons[0].split("/")[0].strip() if prons and prons[0] else "") or lemma
            pron = re.sub(r"[^가-힣]", "", pron) or lemma
            origin = fe.get("origin", "").strip()
            examples = [feats(x) for s in senses for x in aslist(s.get("SenseExample"))]
            row = {
                "lemma": lemma, "pos": pos, "lvl": lvl, "m": split_meanings(en[0]["lemma"]),
                "definition": en[0].get("definition", "").strip(),
                "pron": pron, "origin": origin if CJK.search(origin) else "",
                "homonym": int(fe.get("homonym_number") or 0),
                "dict_examples": [x.get("example", "").strip() for x in examples if x.get("type") == "문장"],
            }
            # Among homonyms of the same level, the one with the most example
            # sentences is the everyday one (수 "Wednesday" loses to 수 "number").
            row["_rank"] = (row["lvl"], -len(row["dict_examples"]), POS_RANK[row["pos"]], row["homonym"])
            key = lemma
            old = rows.get(key)
            if old is None or row["_rank"] < old["_rank"]:
                rows[key] = row
    log(f"dictionary: {len(rows)} teachable headwords")
    return list(rows.values())


def load_core() -> list[dict]:
    rows = []
    with open(os.path.join(SRC, "core.txt"), encoding="utf-8") as f:
        for n, line in enumerate(f):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("|")
            if len(parts) != 3:
                sys.exit(f"core.txt: bad line {line!r}")
            lemma, meaning, note = parts
            meanings = [m.strip() for m in meaning.split(";") if m.strip()]
            rows.append({"lemma": lemma, "m": meanings, "note": note, "order": n})
    return rows


def load_meaning_overrides() -> tuple[dict[str, tuple[list[str], str]], set[str]]:
    """meanings.txt: lemma|meanings|note replaces the dictionary's first sense; "-lemma" drops a word."""
    over: dict[str, tuple[list[str], str]] = {}
    drop: set[str] = set()
    with open(os.path.join(SRC, "meanings.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            if line.startswith("-"):
                drop.add(line[1:])
                continue
            lemma, meaning, note = line.split("|")
            over[lemma] = ([m.strip() for m in meaning.split(";") if m.strip()], note)
    return over, drop


def load_authored_sentences() -> list[tuple[str, str, int]]:
    out = []
    with open(os.path.join(SRC, "sentences.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            ko, en, lvl = line.split("|")
            out.append((ko.strip(), en.strip(), int(lvl)))
    return out


def load_tatoeba() -> dict[int, tuple[str, str]]:
    def read(name):
        path = os.path.join(RAW, name)
        if not os.path.exists(path):
            path = os.path.join(os.path.dirname(RAW), name)
        with bz2.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                yield line.rstrip("\n").split("\t")

    kor = {}
    for row in read("kor_sentences.tsv.bz2"):
        if len(row) < 3:
            continue
        text = row[2].strip()
        if "\n" in text or len(text) > 80 or len(text) < 4 or KO_BLOCK.search(text):
            continue
        kor[int(row[0])] = text
    links = defaultdict(list)
    for row in read("kor-eng_links.tsv.bz2"):
        if len(row) < 2:
            continue
        a, b = int(row[0]), int(row[1])
        if a in kor:
            links[a].append(b)
    needed = {b for bs in links.values() for b in bs}
    eng = {}
    for row in read("eng_sentences.tsv.bz2"):
        if len(row) < 3:
            continue
        sid = int(row[0])
        if sid in needed:
            eng[sid] = row[2].strip()
    pairs = {}
    for a, bs in links.items():
        trans = sorted((eng[b] for b in bs if b in eng), key=len)
        if trans and not EN_BLOCK.search(trans[0]):
            pairs[a] = (kor[a], trans[0])
    log(f"tatoeba: {len(kor)} korean sentences, {len(pairs)} with English")
    return pairs


def is_polite(text: str) -> bool:
    return re.search(r"(요|니다|니까|세요|까요|죠)[.?!]*$", text) is not None


def sentence_ok(text: str, level: int) -> bool:
    toks = tokens(text)
    max_len = {1: 5, 2: 7, 3: 9, 4: 12, 5: 14, 6: 16}[level]
    if not (2 <= len(toks) <= max_len):
        return False
    if level <= 2 and not is_polite(text):
        return False
    if re.search(r"[A-Za-z0-9]", text):
        return False
    return True


# -------------------------------------------------------------------- grammar
def load_grammar() -> list[dict]:
    sys.path.insert(0, SRC)
    import importlib
    points: list[dict] = []
    for name in ("grammar_1", "grammar_2", "grammar_3", "grammar_4", "grammar_5", "grammar_6"):
        if os.path.exists(os.path.join(SRC, name + ".py")):
            points += importlib.import_module(name).POINTS
    ids = [p["id"] for p in points]
    assert len(ids) == len(set(ids)), "duplicate grammar ids"
    for p in points:
        for ex in p["examples"]:
            ex["r"] = romanize(ex["t"])
        for q in p["quiz"]:
            if q["type"] == "order":
                q["tokens"] = tokens(q["answer"])
                q["r"] = romanize(q["answer"])
    log(f"grammar: {len(points)} points")
    return points


# ----------------------------------------------------------------------- main
def main() -> None:
    rows = load_dictionary()
    overrides, dropped = load_meaning_overrides()
    rows = [r for r in rows if r["lemma"] not in dropped]
    for r in rows:
        if r["lemma"] in overrides:
            r["m"], r["override_note"] = overrides[r["lemma"]]
    by_lemma = {r["lemma"]: r for r in rows}
    core = load_core()

    counts = lemma_counts(rows)
    for r in rows:
        # Corpus use first; the old wordfreq score only breaks ties (and ranks words the corpus never saw).
        r["z"] = math.log10(1 + usage(r, counts)) + 0.05 * zipf(r["lemma"], r["pos"])

    seen: set[str] = set()
    picked: dict[int, list[dict]] = {n: [] for n in range(1, 7)}

    def make(r: dict, level: int, core_note: str = "", core_m: list[str] | None = None, core_order: int | None = None) -> None:
        lemma = r["lemma"]
        if lemma in seen:
            return
        seen.add(lemma)
        w = {"l": lemma, "s": lemma, "m": core_m or r["m"], "pos": [r["pos"]], "lvl": level,
             "y": romanize(r["pron"], lemma), "t": r["origin"] or lemma,
             "x": core_note or r.get("override_note") or (f"Sino-Korean: {r['origin']}" if r["origin"] else ""),
             "_z": r["z"], "_core": core_order, "_dict_examples": r["dict_examples"]}
        picked[level].append(w)

    # Core list first, in its authored order (meanings from the dictionary where it has the word).
    for c in core:
        r = by_lemma.get(c["lemma"])
        if r is None:
            if not c["m"]:
                log(f"core word not in dictionary and no meaning given: {c['lemma']}")
                continue
            r = {"lemma": c["lemma"], "pos": "phrase", "lvl": 1, "m": c["m"], "pron": c["lemma"],
                 "origin": "", "z": 9.0, "dict_examples": []}
        if c["lemma"] in ("네", "아니요"):
            r = {**r, "pos": "interjection"}  # the dictionary lists 네 first as the pronoun "you"
        make(r, 1, core_note=c["note"], core_m=c["m"] or None, core_order=c["order"])
    # One-syllable words outside the core list are mostly homonym traps (이 tooth, 시 city):
    # keep only the clearly useful ones.
    ONE_OK = set("물 밥 집 차 꽃 눈 비 손 발 말 책 옷 돈 길 산 강 몸 땅 밤 낮 문 방 잠 술 빵 약 피 개 새 소 배 귀 코 입 위 밑 앞 뒤 옆 안 밖 달 해 별 봄 꿈 힘 맛 멋 끝 때 곳 것 번 분 명 살 쪽 더 또 잘 못 안 꼭 늘 꽤 참".split())

    pools: dict[int, list[dict]] = defaultdict(list)
    for r in rows:
        pools[r["lvl"]].append(r)
    for p in pools.values():
        p.sort(key=lambda r: (-r["z"], r["lemma"]))
    for pool in pools.values():
        pool[:] = [r for r in pool if len(r["lemma"]) > 1 or r["lemma"] in ONE_OK]

    def fill(level: int, pool: int) -> None:
        for r in pools[pool]:
            if len(picked[level]) >= QUOTA[level]:
                return
            make(r, level)

    for level in range(1, 7):
        fill(level, POOL_OF_LEVEL[level])
    for level in range(1, 7):  # top up from the next pool if a pool ran dry
        if len(picked[level]) < QUOTA[level] and POOL_OF_LEVEL[level] < 3:
            fill(level, POOL_OF_LEVEL[level] + 1)

    words: list[dict] = []
    for level in range(1, 7):
        lw = picked[level]
        core_part = sorted((w for w in lw if w["_core"] is not None), key=lambda w: w["_core"])
        rest = sorted((w for w in lw if w["_core"] is None), key=lambda w: (-w["_z"], w["l"]))
        words.extend(core_part + rest)
        log(f"level {LEVELS[level - 1]}: {len(lw)} words ({len(core_part)} core)")
    for i, w in enumerate(words, start=1):
        w["id"] = i

    # ---- sentences: authored first, then Tatoeba
    sentences: dict[int, dict] = {}
    chosen: dict[int, list[int]] = {w["id"]: [] for w in words}
    word_by_id = {w["id"]: w for w in words}
    by_first: dict[str, list[int]] = defaultdict(list)  # first syllable of a token → candidate words
    for w in words:
        for s in stems(w["l"], w["pos"][0]) + stems(w["l"], w["pos"][0], weak=True):
            if s:
                by_first[s[0]].append(w["id"])

    def words_in(text: str) -> list[int]:
        found = []
        for t in tokens(text):
            for wid in by_first.get(t[0], ()):
                w = word_by_id[wid]
                if wid not in found and token_has(t, w["l"], w["pos"][0]):
                    found.append(wid)
        return found

    AUTH_BASE = 9_000_000
    for n, (ko, en, lvl) in enumerate(load_authored_sentences()):
        sid = AUTH_BASE + n
        wids = words_in(ko)
        sentences[sid] = {"id": sid, "t": ko, "en": en, "r": romanize(ko), "lvl": lvl, "w": wids}
        for wid in wids:
            chosen[wid].append(sid)
    log(f"authored sentences: {len(sentences)}")

    pairs = load_tatoeba()
    used_count: dict[int, int] = defaultdict(int)
    hits = 0
    cand_by_word: dict[int, list[int]] = defaultdict(list)
    for sid, (ko, _) in pairs.items():
        for wid in words_in(ko):
            cand_by_word[wid].append(sid)
    for w in words:
        good = []
        for sid in cand_by_word.get(w["id"], ()):
            ko, en = pairs[sid]
            if not sentence_ok(ko, w["lvl"]):
                continue
            good.append((used_count[sid], 1 if NAMES.search(ko) else 0, len(ko), sid))
        good.sort()
        for _, _, _, sid in good[:2]:
            used_count[sid] += 1
            if sid not in sentences:
                ko, en = pairs[sid]
                sentences[sid] = {"id": sid, "t": ko, "en": en, "r": romanize(ko), "lvl": w["lvl"], "w": words_in(ko)}
            chosen[w["id"]].append(sid)
        if good:
            hits += 1
    log(f"words with a Tatoeba sentence: {hits}/{len(words)}")
    for wid, ids in chosen.items():
        ids.sort(key=lambda s: len(sentences[s]["t"]))
    none = sum(1 for ids in chosen.values() if not ids)
    log(f"words without any example: {none}")

    # ---- dictionary sentences with translations, for words still without an example
    translations = load_translations()
    pending: dict[str, int] = {}
    added = 0
    for w in words:
        if chosen[w["id"]]:
            continue
        cands = dict_candidates(w)
        if not cands:
            cands = dict_candidates(w, extra=4)  # a longer sentence beats none
        done = [c for c in cands if c in translations]
        if done:
            ko = done[0]
            sid = next((i for i, v in sentences.items() if v["t"] == ko), None)
            if sid is None:
                sid = AUTH_BASE + 100_000 + len(sentences)
                sentences[sid] = {"id": sid, "t": ko, "en": translations[ko], "r": romanize(ko),
                                  "lvl": w["lvl"], "w": words_in(ko)}
            chosen[w["id"]].append(sid)
            added += 1
        elif cands:
            pending[cands[0]] = w["lvl"]
    log(f"dictionary sentences used: {added}; still to translate: {len(pending)}")
    os.makedirs(RAW, exist_ok=True)
    with open(PENDING, "w", encoding="utf-8") as f:
        json.dump(pending, f, ensure_ascii=False, indent=0)
    none = sum(1 for ids in chosen.values() if not ids)
    log(f"words without any example now: {none}")

    grammar = load_grammar()
    out_words = []
    for w in words:
        o = {"id": w["id"], "s": w["s"], "y": w["y"], "n": w["y"], "m": w["m"], "pos": w["pos"],
             "lvl": w["lvl"], "ex": chosen[w["id"]]}
        if w["t"] != w["s"]:
            o["t"] = w["t"]
        if w["x"]:
            o["x"] = w["x"]
        out_words.append(o)

    levels = packlib.build_levels("ko", LEVELS, LEVEL_META, out_words, chosen, grammar,
                                  WORDS_PER_LESSON, VOCAB_MINUTES)
    packlib.dump(os.path.join(OUT, "vocab.json"), out_words, ROOT)
    packlib.dump(os.path.join(OUT, "sentences.json"), sorted(sentences.values(), key=lambda s: s["id"]), ROOT)
    packlib.dump(os.path.join(OUT, "grammar.json"), grammar, ROOT)
    for lv in levels:
        packlib.dump(os.path.join(OUT, "levels", f"{lv['id']}.json"), lv, ROOT)
    with open(os.path.join(SRC, "pack.json"), encoding="utf-8") as f:
        pack = json.load(f)
    pack["levels"] = [{k: v for k, v in lv.items() if k != "units"} for lv in levels]
    pack["wordCount"] = len(out_words)
    pack["sentenceCount"] = len(sentences)
    pack["grammarCount"] = len(grammar)
    packlib.dump(os.path.join(OUT, "pack.json"), pack, ROOT)

    lic = os.path.join(ROOT, "assets", "licenses")
    os.makedirs(lic, exist_ok=True)
    with open(os.path.join(RAW, "krdict-LICENSE.txt"), encoding="utf-8") as f:
        text = f.read()
    with open(os.path.join(lic, "ko-krdict-cc-by-sa.txt"), "w", encoding="utf-8") as f:
        f.write("Korean Basic Dictionary (한국어기초사전) — National Institute of Korean Language\n"
                "https://krdict.korean.go.kr — text content under Creative Commons Attribution-ShareAlike.\n\n" + text)
    with open(os.path.join(lic, "ko-credits.txt"), "w", encoding="utf-8") as f:
        f.write("Korean pack credits\n\n"
                "Headwords, learner levels, English meanings, pronunciation and Sino-Korean origins: "
                "Korean Basic Dictionary (한국어기초사전), National Institute of Korean Language, CC BY-SA "
                "(https://krdict.korean.go.kr). Example sentences: Tatoeba (CC BY 2.0 FR, https://tatoeba.org) "
                "and HomiLabs. Word order by frequency: wordfreq (Apache 2.0 / CC BY-SA 4.0) with mecab-ko-dic "
                "(Apache 2.0). Grammar notes: HomiLabs. Romanization follows the Revised Romanization of Korean.\n")


if __name__ == "__main__":
    main()

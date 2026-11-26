#!/usr/bin/env python3
"""build_content_fr.py — builds the French (fr) content pack for Lingo15.

Inputs (data/raw/fr, see scripts/fetch_sources.sh):
  Lexique383.tsv          lemmas, every inflected form, and film/book frequencies
                          (New, Pallier et al., CC BY-SA 4.0)
  kaikki-French.jsonl     English Wiktionary's French entries as data (wiktextract, CC BY-SA 4.0):
                          English meanings, noun gender, plurals, feminine forms, auxiliary verb
  fra_sentences / fra-eng_links / eng_sentences   Tatoeba (CC BY 2.0 FR)
Authored: content_src/fr/core.txt (function words, greetings, numbers, calendar, colours,
reflexive verbs), must.txt (everyday topic words), meanings.txt (meaning overrides),
grammar_*.py, pack.json.

Output: assets/content/fr/ (pack, vocab, sentences, grammar, levels/*.json).

Level policy: no open French list carries CEFR tags (FLELex is non-commercial), so levels
come from usage. Words are ranked by how often they occur in film subtitles (spoken French,
60 %) and books (40 %); the quota per level (A1 600 … C1 1500, C2 the rarer remainder) is
filled from the top, after the authored core and must lists. Deterministic: same inputs,
same output (lesson ids are stored in progress).

Needs: python3 with `wordfreq` (pip install wordfreq in a venv).
"""
from __future__ import annotations

import bz2
import csv
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import packlib  # noqa: E402
from packlib import log  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw", "fr")
SRC = os.path.join(ROOT, "content_src", "fr")
OUT = os.path.join(ROOT, "assets", "content", "fr")

LEVELS = ["a1", "a2", "b1", "b2", "c1", "c2"]
QUOTA = {1: 600, 2: 700, 3: 900, 4: 1200, 5: 1500, 6: 1200}
WORDS_PER_LESSON = {1: 7, 2: 8, 3: 8, 4: 9, 5: 9, 6: 9}
VOCAB_MINUTES = {1: 10, 2: 10, 3: 10, 4: 11, 5: 11, 6: 11}
LEVEL_META = {
    1: ("A1", "First steps", "Greetings, numbers, family, food and everyday basics."),
    2: ("A2", "Everyday life", "Shopping, travel, work and simple conversation."),
    3: ("B1", "On your own", "Cope with most situations while travelling or at work."),
    4: ("B2", "Fluent talk", "Discuss many topics with spontaneity and detail."),
    5: ("C1", "Skilled use", "Express yourself fluently in demanding contexts."),
    6: ("C2", "Mastery", "Rarer and specialised words for near-native command."),
}
LEVEL_NUMBER = {"A1": 1, "A2": 2, "B1": 3, "B2": 4, "C1": 5, "C2": 6}
ARTICLE = {"m": "un", "f": "une"}

# Lexique grammatical category -> our part of speech.
LEX_POS = {
    "NOM": "noun", "VER": "verb", "AUX": "verb", "ADJ": "adjective", "ADV": "adverb",
    "PRE": "preposition", "CON": "conjunction", "PRO:per": "pronoun", "PRO:ind": "pronoun",
    "PRO:pos": "pronoun", "PRO:int": "pronoun", "PRO:rel": "pronoun", "PRO:dem": "pronoun",
    "ART:def": "determiner", "ART:ind": "determiner", "ADJ:pos": "determiner",
    "ADJ:dem": "determiner", "ADJ:ind": "determiner", "ADJ:int": "determiner",
    "ADJ:num": "number",
}
# Wiktionary part of speech -> ours.
WIKT_POS = {
    "noun": "noun", "verb": "verb", "adj": "adjective", "adv": "adverb", "prep": "preposition",
    "conj": "conjunction", "pron": "pronoun", "det": "determiner", "num": "number",
    "intj": "interjection", "phrase": "phrase", "article": "determiner",
}
# Senses tagged like this are not taught (regional, old, rude).
BAD_TAGS = {
    "obsolete", "archaic", "dated", "vulgar", "derogatory", "offensive", "ethnic-slur", "rare",
    "literary", "nonstandard", "slang", "Quebec", "Louisiana", "Belgium", "Switzerland", "Canada",
    "Acadia", "Cajun", "Africa", "Cameroon", "Senegal", "Ivory-Coast", "Algeria", "Morocco",
    "Tunisia", "Congo", "Haiti", "Mauritius", "North-America", "Brittany", "Occitan", "slur",
    "pejorative", "euphemistic", "taboo", "historical", "eye-dialect", "misspelling", "hapax",
    "abbreviation", "initialism", "acronym", "proscribed", "uncommon", "colloquial-regional",
}
REGIONAL = {"Quebec", "Louisiana", "Belgium", "Switzerland", "Canada", "Acadia", "Cajun", "Africa",
            "Cameroon", "Senegal", "Ivory-Coast", "Algeria", "Morocco", "Tunisia", "Congo", "Haiti",
            "Mauritius", "North-America", "Brittany", "Occitan"}
WEAPONS = re.compile(r"(fusil|mitrai|revolver|pistolet|grenade|canon|bombard|artillerie|poignard|"
                     r"épée|sabre|baïonnette|obus|missile|munition|cartouche)", re.I)
# English meanings that are rude or unsuitable for a general course.
BLOCK = re.compile(
    r"\b(vulgar|offensive|slur|derogatory|obscene|sexual|fornicat|prostitut|rape|nazi|swastika|"
    r"genital|penis|vagina|porn|erotic|lewd|whore|bastard|cock|cunt|fuck|shit|pussy|dick|"
    r"masturbat|orgasm|semen|sperm|anus|vulva|clitoris|testicle|condom|slut|bitch|racist|"
    r"genocide|holocaust|suicide|torture)\b", re.I)
# Crude, sexual or hateful French words: never taught, and sentences with them are skipped.
FR_VULGAR = re.compile(
    r"(merde|putain|\bcon\b|\bcons\b|conne|connard|connerie|salope|\bpute\b|\bbite\b|couille|"
    r"baiser|\bbaise|foutre|\bfout|enculé|enculer|\bnique|\bcul\b|chier|chiotte|pédé|négro|nègre|"
    r"bougnoule|youpin|nazi|hitler|prostitu|sexe|sexuel|sexy|porno|érot|bordel|pénis|vagin|"
    r"\bsein\b|\bseins\b|nichon|nudité|\bnu\b|\bnue\b|\bnus\b|\bnues\b|branl|masturb|orgasm|"
    r"sperme|bander|pervers|pédophil|inceste|gouine|tapette|zob|merdique|emmerd|foutu|salaud|"
    r"batard|bâtard|\bsaoul|\bsoûl|viol\b|violer|torture)", re.I)
# Violence, death and drugs: fine as vocabulary at higher levels, but not in example sentences.
FR_SENSITIVE = re.compile(
    r"(terroris|suicid|massacre|holocauste|génocide|meurtr|assassin|cadavre|\btuer|\btué|"
    r"crève|crever|mourir|\bmort\b|\bmorte\b|\bmorts\b|\bmortes\b|décès|poignard|\bsang\b|"
    r"bombe|esclav|kamikaze|jihad|djihad|clochard|ivrogne|alcoolique|drogue|cocaïne|héroïne|"
    r"cannabis|cigare|tabac|guerre|armée|\barme\b|\barmes\b|soldat|crime|cancer|tortur)", re.I)
# Words sentences may use freely even though FR_BLOCK mentions their stem (kept short).
NAMES = {"tom", "marie", "mary", "john", "boston", "tatoeba", "muiriel", "alice", "bob", "fadil",
         "layla", "sami", "paris", "france", "toms", "jean", "pierre", "paul", "sophie", "julie"}

# Closed-class words a sentence may start with; the capital is lowered in word-order tiles
# so it does not give the first tile away. Elided forms (j', l', qu') count by their stem.
CLOSED_CLASS = {
    "je", "j", "tu", "il", "elle", "on", "nous", "vous", "ils", "elles", "le", "la", "l", "les",
    "un", "une", "des", "du", "mon", "ma", "mes", "ton", "ta", "tes", "son", "sa", "ses", "notre",
    "nos", "votre", "vos", "leur", "leurs", "ce", "c", "cet", "cette", "ces", "qui", "que", "qu",
    "quoi", "où", "quand", "comment", "pourquoi", "combien", "quel", "quelle", "quels", "quelles",
    "est-ce", "si", "s", "et", "mais", "ou", "donc", "car", "dans", "sur", "sous", "avec", "pour",
    "sans", "chez", "en", "à", "de", "d", "au", "aux", "ne", "n", "m", "t", "me", "te", "se",
    "ici", "là", "aujourd'hui", "demain", "hier", "maintenant", "toujours", "souvent", "jamais",
    "parfois", "bientôt", "puis", "ensuite", "alors", "aussi", "très", "beaucoup", "peu", "trop",
    "plus", "moins", "tout", "tous", "toute", "toutes", "rien", "personne", "chaque", "plusieurs",
    "quelques", "après", "avant", "pendant", "depuis", "vers", "entre", "devant", "derrière",
    "bien", "mal", "oui", "non", "voici", "voilà", "y", "lui", "eux", "moi", "toi", "ça",
    "il y a", "peut-être", "d'accord", "pas", "même", "autre", "autres", "cela", "ceci", "celui",
}


# ------------------------------------------------------------------ helpers
def norm(s: str) -> str:
    """Lower case with one kind of apostrophe and no non-breaking spaces."""
    return (s.replace("’", "'").replace("‘", "'").replace(" ", " ").replace(" ", " ")
            .replace(" ", " ").lower())


def tidy(s: str) -> str:
    """Display form of a Tatoeba sentence: straight apostrophes, one normal space, and a
    non-breaking space before ? ! : ; as French typography wants."""
    s = s.replace("’", "'").replace("‘", "'").replace(" ", " ").replace(" ", " ")
    s = re.sub(r"\s+", " ", s.replace(" ", " ")).strip()
    s = re.sub(r"\s*([?!:;»])", " \\1", s)
    s = re.sub(r"(«)\s*", "« ", s)
    s = s.replace(" : ", " : ").replace(" ; ", " ; ")
    s = re.sub(r" ([?!:;»]) ", " \\1 ", s)
    s = re.sub(r"([?!]) ([?!])", "\\1\\2", s).replace("  ", " ")
    s = s.replace("  ", " ")
    # ? ! at the very end must not be followed by a stray space
    return s.strip()


EDGE = re.compile(r"^[\s\"'„“”‚‘’«»()\[\]{}.,;:!?¿¡…–—-]+|[\s\"'„“”‚‘’«»()\[\]{}.,;:!?¿¡…–—-]+$")


def tokens(text: str) -> list[str]:
    out = []
    for raw in re.split(r"\s+", text.replace(" ", " ")):
        t = EDGE.sub("", raw)
        if t:
            out.append(t)
    return out


def split_meanings(text: str) -> list[str]:
    out = []
    for m in re.split(r"\s*;\s*", text.strip()):
        m = m.strip()
        if m and m not in out:
            out.append(m)
    return out[:4]


# ---------------------------------------------------------------- Lexique
FORMS: dict[str, Counter] = defaultdict(Counter)    # form -> {(lemma, pos): weight}
LEMMA_FREQ: dict[tuple[str, str], tuple[float, float]] = {}  # (lemma, pos) -> (films, books)


def load_lexique() -> None:
    path = os.path.join(RAW, "lexique", "Lexique383", "Lexique383.tsv")
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            pos = LEX_POS.get(r["cgram"])
            if not pos:
                continue
            lemma = r["lemme"].strip().lower()
            form = r["ortho"].strip().lower()
            if not lemma or not form:
                continue
            ff, fb = float(r["freqfilms2"] or 0), float(r["freqlivres"] or 0)
            FORMS[form][(lemma, pos)] += ff + fb + 0.001
            lf, lb = float(r["freqlemfilms2"] or 0), float(r["freqlemlivres"] or 0)
            old = LEMMA_FREQ.get((lemma, pos), (0.0, 0.0))
            LEMMA_FREQ[(lemma, pos)] = (max(old[0], lf), max(old[1], lb))
    log(f"lexique: {len(FORMS)} forms, {len(LEMMA_FREQ)} lemma/pos pairs")


def score(lemma: str, pos: str) -> float:
    films, books = LEMMA_FREQ.get((lex(lemma), pos), (0.0, 0.0))
    sc = 0.5 * math.log10(films + 0.05) + 0.5 * math.log10(books + 0.05)
    if (lemma, pos) in LATER:
        sc -= 1.0  # the level audit judged it too hard for the level frequency gave it
    if FR_SENSITIVE.search(lemma) or WEAPONS.search(lemma):
        sc -= 1.2  # dark vocabulary is real French, but it belongs later in the course
    return sc


LEMMA_RANK: dict[str, int] = {}


def build_ranks() -> None:
    best: dict[str, float] = {}
    for (lemma, pos) in LEMMA_FREQ:
        best[lemma] = max(best.get(lemma, -9), score(lemma, pos))
    for i, (lemma, _) in enumerate(sorted(best.items(), key=lambda kv: (-kv[1], kv[0])), 1):
        LEMMA_RANK[lemma] = i


def lex(w: str) -> str:
    """Lexique writes the ligature œ as oe."""
    return w.replace("œ", "oe").replace("æ", "ae")


def readings(form: str) -> set[tuple[str, str]]:
    """Dominant (lemma, pos) readings of a written form."""
    c = FORMS.get(lex(form))
    if not c:
        return set()
    total = sum(c.values())
    top = max(c.values())
    return {k for k, v in c.items() if v >= 0.25 * total or v == top}


DET = {"le", "la", "les", "l", "un", "une", "des", "du", "de", "d", "mon", "ma", "mes", "ton", "ta",
       "tes", "son", "sa", "ses", "notre", "nos", "votre", "vos", "leur", "leurs", "ce", "cet",
       "cette", "ces", "quel", "quelle", "quels", "quelles", "chaque", "plusieurs", "quelques",
       "aucun", "aucune", "autre", "au", "aux", "tout", "toute", "tous", "toutes"}
SUBJ = {"je", "j", "tu", "il", "elle", "on", "nous", "vous", "ils", "elles", "ne", "n", "me", "m",
        "te", "t", "se", "s", "y", "en", "qui", "que", "qu", "ce", "c", "pas"}


def strict_readings(form: str, prev: str) -> set[tuple[str, str]]:
    """Readings sure enough to link an example to a word: clearly the main reading of the form,
    or a noun right after a determiner, or a verb right after a subject pronoun."""
    c = FORMS.get(lex(form))
    if not c:
        return set()
    total = sum(c.values())
    out = set()
    for (lemma, pos), v in c.items():
        share = v / total
        if share >= 0.6 or (pos == "noun" and prev in DET and share >= 0.1) or \
                (pos == "verb" and prev in SUBJ and share >= 0.1) or \
                (pos == "adjective" and share >= 0.15):
            out.add((lemma, pos))
    return out


ELIDED = {"l", "d", "j", "m", "t", "s", "n", "c", "qu", "jusqu", "lorsqu", "puisqu", "quoiqu"}


def token_parts(tok: str) -> list[str]:
    """A written token as the forms to look up: l'homme -> homme, vas-tu -> vas, tu."""
    t = norm(tok)
    if lex(t) in FORMS:
        return [t]
    parts: list[str] = []
    for chunk in re.split(r"[-]", t):
        if not chunk:
            continue
        if "'" in chunk:
            left, _, right = chunk.partition("'")
            if left in ELIDED and right:
                chunk = right
        if chunk in ELIDED or chunk in ("t", "ci", "là"):
            parts.append(chunk)
            continue
        parts.append(chunk)
    return parts


# --------------------------------------------------------------- Wiktionary
def clean_gloss_pieces(gloss: str) -> list[str]:
    g = re.sub(r"\s*\([^)]*\)", "", gloss).strip()
    g = re.sub(r"\s+", " ", g)
    pieces = [p.strip() for p in re.split(r"\s*[;,]\s*", g) if p.strip()]
    keep = []
    lead_to = pieces[0].lower().startswith("to ") if pieces else False
    for i, p in enumerate(pieces):
        p = re.sub(r"^(a|an|the) ", "", p) if not lead_to else p
        if (":" in p or len(p.split()) > 4 or p.endswith(".") or re.search(r"-er\b|\bused\b|\bdenot|\brefers\b", p)
                or p.lower() in ("sr", "jr")):
            continue
        if lead_to and i > 0 and not p.lower().startswith("to "):
            p = "to " + p
        keep.append(p)
    if not keep and pieces and not re.search(r"\bused\b", pieces[0]):
        keep = [" ".join(pieces[0].split()[:4])]
    return keep


FORM_OF = re.compile(
    r"^(alternative|alternate|abbreviation|initialism|contraction|clipping|diminutive|augmentative|"
    r"obsolete|misspelling|nonstandard|eye dialect|dated form|archaic|feminine|masculine|plural|"
    r"singular|inflection|present|past|participle|synonym|superseded|rare|informal|verlan|"
    r"short for|apocopic|elision|elided|pronunciation spelling|spelling)\b.*\b(of|for)\b",
    re.I)


def wikt_entry(d: dict) -> dict | None:
    senses = d.get("senses") or []
    good: list = []
    # first pass drops every flagged sense; if nothing is left, regional labels are forgiven
    # (the plain sense of "légume" is tagged Louisiana only because of its gender there)
    for bad in (BAD_TAGS, BAD_TAGS - REGIONAL):
        good = []
        for s in senses:
            tags = set(s.get("tags") or [])
            if "form-of" in tags or "alt-of" in tags or tags & bad:
                continue
            gl = s.get("glosses") or []
            if not gl:
                continue
            text = gl[0] if len(gl) == 1 else gl[-1]
            if FORM_OF.match(text) or text.lower().startswith(("inflection of", "plural of")):
                continue
            good.append((len(gl), text, tags))
        if good:
            break
    if not good:
        return None
    top = [g for g in good if g[0] == 1] or good
    meanings: list[str] = []
    informal = True
    for _, text, tags in top:
        for p in clean_gloss_pieces(text):
            if p.lower() not in {m.lower() for m in meanings} and not BLOCK.search(p):
                meanings.append(p)
        informal = informal and bool(tags & {"informal", "colloquial", "familiar"})
        if len(meanings) >= 3:
            break
    if not meanings:
        return None
    gender = ""
    for h in d.get("head_templates") or []:
        if h.get("name") == "fr-noun":
            gender = (h.get("args") or {}).get("1", "") or gender
        elif not gender:
            m = re.search(r"\b(m|f|mf)\b", h.get("expansion") or "")
            gender = m.group(1) if m else gender
    plural = ""
    fem = ""
    mplural = ""
    aux = ""
    rf = ""
    for f in d.get("forms") or []:
        tg = set(f.get("tags") or [])
        word = f.get("form", "")
        if not word or word == "no-table-tags":
            continue
        if tg == {"plural"} and not plural:
            plural = word
        if "feminine" in tg and "plural" not in tg and "table-tags" not in tg and not fem:
            fem = word
        if {"masculine", "plural"} <= tg and not mplural:
            mplural = word
        if {"infinitive", "reflexive"} <= tg and not rf and " " in word or {"infinitive", "reflexive"} <= tg and "'" in word:
            rf = rf or word
        if word in ("avoir + past participle", "être + past participle") and not aux:
            aux = word.split()[0]
    tags_all = set()
    for _, _, t in good:
        tags_all |= t
    ipa = ""
    for s in d.get("sounds") or []:
        if s.get("ipa"):
            ipa = s["ipa"]
            break
    if d["pos"] == "verb":
        aux_both = any(f.get("form") == "avoir + past participle" for f in d.get("forms") or []) and \
            any(f.get("form") == "être + past participle" for f in d.get("forms") or [])
        if aux_both:
            aux = "both"
    return {"m": meanings[:3], "g": gender, "plural": plural, "fem": fem, "mplural": mplural,
            "aux": aux, "informal": informal, "ipa": ipa,
            "rf": rf if all(t[2] & {"reflexive", "pronominal"} for t in good) else "",
            "pos_wikt": d["pos"]}


def load_wikt(wanted: set[str]) -> dict[tuple[str, str], list[dict]]:
    cache = os.path.join(RAW, "wikt_cache.json")
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(
            os.path.join(RAW, "kaikki-French.jsonl")):
        with open(cache, encoding="utf-8") as f:
            raw = json.load(f)
        return {tuple(k.split("\t")): v for k, v in raw.items()}
    out: dict[tuple[str, str], list[dict]] = defaultdict(list)
    with open(os.path.join(RAW, "kaikki-French.jsonl"), encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if d.get("lang_code") != "fr":
                continue
            pos = WIKT_POS.get(d.get("pos", ""))
            word = d["word"].strip().lower()
            if not pos or word not in wanted:
                continue
            e = wikt_entry(d)
            if e:
                out[(word, pos)].append(e)
    with open(cache, "w", encoding="utf-8") as f:
        json.dump({f"{k[0]}\t{k[1]}": v for k, v in out.items()}, f, ensure_ascii=False)
    log(f"wiktionary: {len(out)} usable entries")
    return out


# ------------------------------------------------------------------- authored
def load_core() -> list[dict]:
    rows = []
    with open(os.path.join(SRC, "core.txt"), encoding="utf-8") as f:
        for n, line in enumerate(f):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("|")
            if len(parts) != 7:
                sys.exit(f"core.txt: bad line {line!r}")
            lvl, pos, word, meaning, fr, en, note = parts
            rows.append({"lvl": LEVEL_NUMBER[lvl], "pos": pos, "word": word,
                         "m": split_meanings(meaning), "fr": fr, "en": en, "note": note,
                         "order": n, "core": True})
    return rows


def load_must() -> list[tuple[int, str]]:
    rows = []
    with open(os.path.join(SRC, "must.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            lvl, _, word = line.partition(" ")
            rows.append((LEVEL_NUMBER[lvl], word.strip()))
    return rows


def load_meaning_overrides() -> dict[tuple[str, str], list[str]]:
    """meanings.txt: pos|word|meaning; meaning; ... — fixes for words the data glosses badly."""
    out: dict[tuple[str, str], list[str]] = {}
    for name in ("meanings.txt", "meanings_fix.txt"):  # the second wins
        path = os.path.join(SRC, name)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if not line or line.startswith("#"):
                    continue
                pos, word, meaning = line.split("|", 2)
                out[(word, pos)] = split_meanings(meaning)
    return out


DROP: set[tuple[str, str]] = set()
NOTE_FIX: dict[tuple[str, str], str] = {}
BAD_SIDS: set[int] = set()
LATER: set[tuple[str, str]] = set()  # (word, pos) ranked later by the level audit
EXAMPLES: dict[str, tuple[str, str]] = {}  # display form -> authored (French, English)
GOOD_SIDS: set[int] = set()  # empty = no restriction (before the review pass exists)


def load_review_files() -> None:
    """Outputs of the review pass (scripts/fr_apply_review.py): words to drop, note and gender
    fixes, and example sentences that turned out wrong."""
    def lines(name):
        path = os.path.join(SRC, name)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                for line in f:
                    line = line.rstrip("\n")
                    if line and not line.startswith("#"):
                        yield line
    for line in lines("drop.txt"):
        pos, word = line.split("|")[:2]
        DROP.add((word, pos))
    for line in lines("notes.txt"):
        pos, word, note = line.split("|", 2)
        NOTE_FIX[(word, pos)] = note
    for line in lines("bad_sentences.txt"):
        BAD_SIDS.add(int(line.split("|")[0]))
    for line in lines("examples.txt"):
        form, fr, en = line.split("|")
        EXAMPLES[form] = (fr, en)
    for line in lines("later.txt"):
        pos, word = line.split("|")[:2]
        LATER.add((word, pos))
    for line in lines("good_sentences.txt"):
        GOOD_SIDS.add(int(line.split("|")[0]))
    for line in lines("gender.txt"):
        word, g = line.split("|")[:2]
        GENDER_OVERRIDE[word] = g


# --------------------------------------------------------------- picking words
# Standard gender for nouns Wiktionary lists under both genders.
GENDER_OVERRIDE = {
    "tour": "m", "livre": "m", "poste": "f", "mode": "f", "vase": "m", "page": "f", "voile": "m",
    "somme": "m", "manche": "f", "pendule": "f", "moule": "m", "mousse": "f", "critique": "f",
    "physique": "m", "solde": "m", "vapeur": "f", "garde": "f", "enseigne": "f", "mémoire": "f",
    "radio": "f", "pause": "f", "foie": "m", "mine": "f", "poêle": "f", "pensée": "f",
    "gîte": "m", "greffe": "f", "grenade": "f", "office": "m", "parallèle": "m", "aide": "f",
    "tigre": "m", "souris": "f", "bus": "m", "espoir": "m", "garde": "f", "capitaine": "m", "air": "m", "œuvre": "f", "oeuvre": "f", "orgue": "m",
    "délice": "m", "amour": "m", "automne": "m", "gens": "m", "couple": "m", "enfant": "m",
}
# Lexique lemmas that are not teachable words in their own right.
SKIP_LEMMAS = {"vacance", "est", "merci", "bonjour", "salut", "bonsoir", "tant", "ficher", "gosse",
               "pote", "gars", "boulot", "gueule", "chéri", "bouffer", "flic", "mec", "meuf",
               "ouais", "truc", "machin", "bagnole", "fric", "fringue", "bosser", "taf", "ado",
               "resto", "ordi", "mieux", "mater", "kiffer", "foutre", "paf", "ben", "bah", "hein"}
# Words that exist only in the plural: shown with "les", no gender quiz.
PLURAL_ONLY = {"gens", "vacances", "ciseaux", "lunettes", "funérailles", "frais", "fiançailles",
               "mœurs", "arrhes", "environs", "retrouvailles", "ténèbres", "ordures", "courses"}
# Adjectives whose feminine and plural never change.
INVARIABLE_ADJ = {"marron", "orange", "super", "sympa", "chic", "bon marché", "rose"}


def is_wordlike(w: str) -> bool:
    return bool(re.fullmatch(r"[a-zàâäçéèêëîïôöùûüÿœæ'-]+", w)) and len(w) >= 2


ETRE_VERBS = {"aller", "venir", "arriver", "partir", "entrer", "rentrer", "sortir", "monter",
              "descendre", "tomber", "rester", "naître", "mourir", "retourner", "devenir",
              "revenir", "décéder", "parvenir", "intervenir", "survenir", "repartir", "passer",
              "remonter", "retomber", "ressortir", "redescendre", "apparaître"}
ETRE_OR_AVOIR = {"monter", "descendre", "sortir", "rentrer", "retourner", "passer", "remonter",
                 "ressortir", "redescendre"}


def verb_note(word: str, e: dict) -> str:
    bits = []
    if is_irregular_verb(word):
        bits.append("Irregular verb")
    if word in ETRE_OR_AVOIR:
        bits.append("Auxiliary: être, or avoir with an object")
    elif word in ETRE_VERBS:
        bits.append("Auxiliary: être")
    return " · ".join(bits)


IRREGULAR_VERBS = {
    "être", "avoir", "aller", "faire", "dire", "pouvoir", "vouloir", "savoir", "devoir", "venir",
    "voir", "prendre", "mettre", "partir", "sortir", "dormir", "ouvrir", "lire", "écrire", "boire",
    "connaître", "croire", "falloir", "pleuvoir", "recevoir", "vivre", "suivre", "courir", "tenir",
    "apprendre", "comprendre",
    "offrir", "souffrir", "cuire", "plaire", "taire", "rire", "naître", "mourir", "valoir",
    "asseoir", "s'asseoir", "obtenir", "devenir", "revenir", "retenir", "maintenir", "conduire",
    "construire", "détruire", "produire", "traduire", "joindre", "peindre", "craindre", "éteindre",
    "atteindre", "plaindre", "résoudre", "conclure", "paraître", "disparaître", "reconnaître",
    "surprendre", "reprendre", "permettre", "promettre", "admettre", "remettre", "commettre",
    "découvrir", "couvrir", "accueillir", "cueillir", "dormir", "servir", "sentir", "mentir",
    "convaincre", "vaincre", "battre", "combattre", "coudre", "moudre", "ouvrir", "fuir", "haïr",
}


def is_irregular_verb(w: str) -> bool:
    return w in IRREGULAR_VERBS or w.endswith(("prendre", "mettre", "venir", "tenir", "duire"))


def noun_info(word: str, entries: list[dict]) -> dict | None:
    """Gender, article and notes for a noun; None when the data cannot settle its gender."""
    if word in PLURAL_ONLY:
        return {"g": None, "text": f"les {word}", "note": "Plural only", "e": entries[0]}
    genders = []
    for e in entries:
        g = e["g"]
        if g in ("m", "f", "mf", "mfbysense", "m-p", "f-p") and g not in genders:
            genders.append(g)
    if not genders:
        return None
    forced = GENDER_OVERRIDE.get(word)
    if forced in ("m", "f") and forced not in genders:
        genders.insert(0, forced)
    if genders[0] in ("mf", "mfbysense") and forced not in ("m", "f"):
        return {"g": None, "text": word, "note": f"un {word} (m) · une {word} (f)", "e": entries[0]}
    forced = GENDER_OVERRIDE.get(word)
    if forced and forced in genders:
        pick = forced
    else:
        pick = genders[0]
    if pick in ("m-p", "f-p"):
        return {"g": None, "text": f"les {word}",
                "note": "Plural only · " + ("masculine" if pick == "m-p" else "feminine"),
                "e": entries[0]}
    if pick not in ("m", "f"):
        return None
    e = next((x for x in entries if x["g"] == pick), entries[0])
    art = ARTICLE[pick]
    note = ""
    if e["plural"] and e["plural"] != word + "s" and not (word[-1] in "sxz" and e["plural"] == word):
        note = f"Plural: les {e['plural']}"
    if pick == "m" and e["fem"] and e["fem"] != word:
        note = (note + " · " if note else "") + f"Feminine: une {e['fem']}"
    other = [g for g in genders if g in ("m", "f") and g != pick]
    if other and not note:
        note = "Also " + ("masculine" if other[0] == "m" else "feminine") + " with another meaning"
    return {"g": art, "text": f"{art} {word}", "note": note, "e": e}


def adjective_note(word: str, e: dict) -> str:
    bits = []
    if word in INVARIABLE_ADJ:
        return "Does not change for gender or number"
    if e["fem"] and e["fem"] != word:
        bits.append(f"Feminine: {e['fem']}")
    if e["mplural"] and e["mplural"] not in (word + "s", word):
        bits.append(f"Plural: {e['mplural']}")
    return " · ".join(bits)


def build_word(row: dict, wikt: dict, overrides: dict) -> dict | None:
    entry = build_word_raw(row, wikt, overrides)
    if entry is not None and not row.get("core") and (row["word"], row["pos"]) in NOTE_FIX:
        entry["x"] = NOTE_FIX[(row["word"], row["pos"])]
    return entry


def build_word_raw(row: dict, wikt: dict, overrides: dict) -> dict | None:
    """One vocabulary entry (dict with s, l, m, pos, x, g?) or None if unusable."""
    pos = row["pos"]
    word = row["word"]
    key = (word, pos)
    entries = wikt.get(key) or []
    entry: dict = {"l": word, "pos": [pos], "x": row.get("note", "")}
    meanings = list(row.get("m") or [])
    if not meanings and key in overrides:
        meanings = overrides[key]
    if not meanings and entries:
        meanings = entries[0]["m"]
    if key in overrides and not row.get("core"):
        meanings = overrides[key]
    if not meanings:
        return None
    entry["m"] = meanings
    if pos == "noun" and not entries and word in PLURAL_ONLY and meanings:
        entry["s"] = f"les {word}"
        entry["x"] = entry["x"] or "Plural only"
        return entry
    if pos == "noun":
        if not entries:
            return None
        info = noun_info(word, entries)
        if not info:
            return None
        entry["s"] = info["text"]
        if info["g"]:
            entry["g"] = info["g"]
        if not entry["x"]:
            entry["x"] = info["note"]
        if not row.get("m") and key not in overrides:
            entry["m"] = info["e"]["m"]
        entry["l"] = word
    elif pos == "verb":
        e = entries[0] if entries else {"aux": "", "rf": ""}
        if e.get("rf"):
            entry["s"] = entry["l"] = e["rf"]
            if not entry["x"]:
                entry["x"] = "Reflexive verb"
        else:
            entry["s"] = word
            if not entry["x"]:
                entry["x"] = verb_note(word, e) if entries else ""
    elif pos == "adjective":
        entry["s"] = word
        if not entry["x"] and entries:
            entry["x"] = adjective_note(word, entries[0])
    else:
        entry["s"] = word
    return entry


# ------------------------------------------------------------------- Tatoeba
def load_tatoeba():
    def read(name):
        path = os.path.join(RAW, name)
        if not os.path.exists(path):  # the English list is shared with other packs
            path = os.path.join(os.path.dirname(RAW), name)
        with bz2.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                yield line.rstrip("\n").split("\t")

    fra = {}
    for row in read("fra_sentences.tsv.bz2"):
        if len(row) < 3:
            continue
        text = tidy(row[2])
        if "\n" in text or len(text) > 100 or len(text) < 8:
            continue
        fra[int(row[0])] = text
    links = defaultdict(list)
    for row in read("fra-eng_links.tsv.bz2"):
        if len(row) < 2:
            continue
        a, b = int(row[0]), int(row[1])
        if a in fra:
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
    seen_text: set[str] = set()
    for a, bs in sorted(links.items()):
        trans = sorted((eng[b] for b in bs if b in eng), key=len)
        if trans and fra[a] not in seen_text:
            seen_text.add(fra[a])
            pairs[a] = (fra[a], trans[0])
    log(f"tatoeba: {len(fra)} french sentences, {len(pairs)} with English")
    return pairs


TARGET_LEN = {1: 5, 2: 6, 3: 8, 4: 10, 5: 12, 6: 13}
MAX_TOKENS = {1: 7, 2: 9, 3: 12, 4: 15, 5: 18, 6: 20}
# A sentence at level L may use a lemma only if its overall rank is within this cap
# (or the learner has met the word at that level already).
RANK_CAP = {1: 1400, 2: 2600, 3: 5000, 4: 9000}
CAPITALISED = re.compile(r"[A-ZÀ-Ý]")


class Sentence:
    __slots__ = ("sid", "text", "en", "keys", "lemmas", "forms", "skeys", "n", "lemma_ranks", "sensitive")

    def __init__(self, sid, text, en):
        self.sid = sid
        self.text = text
        self.en = en
        self.keys: set[tuple[str, str]] = set()
        self.skeys: set[tuple[str, str]] = set()
        self.lemmas: set[str] = set()
        self.forms: set[str] = set()
        self.n = 0
        self.lemma_ranks: list[tuple[str, int]] = []
        self.sensitive = False


def analyse_sentence(sid: int, text: str, en: str) -> Sentence | None:
    toks = tokens(text)
    if not (3 <= len(toks) <= 20):
        return None
    if FR_VULGAR.search(text) or re.search(r"[0-9@/_\\*#]", text) or re.search(r"\b(sex|porn)", en, re.I):
        return None
    if BLOCK.search(en):
        return None
    s = Sentence(sid, text, en)
    s.n = len(toks)
    s.sensitive = bool(FR_SENSITIVE.search(text))
    prev = ""
    for i, tok in enumerate(toks):
        low = norm(tok)
        if low.split("'")[-1] in NAMES or low in NAMES:
            return None
        if i > 0 and CAPITALISED.match(tok) and not tok.isupper():
            # a capital inside a sentence means a name (Paris, Marie); the pronoun
            # "Je" never has one, so reject them all for simplicity
            if toks[i - 1][-1:] not in ".!?:»":
                return None
        parts = token_parts(tok)
        if not parts:
            return None
        for p in parts:
            rd = readings(p)
            s.skeys |= strict_readings(p, prev)
            prev = p
            if not rd:
                if p in ELIDED or p in ("ci", "là"):
                    continue
                return None
            lem_best = min(rd, key=lambda k: (LEMMA_RANK.get(k[0], 10**6), k[0]))[0]
            for k in rd:
                s.keys.add(k)
                s.lemmas.add(k[0])
            s.forms.add(p)
            s.lemma_ranks.append((lem_best, LEMMA_RANK.get(lem_best, 10**6)))
    return s


def sentence_fits(s: Sentence, level: int, known: set[str], target_lemma: str) -> bool:
    if s.n > MAX_TOKENS[level]:
        return False
    if s.sensitive and not FR_SENSITIVE.search(target_lemma):
        return False
    cap = RANK_CAP.get(level)
    if cap is None:
        return True
    own = set(target_lemma.replace("'", " ").split()) | {target_lemma}
    for lemma, rank in s.lemma_ranks:
        if lemma in own or rank <= cap or lemma in known:
            continue
        return False
    return True


# -------------------------------------------------------------------- grammar
def load_grammar(lowercase_words: set[str]) -> list[dict]:
    sys.path.insert(0, SRC)
    import importlib
    points: list[dict] = []
    for name in ("grammar_a1", "grammar_a2", "grammar_b1", "grammar_b2", "grammar_c"):
        if os.path.exists(os.path.join(SRC, name + ".py")):
            points += importlib.import_module(name).POINTS
    ids = [p["id"] for p in points]
    assert len(ids) == len(set(ids)), "duplicate grammar ids"

    def tiles(s: str) -> list[str]:
        t = tokens(s)
        if t:
            first = t[0]
            stem = norm(first).split("'")[0] if "'" in first else norm(first)
            if first[0] != first[0].lower() and stem in lowercase_words:
                t[0] = first[0].lower() + first[1:]
        return t

    for p in points:
        p["examples"] = [{"t": tidy(e["t"]), "en": e["en"]} for e in p["examples"]]
        for q in p["quiz"]:
            if q["type"] == "mc":
                q["options"] = [tidy(o) if re.search(r"[?!:;]", o) else o for o in q["options"]]
            if q["type"] == "order":
                q["answer"] = tidy(q["answer"])
                q["tokens"] = tiles(q["answer"])
    log(f"grammar: {len(points)} points")
    return points


# ----------------------------------------------------------------------- main
def main() -> None:
    load_review_files()
    load_lexique()
    build_ranks()
    core = load_core()
    must = load_must()
    overrides = load_meaning_overrides()

    # ---- candidate lemmas: usable in Lexique and in Wiktionary
    wanted = {l for (l, _) in LEMMA_FREQ if is_wordlike(l)}
    wanted |= {r["word"].lower() for r in core} | {w.lower() for _, w in must}
    wanted |= {re.sub(r"^(se |s')", "", r["word"]) for r in core if r["pos"] == "verb"}
    wikt = load_wikt(wanted)

    seen: set[str] = set()
    picked: dict[int, list[dict]] = {n: [] for n in range(1, 7)}

    def add(row: dict, level: int) -> bool:
        w = build_word(row, wikt, overrides)
        if not w:
            return False
        key = w["s"]
        if key in seen:
            return False
        seen.add(key)
        w["lvl"] = level
        w["_ex"] = (row.get("fr", ""), row.get("en", ""))
        w["_core"] = bool(row.get("core"))
        w["_key"] = (row["word"], row["pos"])
        picked[level].append(w)
        return True

    group_rank = {"phrase": 0, "pronoun": 1, "number": 2}
    core_sorted = sorted(core, key=lambda r: (
        r["lvl"], group_rank.get(r["pos"], 3) if r["lvl"] == 1 else 3, r["order"]))
    for row in core_sorted:
        if row["pos"] == "noun" and (row["word"], "noun") not in wikt and row["word"] not in PLURAL_ONLY:
            log(f"core noun without data: {row['word']}")
            continue
        add(row, row["lvl"])

    # ---- everyday topic words
    for level, word in must:
        options = [p for p in ("noun", "adjective", "verb", "adverb", "preposition", "conjunction",
                               "pronoun", "phrase", "interjection") if (word, p) in wikt]
        if not options:
            log(f"must word without data: {word}")
            continue
        pos = max(options, key=lambda p: score(word, p))
        add({"pos": pos, "word": word, "m": [], "fr": "", "en": "", "note": "", "core": False},
            level)

    # ---- frequency pool
    pool = []
    for (lemma, pos), (films, books) in LEMMA_FREQ.items():
        if pos in ("number",) or not is_wordlike(lemma) or lemma[0] != lemma[0].lower():
            continue
        if FR_VULGAR.search(lemma) or (lemma, pos) not in wikt:
            continue
        if films + books < 0.3 or lemma in SKIP_LEMMAS or (lemma, pos) in DROP:
            continue
        if wikt[(lemma, pos)][0]["informal"]:
            continue
        # Lexique tags participles and capitalised nouns oddly; skip lemmas that are only
        # a form of another word (the part of speech must have its own entry)
        pool.append((score(lemma, pos), lemma, pos))
    pool.sort(key=lambda t: (-t[0], t[1]))
    log(f"frequency pool: {len(pool)} candidates")

    seen_lemma = {re.sub(r"^(se |s')", "", w["l"]) for lw in picked.values() for w in lw}
    seen_lemma |= {w["l"] for lw in picked.values() for w in lw}
    idx = 0
    for level in range(1, 7):
        while len(picked[level]) < QUOTA[level] and idx < len(pool):
            sc, lemma, pos = pool[idx]
            idx += 1
            # one entry per lemma unless the second part of speech is also common
            if lemma in seen_lemma:
                continue
            if add({"pos": pos, "word": lemma, "m": [], "fr": "", "en": "", "note": "",
                    "core": False}, level):
                seen_lemma.add(lemma)
                seen_lemma.add(re.sub(r"^(se |s')", "", picked[level][-1]["l"]))

    # ---- ordering inside each level
    words: list[dict] = []
    for level in range(1, 7):
        lw = picked[level]
        core_part = [w for w in lw if w["_core"]]
        rest = sorted((w for w in lw if not w["_core"]),
                      key=lambda w: (-score(*w["_key"]), w["l"]))
        words.extend(core_part + rest)
        log(f"level {LEVELS[level - 1]}: {len(lw)} words ({len(core_part)} core)")
    for i, w in enumerate(words, start=1):
        w["id"] = i

    with open(os.path.join(RAW, "word_keys.json"), "w", encoding="utf-8") as f:
        json.dump({w["id"]: list(w["_key"]) for w in words}, f, ensure_ascii=False)

    # ---- sentences: the core word's own example first, then Tatoeba
    pairs = load_tatoeba()
    sents: dict[int, Sentence] = {}
    by_key: dict[tuple[str, str], list[int]] = defaultdict(list)
    by_lemma: dict[str, list[int]] = defaultdict(list)
    for sid, (fr, en) in pairs.items():
        if sid in BAD_SIDS:
            continue
        s = analyse_sentence(sid, fr, en)
        if not s:
            continue
        sents[sid] = s
        for k in s.skeys:
            by_key[k].append(sid)
            by_lemma[k[0]].append(sid)
    log(f"usable sentences: {len(sents)}")

    known_at: dict[int, set[str]] = {}
    seen_lemmas: set[str] = set()
    for level in range(1, 7):
        for w in words:
            if w["lvl"] == level:
                seen_lemmas.add(lex(re.sub(r"^(se |s')", "", w["l"])))
        known_at[level] = set(seen_lemmas)

    sentences: dict[int, dict] = {}
    chosen: dict[int, list[int]] = {}
    OWN_BASE = 9_000_000
    own = 0
    for w in words:
        chosen[w["id"]] = []
        fr, en = w["_ex"]
        if not (fr and en) and w["s"] in EXAMPLES:
            fr, en = EXAMPLES[w["s"]]
        if fr and en and OWN_BASE + w["id"] not in BAD_SIDS:
            sid = OWN_BASE + w["id"]
            sentences[sid] = {"id": sid, "t": tidy(fr), "en": en, "r": "", "lvl": w["lvl"],
                              "w": [w["id"]]}
            chosen[w["id"]].append(sid)
            own += 1
    log(f"authored examples: {own}")

    by_form: dict[str, list[int]] = defaultdict(list)
    for sid, snt in sents.items():
        for fm in snt.forms:
            by_form[fm].append(sid)

    def phrase_regex(text: str):
        if "…" in text:
            a_, b_ = [p.strip() for p in text.split("…")]
            left = r"(?:\bne\b|\bn')" if a_ == "ne" else r"\b" + re.escape(a_) + r"\b"
            return re.compile(left + r".*\b" + re.escape(b_) + r"\b")
        first, _, rest = text.partition(" ")
        plural = re.escape(first) + "s?" + (" " + re.escape(rest) if rest else "")
        return re.compile(r"(?<![\w'])" + plural + r"(?![\w])")

    used: dict[int, int] = defaultdict(int)
    hits = 0
    closed_pos = {"pronoun", "determiner", "preposition", "conjunction", "adverb", "number"}
    def find_good(w: dict, restricted: bool) -> list:
        """Sorted (times used, length distance, length, sid) of the sentences that can
        illustrate word w; restricted keeps only sentences a reviewer passed."""
        lemma = lex(re.sub(r"^(se |s')", "", w["l"]))
        pos = w["pos"][0]

        def candidates(source: int) -> list[int]:
            """Sentence ids for the word; source 0 is the exact reading, 1 the lemma in any
            part of speech, 2 the written form (function words only)."""
            if " " in lemma or "…" in lemma or w["_key"][1] == "phrase":
                if source:
                    return []
                rx = phrase_regex(norm(lemma))
                return [sid for sid, snt in sents.items() if rx.search(norm(snt.text))][:4000]
            if w["_core"] and pos in closed_pos:
                return by_form.get(norm(lemma), []) if source == 0 else []
            if w["_core"]:
                return by_lemma.get(lemma, []) if source == 0 else []
            if source == 0:
                return by_key.get((lemma, pos), [])
            if source == 1:
                return by_lemma.get(lemma, [])
            return by_form.get(norm(lemma), []) if pos in closed_pos or lemma in PLURAL_ONLY else []

        found = []
        known = known_at[w["lvl"]]
        for source in (0, 1, 2):
            for sid in candidates(source):
                if restricted and sid not in GOOD_SIDS:
                    continue
                if not restricted and sid in GOOD_SIDS:
                    continue
                snt = sents[sid]
                if sentence_fits(snt, w["lvl"], known, lemma):
                    found.append((used[sid], abs(snt.n - TARGET_LEN[w["lvl"]]), len(snt.text), sid))
            if found:
                break
        found.sort()
        return found

    for w in words:
        good = find_good(w, bool(GOOD_SIDS))
        added = 0
        for _, _, _, sid in good[:200]:
            if added >= 2:
                break
            if sid in chosen[w["id"]]:
                continue
            used[sid] += 1
            snt = sents[sid]
            if sid not in sentences:
                sentences[sid] = {"id": sid, "t": snt.text, "en": snt.en, "r": "", "lvl": w["lvl"], "w": []}
            sentences[sid]["w"].append(w["id"])
            chosen[w["id"]].append(sid)
            added += 1
        if good:
            hits += 1
    log(f"words with a Tatoeba sentence: {hits}/{len(words)}")
    for wid, ids in chosen.items():
        ids.sort(key=lambda s: len(sentences[s]["t"]))
    none = [w for w in words if not chosen[w["id"]]]
    log(f"words without any example: {len(none)}")
    rescue_out = os.environ.get("FR_RESCUE_OUT")
    if rescue_out and GOOD_SIDS:
        # fresh candidates for the words left without an example, to be reviewed (docs/french.md)
        items = []
        for w in none:
            cands = find_good(w, False)[:4]
            items.append({"id": w["id"], "lvl": w["lvl"], "s": w["s"], "pos": w["pos"][0], "m": w["m"],
                          "x": w.get("x", ""), "new_word": False,
                          "ex": [{"sid": c[3], "fr": sents[c[3]].text, "en": sents[c[3]].en} for c in cands]})
        with open(rescue_out, "w", encoding="utf-8") as f:
            json.dump([i for i in items if i["ex"]], f, ensure_ascii=False)
        log(f"rescue candidates written for {sum(1 for i in items if i['ex'])} words")
    if none:
        log("  e.g. " + ", ".join(w["s"] for w in none[:25]))

    # ---- grammar and path
    lowercase = set(CLOSED_CLASS)
    grammar = load_grammar(lowercase)
    out_words = []
    for w in words:
        o = {"id": w["id"], "s": w["s"], "y": "", "n": "", "m": w["m"], "pos": w["pos"],
             "lvl": w["lvl"], "ex": chosen[w["id"]]}
        if w["l"] != w["s"]:
            o["l"] = w["l"]
        if "g" in w:
            o["g"] = w["g"]
        if w["x"]:
            o["x"] = w["x"]
        out_words.append(o)

    levels = packlib.build_levels(
        "fr", LEVELS, LEVEL_META, out_words, chosen, grammar,
        WORDS_PER_LESSON, VOCAB_MINUTES,
    )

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


if __name__ == "__main__":
    main()

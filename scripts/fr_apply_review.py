#!/usr/bin/env python3
"""fr_apply_review.py — turns the review of the French word list into source files.

Input: result_NN.json files from the review pass (one per batch of 300 words, see
docs/french.md) plus data/raw/fr/word_keys.json and assets/content/fr/vocab.json from the
build the batches were cut from. Output, in content_src/fr/: meanings.txt, drop.txt,
notes.txt, bad_sentences.txt, gender.txt, which build_content_fr.py reads.

Usage: python3 scripts/fr_apply_review.py <folder> [--pass2]
  first pass: result_NN.json for batch_NN.json (replaces the five files);
  --pass2, --pass3, --rescue: pass2_result_NN.json for pass2_NN.json (and so on), added to what the files hold.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "content_src", "fr")


def main(folder: str, pass2: str) -> None:
    keys = {int(k): v for k, v in json.load(open(os.path.join(ROOT, "data/raw/fr/word_keys.json"))).items()}
    vocab = {w["id"]: w for w in json.load(open(os.path.join(ROOT, "assets/content/fr/vocab.json"), encoding="utf-8"))}
    meanings, drop, notes, bad, gender = [], [], [], [], []
    pattern, prefix = (f"{pass2}_result_*.json", f"{pass2}_") if pass2 else ("result_*.json", "batch_")
    for path in sorted(glob.glob(os.path.join(folder, pattern))):
        n = re.search(r"result_(\d+)", path).group(1)
        batch = {w["id"]: w for w in json.load(open(os.path.join(folder, f"{prefix}{n}.json"), encoding="utf-8"))}
        r = json.load(open(path, encoding="utf-8"))
        for wid, w in batch.items():
            assert vocab[wid]["s"] == w["s"], f"batch {n} no longer matches the build at id {wid}"
        for e in r["meanings"]:
            word, pos = keys[e["id"]]
            m = [re.sub(r"\s+", " ", x).strip() for x in e["m"] if x and x.strip()]
            if m:
                meanings.append(f"{pos}|{word}|{'; '.join(m[:3])}")
        for e in r["drop"]:
            word, pos = keys[e["id"]]
            drop.append(f"{pos}|{word}|{e.get('why', '')}")
        for e in r["note_fixes"]:
            word, pos = keys[e["id"]]
            notes.append(f"{pos}|{word}|{e['x']}")
        for e in r["gender"]:
            word, pos = keys[e["id"]]
            g = "f" if e["s"].startswith("une ") else "m" if e["s"].startswith("un ") else ""
            if g:
                gender.append(f"{word}|{g}|{e['s']}")
        for e in r["bad_examples"]:
            bad.append(f"{e['sid']}|{e.get('why', '')}")

    def write(name, header, lines):
        if pass2:  # keep what earlier passes found; a new line for the same key wins
            old = [l for l in open(os.path.join(SRC, name), encoding="utf-8").read().split("\n")[1:] if l]
            keyed = {}
            for l in old + lines:
                parts = l.split("|")
                key = parts[0] if name in ("bad_sentences.txt", "gender.txt") else "|".join(parts[:2])
                keyed[key] = l
            lines = list(keyed.values())
        with open(os.path.join(SRC, name), "w", encoding="utf-8") as f:
            f.write(header + "\n" + "\n".join(lines) + "\n")
        print(name, len(lines))

    write("meanings.txt", "# pos|word|meanings (review pass): replaces the Wiktionary meanings", meanings)
    write("drop.txt", "# pos|word|why: words the review judged unsuitable", drop)
    write("notes.txt", "# pos|word|note: replaces the generated note (empty removes it)", notes)
    write("bad_sentences.txt", "# sentence id|why: examples the review judged wrong", bad)
    write("gender.txt", "# word|m or f|article: gender fixes", gender)

    # sentences a reviewer saw and passed: what the build may link as examples
    reviewed = set()
    for pat in ("batch_[0-9][0-9].json", "pass[0-9]_[0-9][0-9].json", "rescue_[0-9][0-9].json", "rescue[0-9]_[0-9][0-9].json"):
        for path in glob.glob(os.path.join(folder, pat)):
            for w in json.load(open(path, encoding="utf-8")):
                reviewed |= {e["sid"] for e in w["ex"] if e["sid"] < 9_000_000}
    bad_ids = {int(l.split("|")[0]) for l in open(os.path.join(SRC, "bad_sentences.txt"), encoding="utf-8").read().split("\n")[1:] if l}
    good = sorted(reviewed - bad_ids)
    with open(os.path.join(SRC, "good_sentences.txt"), "w", encoding="utf-8") as f:
        f.write("# sentence ids a reviewer passed (Tatoeba); the build links examples only from these\n"
                + "\n".join(map(str, good)) + "\n")
    print("good_sentences.txt", len(good))


if __name__ == "__main__":
    extra = [a for a in sys.argv[2:] if a.startswith("--")]
    main(sys.argv[1], extra[0].lstrip("-") if extra else "")

#!/usr/bin/env python3
"""fr_apply_audit.py — applies the level audit of the French word list (see docs/french.md).

Input: audit_a1.json / audit_a2.json ({"demote": ["un dieu", ...], "add": [{"word", "why"}]})
plus the current assets/content/fr/vocab.json and data/raw/fr/word_keys.json.
Output: content_src/fr/later.txt (pos|word: ranked a notch later) and extra lines in must.txt.

Usage: python3 scripts/fr_apply_audit.py <folder with audit_*.json>
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "content_src", "fr")
# Words the audit proposed for promotion that a course really teaches in the named level.
PROMOTE_A1 = {"oncle", "tante", "professeur", "bureau", "jardin", "salon", "verre", "bouteille",
              "magasin", "marché", "cinéma", "musique", "sport", "film", "taxi", "billet", "gauche",
              "droite", "vite", "tard", "question", "réponse", "classe"}


def main(folder: str) -> None:
    vocab = {w["s"]: w for w in json.load(open(os.path.join(ROOT, "assets/content/fr/vocab.json"), encoding="utf-8"))}
    keys = {int(k): v for k, v in json.load(open(os.path.join(ROOT, "data/raw/fr/word_keys.json"))).items()}
    later, must_add = [], []
    existing = open(os.path.join(SRC, "must.txt"), encoding="utf-8").read()
    for level, name in ((1, "audit_a1.json"), (2, "audit_a2.json")):
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            continue
        a = json.load(open(path, encoding="utf-8"))
        for s in a["demote"]:
            w = vocab.get(s)
            if not w:
                print("unknown word in demote:", s)
                continue
            word, pos = keys[w["id"]]
            if not w.get("_core"):
                later.append(f"{pos}|{word}")
        for e in a["add"]:
            word = e["word"].strip()
            promote = e.get("why") == "promote"
            if promote and level == 1 and word not in PROMOTE_A1:
                continue  # A1 promotions come only from the vetted list
            word = re.sub(r"^(se |s')", "", word)  # reflexive verbs enter as the base verb
            line = f"A{level} {word}"
            if line not in existing and line not in must_add:
                must_add.append(line)
    with open(os.path.join(SRC, "later.txt"), "w", encoding="utf-8") as f:
        f.write("# pos|word: ranked a notch later (level audit)\n" + "\n".join(sorted(set(later))) + "\n")
    with open(os.path.join(SRC, "must.txt"), "a", encoding="utf-8") as f:
        f.write("# added by the level audit\n" + "\n".join(must_add) + "\n")
    print("later.txt", len(set(later)), "must additions", len(must_add))


if __name__ == "__main__":
    main(sys.argv[1])

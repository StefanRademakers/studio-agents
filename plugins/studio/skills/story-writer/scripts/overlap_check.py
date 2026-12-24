#!/usr/bin/env python3
"""Find word runs that a new text shares with an original script.

Usage:  python overlap_check.py original.txt new.txt [--n 6] [--ignore NAME,NAME]

For Extract (the Treatment must not carry lines of the script) and Rewrite (the clean-room check).
Prints every run of N or more words found in both texts, longest first, with a short context from the
new text. Character and place names given with --ignore are skipped. Standard library only.
"""
import re
import sys

WORD = re.compile(r"[\w'’]+", re.U)


def tokens(text):
    return [w.lower() for w in WORD.findall(text)]


def runs(orig, new, n, ignore):
    grams = {}
    for i in range(len(orig) - n + 1):
        grams.setdefault(tuple(orig[i:i + n]), i)
    found, i = [], 0
    while i <= len(new) - n:
        key = tuple(new[i:i + n])
        if key in grams and not set(key) <= ignore:
            j, k = i + n, grams[key] + n
            while j < len(new) and k < len(orig) and new[j] == orig[k]:
                j, k = j + 1, k + 1
            found.append((j - i, " ".join(new[i:j])))
            i = j
        else:
            i += 1
    return sorted(set(found), key=lambda x: -x[0])


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    n = int(argv[argv.index("--n") + 1]) if "--n" in argv else 6
    ignore = set()
    if "--ignore" in argv:
        ignore = {w.lower() for w in argv[argv.index("--ignore") + 1].split(",")}
    with open(argv[1], encoding="utf-8", errors="replace") as f:
        orig = tokens(f.read())
    with open(argv[2], encoding="utf-8", errors="replace") as f:
        new = tokens(f.read())
    hits = runs(orig, new, n, ignore)
    print(f"{len(hits)} shared run(s) of {n}+ words")
    for length, text in hits:
        print(f"{length:3d}  {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

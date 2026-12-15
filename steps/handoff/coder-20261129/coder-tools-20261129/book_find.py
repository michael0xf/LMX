"""Find a substring in the paragraphs of a chapter of the semantics book and print the RU and EN paragraphs of both
languages around every hit (the whole paragraph, so that a missing counterpart is visible).

    python book_find.py TREE CHAPTER NEEDLE
"""
import io
import re
import sys


def chapters(tree):
    text = io.open(tree + "/provenance/semantics-book.md", encoding="utf-8", newline="").read()
    parts = re.split(r"^@@ (.+)$", text, flags=re.M)
    out = {}
    for i in range(1, len(parts), 2):
        body = parts[i + 1]
        ru, en = body.split("\n[EN]\n", 1)
        ru = ru.split("\n[RU]\n", 1)[1]
        out[parts[i].split("|")[0].strip()] = (ru, en)
    return out


def paragraphs(block):
    return [p for p in re.split(r"\n\s*\n", block.strip("\n")) if p.strip()]


def main():
    tree, name, needle = sys.argv[1:4]
    ru, en = chapters(tree)[name]
    for lang, block in (("en", en), ("ru", ru)):
        paras = paragraphs(block)
        hits = [n for n, p in enumerate(paras) if needle in p]
        print("=== %s %s: %d paragraphs, needle in %s" % (name, lang, len(paras), hits))
        for n in hits:
            print("--- [%03d]" % n)
            print(paras[n])
    ru, en = paragraphs(ru), paragraphs(en)
    print("=== counts: ru %d en %d" % (len(ru), len(en)))


if __name__ == "__main__":
    main()

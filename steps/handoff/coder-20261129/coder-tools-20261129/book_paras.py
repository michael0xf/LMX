"""Print numbered paragraphs of one language block of chapters of the semantics book (to compare RU and EN).

    python book_paras.py TREE SPEC [SPEC ...]

SPEC = chapter[:from-to][@ru|@en]:  id of the chapter, an optional range of paragraphs (Python slice, open ends
allowed), an optional language; without the language both are printed. Paragraphs are the blocks separated by blank
lines of the language block; each is printed with its number and its first 400 characters (newlines shown as |).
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
    tree = sys.argv[1]
    book = chapters(tree)
    for spec in sys.argv[2:]:
        spec = spec.strip()
        lang_only = None
        if spec.endswith("@ru") or spec.endswith("@en"):
            spec, lang_only = spec[:-3], spec[-2:]
        name, _, span = spec.partition(":")
        first, _, last = span.partition("-")
        for lang in ((lang_only,) if lang_only else ("ru", "en")):
            paras = paragraphs(book[name][0 if lang == "ru" else 1])
            a = int(first) if first else 0
            b = int(last) if last else len(paras)
            print("=== %s %s: %d paragraphs, showing %d..%d" % (name, lang, len(paras), a, b))
            for number in range(a, min(b, len(paras))):
                text = paras[number].replace("\n", " | ")
                print("[%03d] %s" % (number, text[:400] + (" …" if len(text) > 400 else "")))


if __name__ == "__main__":
    main()

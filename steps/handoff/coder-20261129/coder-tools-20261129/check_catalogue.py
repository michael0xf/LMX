"""Independent consistency check of the examples catalogue of a repository tree (lead's check, DOCS24).

    python check_catalogue.py REPO_ROOT

Uses only the extraction module of the catalogue tool (which documents and blocks are places); everything else is
checked here: every place of the documents is a row of places.tsv with the same document, kind, block and line and
the bytes of its src file; no row is extra; src holds exactly the identifiers; every identifier has one index row.
Exit 1 on any difference.
"""
import io
import os
import sys

TOOLS = ("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
         "edition-20261124/helper/haiku/catalogue/tools")


def main():
    root = sys.argv[1].rstrip("/")
    sys.path.insert(0, TOOLS)
    import corpus_lib as c
    import catalog_ext as E
    c.REPO = root
    c.ROOT = "docs/spec/patterns"
    places = E.places()
    cat = root + "/tests/doc_examples"
    rows = {}
    order = []
    for line in io.open(cat + "/places.tsv", encoding="utf-8").read().splitlines()[1:]:
        ident, doc, kind, block, number = line.split("\t")
        key = (doc, kind, int(block) if block != "-" else 0, int(number))
        rows[key] = ident
        order.append(key)
    problems = []
    if len(order) != len(set(order)):
        problems.append("places.tsv has duplicate rows")
    seen = set()
    texts = {}
    for place in places:
        key = (place["doc"], place["kind"], place["block"], place["line"])
        ident = rows.get(key)
        if ident is None:
            problems.append("place not in places.tsv: %s" % (key,))
            continue
        seen.add(key)
        # The extension in storage follows the identifier's first place: .lmx for a file place, .lm3 for a block.
        path = next(("%s/src/%s.%s" % (cat, ident, ext) for ext in ("lm3", "lmx") if os.path.isfile("%s/src/%s.%s" % (cat, ident, ext))), None)
        if path is None:
            problems.append("no src file for " + ident)
            continue
        data = open(path, "rb").read()
        if data != place["text"].encode("utf-8"):
            problems.append("place differs from its src file: %s (%s)" % (ident, place["doc"]))
        if b"\r" in data or not data.endswith(b"\n") or data.endswith(b"\n\n"):
            problems.append("src hygiene: " + ident)
        texts[ident] = data
    for key in order:
        if key not in seen:
            problems.append("row of places.tsv is not a place of the documents: %s" % (rows[key],))
    files = {}
    for name in os.listdir(cat + "/src"):
        files[os.path.splitext(name)[0]] = name
    if set(files) != set(texts):
        problems.append("src identifiers differ from places: only src %s, only places %s" % (
            sorted(set(files) - set(texts))[:5], sorted(set(texts) - set(files))[:5]))
    for ident in set(files) & set(texts):
        if open(cat + "/src/" + files[ident], "rb").read() != texts[ident]:
            problems.append("two texts under one identifier: " + ident)
    index = {}
    for line in io.open(cat + "/index.tsv", encoding="utf-8").read().splitlines()[2:]:
        cells = line.split("\t")
        if len(cells) == 9:
            index[cells[0]] = cells
        else:
            problems.append("bad index row: " + line[:60])
    if set(index) != set(texts):
        problems.append("index identifiers differ from places: only index %s, only places %s" % (
            sorted(set(index) - set(texts))[:5], sorted(set(texts) - set(index))[:5]))
    for ident, cells in index.items():
        number = sum(1 for key in order if rows[key] == ident)
        if cells[2] != str(number):
            problems.append("places column of %s is %s, rows %d" % (ident, cells[2], number))
        if cells[6] == "не проверен":
            problems.append("still not checked: " + ident)
    print("places of the documents %d | rows %d | texts %d | index rows %d | problems %d" % (
        len(places), len(order), len(texts), len(index), len(problems)))
    for problem in problems[:30]:
        print("   ", problem)
    raise SystemExit(1 if problems else 0)


if __name__ == "__main__":
    main()

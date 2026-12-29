#!/usr/bin/env python3
"""classify.py TABLE.tsv OUT.tsv RESULT.json...   (haiku, 28 December 2026; Opus's rules of 28 December)

Classes of the samples of Astra's parser draft, from three things: the table of table.py (the released checker's and the patched
checker's answers), the expectation (the draft's own: the JavaScript parser's status of 14 December and the refused_ names; where
the draft gives none, the book's expectation that the eight agents of the book reading wrote in RESULT.json), and the revision.

Rules:
- right: the patched checker answers the expectation (unchanged samples).
- right with #: a revised sample (the raw sign changed to #) that the patched checker answers as its expectation.
- right for today's book, out of date from 231: an old text with asterisks that the released checker answers as its expectation
  (the book of today says asterisks; the author's order of 28 December makes these texts out of date from kernel 231).
- differs: the answer is not the expectation (with the sentence of the book, where the book gave one).
- no verdict: the book decides nothing about the text (expect none).
- by reader: refused_raw_long; its expectation is what the released checker answers for its revised text (the order's rule: the
  reader of 230 says what the text with # is); the patched checker is then compared with that.

Prints the counts and writes OUT.tsv with the class, the expectation used and its source, the two answers and the sentence.
"""
import csv
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DRAFT = os.path.join(HERE, "parser_stream_samples.pending.json")


def main(argv):
    if len(argv) < 3:
        print("usage: classify.py TABLE.tsv OUT.tsv RESULT.json...")
        return 2
    table_path, out_path, result_paths = argv[0], argv[1], argv[2:]
    draft = json.load(io.open(DRAFT, encoding="utf-8"))
    changed = set(draft["revision"]["changed"])
    book = {}
    for path in result_paths:
        for item in json.load(io.open(path, encoding="utf-8")):
            book[item["name"]] = item
    rows = list(csv.DictReader(io.open(table_path, encoding="utf-8", newline=""), delimiter="\t"))
    out_rows, counts, differs = [], {}, []
    released_on_revised = {r["name"]: r["released"] for r in rows}
    for row in rows:
        name = row["name"]
        old = name.startswith("old_")
        base = name[4:] if old else name
        released, patched = row["released"], row["patched"]
        draft_expect = row["expectation"]
        expect, source, sentence, where = draft_expect, "draft", "", ""
        item = book.get(base, {})
        book_expect = item.get("expect", "none")
        sentence, where = item.get("sentence", ""), item.get("where", "")
        if book_expect in ("accepted", "refused"):
            if draft_expect in ("accepted", "refused") and draft_expect != book_expect:
                conflict = "DRAFT-VS-BOOK"
            else:
                conflict = ""
            expect, source = book_expect, "book"
        else:
            conflict = ""
        if base == "refused_raw_long" and not old:
            expect, source = released_on_revised.get(name, "none"), "reader-230 on the # text"
        if expect in ("none", "by-reader") or expect not in ("accepted", "refused"):
            cls = "no verdict"
        elif old:
            cls = ("right for today's book, out of date from 231" if released == expect
                   else "differs (today's book)")
        elif base in changed or base == "refused_raw_long":
            cls = "right with #" if patched == expect else "differs (with #)"
        else:
            cls = "right" if patched == expect else "differs"
        counts[cls] = counts.get(cls, 0) + 1
        if cls.startswith("differs"):
            differs.append((name, expect, released, patched, sentence, where))
        fence = "FENCE-CHANGE" if released != patched else ""
        out_rows.append([name, cls, expect, source, draft_expect, book_expect, released, patched, fence, conflict, sentence, where])
    header = ["name", "class", "expectation", "expectation_source", "draft_expect", "book_expect", "released", "patched",
              "reader_change", "conflict", "sentence", "where"]
    with io.open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\t".join(header) + "\n")
        for r in out_rows:
            handle.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n")
    print("rows %d -> %s" % (len(out_rows), out_path))
    for cls, n in sorted(counts.items()):
        print("%-55s %d" % (cls, n))
    for name, expect, released, patched, sentence, where in differs:
        print("DIFFERS %s: expects %s, released %s, patched %s | %s (%s)" % (name, expect, released, patched, sentence[:120], where))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

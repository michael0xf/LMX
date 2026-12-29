#!/usr/bin/env python3
"""table.py CASES_DIR RELEASED_OUT PATCHED_OUT TSV   (haiku, 28 December 2026)

Builds the table of the samples of Astra's parser draft: for each sample (the 149 of the converted copy, then the 9 old texts),
the answer of the released checker and of the patched one, the expectation the draft gives, and the flags that a human decides on.
It decides nothing about the right/differs/out-of-date class: that needs the sentence of the book, which the catalogue (finder)
gives; the flags only say where to look.

The expectation the draft gives: the JavaScript parser's status of 14 December (syntax.results, the record of that parser):
parsed -> accepted, invalid -> refused, partial and unsupported -> none; and a name that begins with `refused_` -> refused.
"""
import io
import json
import os
import re
import sys

HEAD = re.compile(r"^### (\d+) (-?\d+)$")
HERE = os.path.dirname(os.path.abspath(__file__))
DRAFT = os.path.join(HERE, "parser_stream_samples.pending.json")
CODE = {0: "accepted", 2: "refused", 1: "unchecked"}


def parse(path):
    answers, current = {}, None
    for line in io.open(path, encoding="utf-8", errors="replace").read().splitlines():
        line = line.rstrip("\r")
        head = HEAD.match(line)
        if head:
            current = int(head.group(1))
            answers[current] = {"code": int(head.group(2)), "diag": []}
        elif current is not None and line.strip():
            answers[current]["diag"].append(line.strip())
    return answers


def first_diag(answer):
    if answer is None:
        return "no answer"
    return answer["diag"][0] if answer["diag"] else ""


def main(argv):
    if len(argv) != 4:
        print("usage: table.py CASES_DIR RELEASED_OUT PATCHED_OUT TSV")
        return 2
    cases, released_out, patched_out, tsv = argv
    names = [n for n in io.open(os.path.join(cases, "list.txt"), encoding="utf-8").read().split("\n") if n]
    released = parse(released_out)
    patched = parse(patched_out)
    draft = json.load(io.open(DRAFT, encoding="utf-8"))
    js = {r["source"]: r["status"] for r in draft["syntax"]["results"]}
    rows = ["name\tjs14\tname_intent\texpectation\treleased\treleased_first\tpatched\tpatched_first\tflags"]
    counts = {}
    for index, name in enumerate(names, start=1):
        base = name[4:] if name.startswith("old_") else name
        status = js.get(base, "none")
        intent = "refused" if base.startswith("refused_") else "-"
        expect = {"parsed": "accepted", "invalid": "refused"}.get(status, "none")
        if intent == "refused":
            expect = "refused"
        rel = released.get(index)
        pat = patched.get(index)
        rel_c = CODE.get(rel["code"], str(rel["code"])) if rel else "no answer"
        pat_c = CODE.get(pat["code"], str(pat["code"])) if pat else "no answer"
        flags = []
        if rel_c != pat_c:
            flags.append("FENCE-CHANGE")
        if expect != "none" and pat_c != expect:
            flags.append("PATCHED-VS-EXPECT")
        if expect != "none" and rel_c != expect:
            flags.append("RELEASED-VS-EXPECT")
        if name.startswith("old_"):
            flags.append("OLD-TEXT")
        elif base in ("raw", "raw_stars", "raw_at_end", "refused_raw_open", "refused_raw_text",
                      "refused_raw_long", "zero_raw", "comment_raw", "comment_raw_empty"):
            flags.append("REVISED-TEXT")
        if rel is None or pat is None:
            flags.append("MISSING-ANSWER")
        key = (rel_c, pat_c, expect)
        counts[key] = counts.get(key, 0) + 1
        rows.append("\t".join([name, status, intent, expect, rel_c, first_diag(rel), pat_c, first_diag(pat),
                              ",".join(flags) or "-"]))
    io.open(tsv, "w", encoding="utf-8", newline="\n").write("\n".join(rows) + "\n")
    print("rows %d -> %s" % (len(names), tsv))
    for key, value in sorted(counts.items()):
        print("released %-9s patched %-9s expect %-9s : %d" % (key[0], key[1], key[2], value))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

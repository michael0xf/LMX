"""The expectation of a graph row from the canonical BEFORE print of its program and the values the norm gives
before the run: each rule names a line of the print, the line that replaces it and which occurrence (1-based,
among the equal lines) is meant.

    python mk_expected.py BEFORE_LOG OUT_EXPECTED RULES.json

RULES.json: [["old line", "new line", 1], ...]. The BEFORE block is read from the interpreter's log of any run of
the same program (the print does not depend on the kernel's behaviour).
"""
import io
import json
import sys


def main():
    data = open(sys.argv[1], "rb").read().replace(b"\r", b"")
    begin = b"GRAPH-BEFORE-BEGIN\n"
    end = b"GRAPH-BEFORE-END\n"
    first = data.find(begin)
    last = data.find(end)
    if first < 0 or last < 0 or last < first:
        raise SystemExit("no BEFORE block")
    lines = data[first + len(begin):last].decode("utf-8").split("\n")
    rules = json.load(io.open(sys.argv[3], encoding="utf-8"))
    for old, new, occurrence in rules:
        hits = [i for i, line in enumerate(lines) if line == old]
        if len(hits) < occurrence:
            raise SystemExit("the line is found %d times: %r" % (len(hits), old))
        if lines[hits[occurrence - 1]] != old or (occurrence > 1 and old == new):
            raise SystemExit("a rule that changes nothing twice")
        lines[hits[occurrence - 1]] = new
    text = "\n".join(lines)
    with io.open(sys.argv[2], "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("expected written: %d lines, %d rules" % (len(lines), len(rules)))


if __name__ == "__main__":
    main()

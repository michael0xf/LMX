"""The expectation files of the seven d5 rows from the canonical BEFORE prints of their first run and the values the
norm gives (rules per row: the line of the print, the line that replaces it, which occurrence among equal lines).

    python mk_rows_expected.py ROWS_DIR TESTS_DIR RULES.json

RULES.json maps the row name to [[old, new, occurrence], ...]. A row with no rule keeps its print (a refusal before
any effect).
"""
import io
import json
import os
import sys


def block(path):
    data = open(path, "rb").read().replace(b"\r", b"")
    begin, end = b"GRAPH-BEFORE-BEGIN\n", b"GRAPH-BEFORE-END\n"
    first, last = data.find(begin), data.find(end)
    if first < 0 or last < 0 or last < first:
        raise SystemExit("no BEFORE block in " + path)
    return data[first + len(begin):last].decode("utf-8")


def main():
    rows, tests, rules_path = sys.argv[1], sys.argv[2], sys.argv[3]
    rules = json.load(io.open(rules_path, encoding="utf-8"))
    for name, rows_rules in sorted(rules.items()):
        lines = block(os.path.join(rows, name, "interp.log")).split("\n")
        changed = 0
        for old, new, occurrence in rows_rules:
            hits = [i for i, line in enumerate(lines) if line == old]
            if len(hits) < occurrence:
                raise SystemExit("%s: the line is found %d times: %r" % (name, len(hits), old))
            lines[hits[occurrence - 1]] = new
            changed += 1
        with io.open(os.path.join(tests, name + ".expected"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write("\n".join(lines))
        print("%s: %d lines, %d lines by the norm" % (name, len(lines), changed))


if __name__ == "__main__":
    main()

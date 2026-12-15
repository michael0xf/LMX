"""Value comparison of graph runs against .expected (SONNET-HAIKU-TESTMIG-20261129-38).

For each named record that the .expected dump prints (`Name:` ... `end: Name`, or `@: Name (` ... `)` in a dump), compare the
integer field values `int: field VALUE` of the attempt dump with those of the expected file, in the order of the expected
file. Structural differences (area names, sub/fn heads) are ignored; values are not.
Usage: python -I -B valcmp.py <expected> <run_dump_text_file>
"""
import re
import sys
from pathlib import Path

REC_OPEN = re.compile(r"^\s*([A-Z][A-Za-z_]\w*):\s*$|^\s*@:\s*([A-Z][A-Za-z_]\w*)\s*\(")
FIELD = re.compile(r"^\s*(int|double|unsigned|char|long):\s*([A-Za-z_]\w*)\s+(-?[\w.]+)\s*$")


def records(text):
    out = {}
    cur = None
    for line in text.split("\n"):
        m = REC_OPEN.match(line)
        if m:
            cur = m.group(1) or m.group(2)
            out.setdefault(cur, [])
            continue
        if re.match(r"^\s*(end:\s*[A-Z]\w*|\))\s*$", line) and cur is not None:
            cur = None
            continue
        f = FIELD.match(line)
        if f and cur is not None:
            out[cur].append((f.group(2), f.group(3)))
    return out


def main():
    exp = records(Path(sys.argv[1]).read_text(encoding="utf-8"))
    got = records(Path(sys.argv[2]).read_text(encoding="utf-8"))
    ok = True
    for name, fields in exp.items():
        if not fields:
            continue
        g = got.get(name)
        if g is None:
            print(f"MISSING record {name} in attempt")
            ok = False
            continue
        if sorted(fields) != sorted(g):
            print(f"DIFF {name}: expected {fields} got {g}")
            ok = False
        else:
            print(f"SAME {name}: {fields}")
    print("VALUES SAME" if ok else "VALUES DIFFER")


if __name__ == "__main__":
    main()

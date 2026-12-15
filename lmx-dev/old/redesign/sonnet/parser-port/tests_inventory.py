r"""Which of the old parsers' test sources the author's parser set (tests/parser/current) does not hold (design/stage-2-parser/PARSER-LEVELS.md,
the tests section). A development script. For each source file of the old suites it tells whether tests/parser/current holds a file of the
same bytes (after line-ending normalisation), a file of the same name with other bytes, or nothing; the missing ones are written as a TSV.

usage: python -I -B tests_inventory.py LMX_ROOT OLD_WORKED_ROOT OUT_TSV
"""
import collections
import hashlib
import json
import pathlib
import sys


def digest(path):
    data = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def main():
    lmx = pathlib.Path(sys.argv[1])
    old = pathlib.Path(sys.argv[2])
    out = pathlib.Path(sys.argv[3])
    current = lmx / "tests/parser/current"
    held = collections.defaultdict(list)
    names = collections.defaultdict(list)
    for path in current.rglob("*"):
        if path.is_file():
            held[digest(path)].append(path)
            names[path.name].append(path)
    records = json.loads((current / "expectations.json").read_text(encoding="utf-8"))
    recorded = {record["path"].split("/")[-1] for record in records if "path" in record}
    sources = []
    suites = {
        "old/tests/*.lmx": sorted((old / "tests").glob("*.lmx")),
        "old/tests/p0_tree_contract": sorted((old / "tests/p0_tree_contract").glob("*")),
        "old/tests/fixtures": sorted((old / "tests/fixtures").glob("*")),
        "old/tests/*.lm2": sorted((old / "tests").glob("*.lm2")),
        "old/tests/old": sorted((old / "tests/old").glob("*")),
        "lmx/imported": sorted(p for p in (lmx / "tests/parser/imported").rglob("*") if p.is_file()),
        "lmx/history": sorted(p for p in (lmx / "tests/parser/history").rglob("*") if p.is_file()),
    }
    rows = []
    summary = collections.Counter()
    for suite, paths in suites.items():
        for path in paths:
            if not path.is_file():
                continue
            hit = held.get(digest(path))
            if hit:
                state = "same bytes"
            elif path.name in names:
                state = "same name, other bytes"
            else:
                state = "missing"
            summary[(suite, state)] += 1
            rows.append((suite, str(path.relative_to(old if suite.startswith("old") else lmx)).replace("\\", "/"), state,
                         "recorded" if path.name in recorded else ""))
    out.write_text("suite\tpath\tstate\tin expectations.json\n" + "\n".join("\t".join(row) for row in rows) + "\n", encoding="utf-8", newline="\n")
    for key in sorted(summary):
        print(f"{summary[key]:5d}  {key[0]:34s} {key[1]}")


main()

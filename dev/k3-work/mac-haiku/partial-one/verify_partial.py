#!/usr/bin/env python3
"""verify_partial.py: checks the change of partial_one.py against the committed (HEAD) texts, and writes changes.tsv from that comparison.

For each file of html/ and docs/spec that has a partial( call in HEAD: the text of the working tree must have the same length; the only
characters that differ must be the two round brackets of each `one` argument of HEAD (replaced by square brackets), and nothing else;
the files must still parse as JSON where they are JSON. Prints the counts. Writes changes.tsv (file, line, before, after) beside itself.
Run from the root of the checkout, after partial_one.py --write:
    python3 -B dev/k3-work/mac-haiku/partial-one/verify_partial.py
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from partial_one import one_brackets  # noqa: E402  (the same classification as the change)


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout


def main():
    listed = git("grep", "-lI", "partial(", "HEAD", "--", "html", "docs/spec", ":!html/search-index").decode("utf-8").split("\n")
    files = [line.split(":", 1)[1] for line in listed if line]
    root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())
    problems, rows, changed_files, changed_chars, unchanged = [], [], 0, 0, 0
    for f in files:
        head = git("show", f"HEAD:{f}").decode("utf-8")
        with open(root / f, encoding="utf-8", newline="") as h:
            work = h.read()
        if len(head) != len(work):
            problems.append(f"{f}: length differs ({len(head)} -> {len(work)})")
            continue
        brackets = one_brackets(head)
        expected = set()
        for a, b in brackets:
            expected.add(a)
            expected.add(b)
        differ = [i for i in range(len(head)) if head[i] != work[i]]
        if not differ:
            unchanged += 1
            continue
        if set(differ) != expected:
            extra = sorted(set(differ) - expected)[:3]
            missing = sorted(expected - set(differ))[:3]
            problems.append(f"{f}: differences are not exactly the one brackets (extra {extra}, missing {missing})")
            continue
        for i in differ:
            if not ((head[i] == "(" and work[i] == "[") or (head[i] == ")" and work[i] == "]")):
                problems.append(f"{f}: at {i} {head[i]!r} became {work[i]!r}")
                break
        changed_files += 1
        changed_chars += len(differ)
        for a, b in brackets:
            line = head.count("\n", 0, a) + 1
            rows.append((f, line, head[a:b + 1], work[a:b + 1]))
        if f.endswith(".json"):
            try:
                json.loads(work)
            except ValueError as error:
                problems.append(f"{f}: JSON does not parse: {error}")
    with open(HERE / "changes.tsv", "w", encoding="utf-8") as out:
        out.write("file\tline\tbefore\tafter\n")
        for row in rows:
            out.write("\t".join(str(c) for c in row) + "\n")
    print(f"files with a partial( call in HEAD: {len(files)}; changed: {changed_files}; unchanged: {unchanged}")
    print(f"places: {len(rows)}; characters changed: {changed_chars} (two per place: {2 * len(rows) == changed_chars})")
    print(f"changes.tsv: {len(rows)} rows")
    for p in problems:
        print("PROBLEM", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

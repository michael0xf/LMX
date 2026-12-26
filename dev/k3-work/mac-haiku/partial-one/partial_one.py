#!/usr/bin/env python3
"""partial_one.py: the round brackets of the one expression that partial receives in advance become square brackets.

    partial(F, (5))          -> partial(F, [5])
    partial(F, prefix := (5)) -> partial(F, prefix := [5])

Only the calls of kind `one` change (the same classification as dev/k3-work/texts/html-review/partial_places.py): the last argument of
partial is one expression in round brackets. Not changed: `()` (empty), `(2 3)` (several), anything else. Per call, the pair of round
brackets of that argument is found by balance; nothing else in the file is touched; line endings are kept (the files are read and written
without translating them). A second run finds nothing to change.

Usage, from the root of the checkout:
    python3 -B dev/k3-work/mac-haiku/partial-one/partial_one.py                  # counts only, writes nothing
    python3 -B dev/k3-work/mac-haiku/partial-one/partial_one.py --write          # changes the files of html/ and docs/spec, logs changes.tsv
    python3 -B dev/k3-work/mac-haiku/partial-one/partial_one.py --write FILE...  # only these files (paths from the root)
"""
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

O, C = "([{", ")]}"
SIGN = set("+ - * / % ** = != < > <= >= && || := & | ^ << >>".split())
PARTIAL = re.compile(r"(?<![\w.])partial\(")


def close(t, i):
    """The index of the bracket that closes the one at i, within 600 characters; -1 when there is none."""
    d = 0
    for k in range(i, min(len(t), i + 600)):
        if t[k] in O:
            d += 1
        elif t[k] in C:
            d -= 1
            if d == 0:
                return k
    return -1


def parts(s):
    """The parts of an argument list: separated by spaces, commas, semicolons and line ends outside brackets."""
    out, d, b = [], 0, ""
    for c in s:
        if c in O:
            d += 1
        elif c in C:
            d -= 1
        if d == 0 and c in " ,;\n\t":
            if b:
                out.append(b)
            b = ""
        else:
            b += c
    if b:
        out.append(b)
    return out


def kind_of(x):
    if x[0] == "(" and x[-1] == ")" and close(x, 0) == len(x) - 1:
        q = parts(x[1:-1])
        if not q:
            return "empty"
        if len(q) == 1 or (len(q) % 2 == 1 and all(z in SIGN for z in q[1::2])):
            return "one"
        return "several"
    if x[0] == "[":
        return "square"
    return "other"


def calls(text):
    """Every partial( call of the text: (kind, start of its argument, its argument), as partial_places.py finds them."""
    found = []
    for m in PARTIAL.finditer(text):
        e = close(text, m.end() - 1)
        if e < 0:
            continue
        inner = text[m.end():e]
        w = parts(inner)
        if len(w) < 2:
            continue
        x = w[-1]
        found.append((kind_of(x), m.end() + inner.rfind(x), x))
    return found


def one_brackets(text):
    """The two positions (open, close) of every round pair that is the argument of a call of kind one."""
    return [(a, a + len(x) - 1) for kind, a, x in calls(text) if kind == "one"]


def tracked_files(root):
    listed = subprocess.run(["git", "grep", "-lI", "partial(", "--", "html", "docs/spec", ":!html/search-index"],
                            capture_output=True, text=True, cwd=root).stdout.split("\n")
    return [f for f in listed if f]


def main(argv):
    write = "--write" in argv
    names = [a for a in argv if not a.startswith("--")]
    root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())
    files = names or tracked_files(root)
    here = Path(__file__).resolve().parent
    kinds = Counter()
    per_file = Counter()
    log = []
    failures = []
    for f in files:
        path = root / f
        with open(path, encoding="utf-8", newline="") as h:
            text = h.read()
        for kind, a, x in calls(text):
            kinds[kind] += 1
        brackets = one_brackets(text)
        if not brackets:
            continue
        per_file[f] = len(brackets)
        chars = list(text)
        for a, b in brackets:
            if chars[a] != "(" or chars[b] != ")":
                failures.append(f"{f}: not a round pair at {a}")
                break
            line = text.count("\n", 0, a) + 1
            before = text[a:b + 1]
            chars[a], chars[b] = "[", "]"
            log.append((f, line, before, "[" + before[1:-1] + "]"))
        else:
            new = "".join(chars)
            if one_brackets(new):
                failures.append(f"{f}: a one is left after the change")
            elif write:
                with open(path, "w", encoding="utf-8", newline="") as h:
                    h.write(new)
                if f.endswith(".json"):
                    try:
                        json.loads(new)
                    except ValueError as error:
                        failures.append(f"{f}: JSON no longer parses: {error}")
    print("calls by kind before the run (all files named):", dict(kinds))
    print(f"one: {sum(per_file.values())} in {len(per_file)} files")
    if write and log:
        with open(here / "changes.tsv", "w", encoding="utf-8") as out:
            out.write("file\tline\tbefore\tafter\n")
            for row in log:
                out.write("\t".join(str(c) for c in row) + "\n")
        print(f"changed: {len(log)} places in {len(per_file)} files; log: {here / 'changes.tsv'}")
    for failure in failures:
        print("FAILED", failure, file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

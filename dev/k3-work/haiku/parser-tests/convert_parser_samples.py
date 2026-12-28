#!/usr/bin/env python3
"""convert_parser_samples.py (haiku, 28 December 2026). The samples of tests/parser that carry the old raw-comment sign of asterisks
become the sign of `#` (the author's order, grammar 2.7). Only the 15 .lmx samples that have a line beginning with three or more
asterisks at column zero are copied into this folder under their paths and converted there; the repository is not changed.

Pass 1: apply_fence.py (haiku's script in dev/k3-work/haiku/fence) converts the pure fences of 3..80 signs and the star words longer
than the fence inside them (dry run first, then --apply on the copies).
Pass 2: the lines that still begin with a run of asterisks at column zero are converted sign for sign: a pure line of 81 or more
asterisks (too long: not a fence), a fence followed by text (`*** title`), a run followed by a `#` (`*****# comment`). Each such
line keeps its length in signs: 81 asterisks become 81 hashes.

Run from the repository root: python -I -B dev/k3-work/haiku/parser-tests/convert_parser_samples.py [--apply]
Without --apply it only reports.
"""
import io
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))
FENCE_SCRIPT = os.path.join(ROOT, "dev", "k3-work", "haiku", "fence", "apply_fence.py")

SAMPLES = [
    "tests/parser/current/blank_08b_blank_inside_raw_comment.lmx",
    "tests/parser/current/parts_constructs.lmx",
    "tests/parser/current/parts_unterminated_fence.lmx",
    "tests/parser/current/quotes_raw_n3.lmx",
    "tests/parser/current/quotes_raw_n4.lmx",
    "tests/parser/current/quotes_raw_n80.lmx",
    "tests/parser/imported/01-old-worked/tests/disabled_raw_comment.lmx",
    "tests/parser/imported/01-old-worked/tests/invalid_disabled_raw_comment_fence_too_long.lmx",
    "tests/parser/imported/01-old-worked/tests/invalid_disabled_raw_comment_hash.lmx",
    "tests/parser/imported/01-old-worked/tests/invalid_raw_comment_fence_too_long.lmx",
    "tests/parser/imported/01-old-worked/tests/invalid_raw_comment_hash.lmx",
    "tests/parser/imported/01-old-worked/tests/invalid_raw_comment_trailing_text.lmx",
    "tests/parser/imported/01-old-worked/tests/invalid_raw_comment_unclosed.lmx",
    "tests/parser/imported/01-old-worked/tests/raw_comment.lmx",
    "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_star_fence.lmx",
]

LEADING = re.compile(r"^\*{3,}")


def main(argv):
    apply = "--apply" in argv
    copies = []
    for rel in SAMPLES:
        src = os.path.join(ROOT, rel.replace("/", os.sep))
        dst = os.path.join(HERE, rel.replace("/", os.sep))
        if not os.path.exists(src):
            print("MISSING", rel)
            return 2
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if not os.path.exists(dst):
            with io.open(src, "rb") as f:
                data = f.read()
            with io.open(dst, "wb") as f:
                f.write(data)
        copies.append(dst)
    # pass 1: haiku's fence script on the copies (dry run first)
    cmd = [sys.executable, "-I", "-B", FENCE_SCRIPT] + (["--apply"] if apply else []) + copies
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout[-2400:])
    if r.stderr.strip():
        print(r.stderr[-800:])
    if r.returncode != 0:
        print("apply_fence.py exit", r.returncode)
        return r.returncode
    # pass 2: lines that still begin with asterisks at column zero
    left = 0
    for dst in copies:
        with io.open(dst, encoding="utf-8", newline="") as f:
            lines = f.read().split("\n")
        changed = 0
        for i, line in enumerate(lines):
            m = LEADING.match(line)
            if m:
                n = len(m.group(0))
                lines[i] = "#" * n + line[n:]
                changed += 1
        if changed:
            print("pass 2: %s: %d line(s) with a leading run of asterisks %s" % (os.path.relpath(dst, HERE), changed,
                  "written" if apply else "(dry run)"))
            if apply:
                with io.open(dst, "w", encoding="utf-8", newline="") as f:
                    f.write("\n".join(lines))
        with io.open(dst, encoding="utf-8", newline="") as f:
            left += sum(1 for line in f.read().split("\n") if LEADING.match(line))
    print("asterisk lines left at column zero in the copies: %d" % left)
    return 0 if left == 0 or not apply else 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

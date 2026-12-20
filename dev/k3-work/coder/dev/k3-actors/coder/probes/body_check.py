"""A head with no body under it (a probe of the text, seconds): a line `name:` at some depth whose next line that is no comment and no
blank line is a head at the same depth or shallower, or a fence. Such a group declares DATA and no method; such a METHOD ends
without a result where its caller waits for one («LMX: method finished without a result», generation 1 on 20 December 11:12: a
stray `reach:` under the new `from:` of the seam). A head followed by a shallower head is a group with fields only: not named.
A head followed by a head of the SAME depth is the case: the first has no field and no code of its own.

Usage: python body_check.py <file.lm2> [<file.lm2> ...]
"""
from __future__ import annotations

from pathlib import Path
import re
import sys

HEAD = re.compile(r"^( +)([A-Za-z_][A-Za-z_0-9\\]*):$")
CONTROL = {"if", "else", "while", "until", "return"}


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__.split("\n")[0])
        return 2
    found = 0
    for name in sys.argv[1:]:
        lines = Path(name).read_text(encoding="utf-8", errors="replace").split("\n")
        for number, line in enumerate(lines):
            head = HEAD.match(line)
            if not head or head.group(2) in CONTROL:
                continue
            depth = len(head.group(1))
            at = number + 1
            while at < len(lines) and (lines[at].strip() == "" or lines[at].lstrip().startswith("#")):
                at += 1
            if at >= len(lines):
                continue
            following = lines[at]
            if re.match(r"^ *-{3,}\s*$", following):
                print("%s:%d: a head with nothing under it before a fence: %s" % (name, number + 1, head.group(2)))
                found += 1
                continue
            next_head = HEAD.match(following)
            if next_head and len(next_head.group(1)) == depth and next_head.group(2) not in CONTROL:
                print("%s:%d: a head followed by a head of the same depth, nothing of its own: %s then %s" % (
                    name, number + 1, head.group(2), next_head.group(2)))
                found += 1
    print("heads with nothing of their own: %d" % found)
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())

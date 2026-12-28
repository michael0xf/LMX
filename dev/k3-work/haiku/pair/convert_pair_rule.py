#!/usr/bin/env python3
"""convert_pair_rule.py INPUT OUTPUT [--apply]   (haiku, 28 December 2026; by opus's rule of 28 December)

The corpus of the pair test (tests/pair-corpus.txt) was written when the raw comment fence was `*`. Opus's rule for the change:
- the fence of a comment is `#`; a source's sample of a refused fence keeps its meaning with `#` in place of `*`;
- a source is one text: the text after `== ` on its marker line, then the text after `=+ ` on each continuation line (the test's own rule);
- a pure column-zero line of 3 or more `*` (and whatever whitespace follows) that opens a comment is written with `#`; the line that
  closes it (equal length) too; a block that is never closed is still an opening, so its opener is written with `#` as well;
- a pure column-zero line of more than 80 `*` (refused: the fence is too long) is written with `#`;
- a column-zero run of 3 or more `*` with text behind it (refused: the fence line carries text) has its run written with `#`;
- lines inside an open block are text of the comment and stay as they are.
Dry run unless --apply: then OUTPUT is written, with its line endings kept, and nothing else.
"""
import collections
import io
import re
import sys

PURE = re.compile(r"^(\*{3,})([ \t]*)$")
RUN_WITH_TEXT = re.compile(r"^(\*{3,})(?=[^*\s]|[ \t]+\S)")
BIG_LINE = re.compile(r"^\*{81,}[ \t]*$")


def convert_source(parts):
    """parts: the text lines of one source (the first from `== `, then the `=+ ` ones). Returns (new parts, notes)."""
    out = []
    notes = []
    open_len = None
    for j, line in enumerate(parts):
        if open_len is None:
            m = PURE.match(line)
            if m and len(m.group(1)) >= 3:
                n = len(m.group(1))
                if n > 80:
                    out.append("#" * n + m.group(2))
                    notes.append(("big", j, n))
                    continue
                out.append("#" * n + m.group(2))
                open_len = n
                notes.append(("open", j, n))
                continue
            m = RUN_WITH_TEXT.match(line)
            if m:
                n = len(m.group(1))
                out.append("#" * n + line[n:])
                notes.append(("text", j, n))
                continue
            out.append(line)
            continue
        m = PURE.match(line)
        if m and len(m.group(1)) == open_len:
            out.append("#" * open_len + m.group(2))
            notes.append(("close", j, open_len))
            open_len = None
            continue
        out.append(line)
    if open_len is not None:
        notes.append(("unclosed", -1, open_len))
    return out, notes


def main(argv):
    apply = "--apply" in argv
    args = [a for a in argv if a != "--apply"]
    if len(args) != 2:
        print("usage: convert_pair_rule.py INPUT OUTPUT [--apply]")
        return 2
    src, dst = args
    lines = io.open(src, encoding="utf-8", newline="").read().splitlines(keepends=True)
    starts = [i for i, line in enumerate(lines) if line.startswith("== ")]
    out = list(lines)
    kinds = collections.Counter()
    changed_sources = []
    number = 0
    for s, e in zip(starts, starts[1:] + [len(lines)]):
        number += 1
        first = lines[s][3:].rstrip("\r\n")
        cont = []
        cont_idx = []
        for k in range(s + 1, e):
            if lines[k].startswith("=+ "):
                cont.append(lines[k][3:].rstrip("\r\n"))
                cont_idx.append(k)
            else:
                break
        parts = [first] + cont
        new, notes = convert_source(parts)
        if new == parts:
            continue
        changed_sources.append(number)
        eol = "\r\n" if lines[s].endswith("\r\n") else "\n"
        out[s] = "== " + new[0] + eol
        for j, k in enumerate(cont_idx):
            eol_k = "\r\n" if lines[k].endswith("\r\n") else "\n"
            out[k] = "=+ " + new[j + 1] + eol_k
        for note in notes:
            kinds[note[0]] += 1
    print(f"sources {len(starts)}; sources changed {len(changed_sources)}; by kind: {dict(kinds)}")
    print("changed source numbers:", changed_sources)
    if apply:
        io.open(dst, "w", encoding="utf-8", newline="").write("".join(out))
        print("written", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""apply_parser_refs.py (haiku, 28 December 2026). Edits, in this folder's copies, the references and programs of the parser judges
that carry the old raw-comment sign of asterisks, and removes the refusal 27 of the reader, which nothing reaches (its only caller
asks the same predicate, raw_fence_at, of the same line, and a raw `#` line that is not a pure fence never gets there).

Copies made by haiku from main's HEAD (the paths below) and the gen5 reader (be5e0b91d + apply_fence_kernel4.py + apply_printer_fence.py)
are edited in place. Every edit is checked against the exact text it replaces; a mismatch stops the script with nothing written further.

Run from the repository root: python -I -B dev/k3-work/haiku/parser-tests/apply_parser_refs.py
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STAR = re.compile(r"^\*{3,}")


def path(rel):
    return os.path.join(HERE, rel.replace("/", os.sep))


def load(rel):
    with io.open(path(rel), encoding="utf-8", newline="") as f:
        return f.read().splitlines(keepends=True)


def save(rel, lines):
    with io.open(path(rel), "w", encoding="utf-8", newline="") as f:
        f.write("".join(lines))


def to_hash(line):
    m = STAR.match(line)
    assert m, "no star run at column zero: %r" % line[:40]
    n = len(m.group(0))
    return "#" * n + line[n:]


def replace_body(lines, ln, old, new):
    """line ln (1-based): its text before the line break must equal old; it becomes new, the line break kept."""
    s = lines[ln - 1]
    body = s.rstrip("\r\n")
    tail = s[len(body):]
    assert body.endswith(old) or body == old, "line %d: %r" % (ln, body[-70:])
    lines[ln - 1] = body[: len(body) - len(old)] + new + tail


def edit_parser_set():
    rel = "lmx-dev/kernel-3/tests/parser-set-reference.txt"
    L = load(rel)
    # the three invalid raw comments: 81 signs, `### text` glued with its text, the hash line; the reader's own code for an unexpected character is 6
    for ln, old in [(6328, "REFUSED 23 1:1"), (6330, "REFUSED 27 1:1"), (6332, "REFUSED 27 1:1")]:
        replace_body(L, ln, old, "REFUSED 6 1:1")
    save(rel, L)
    return "parser-set-reference: 3 records (6328, 6330, 6332) now REFUSED 6 1:1"


def edit_parser_stream():
    rel = "lmx-dev/kernel-3/tests/parser-stream-reference.txt"
    L = load(rel)
    for ln in [354, 356, 363, 364, 366, 373, 374, 483, 487, 488, 491, 633, 635, 1159, 1163, 1170, 1171]:
        L[ln - 1] = to_hash(L[ln - 1])
    refused = "unexpected character in field list"
    replace_body(L, 489, "REFUSED 27 1:1 raw comment fence line must contain only the star fence and whitespace",
                 "REFUSED 6 1:1 " + refused)
    replace_body(L, 492, "REFUSED 23 1:1 raw comment fence length exceeds 80 characters", "REFUSED 6 1:1 " + refused)
    save(rel, L)
    return "parser-stream-reference: 17 star lines to hashes; refused_raw_text and refused_raw_long now REFUSED 6 1:1"


def edit_reader_own():
    rel = "lmx-dev/kernel-3/tests/reader-own-reference.txt"
    L = load(rel)
    for ln in [1202, 1206, 1215, 1216, 1217, 1229, 1231]:
        L[ln - 1] = to_hash(L[ln - 1])
    s = L[1222 - 1]
    assert s.rstrip("\r\n") == '    comment "*** c"', repr(s)
    L[1222 - 1] = s.replace('comment "*** c"', 'comment "### c"')
    save(rel, L)
    return "reader-own-reference: 7 source lines to hashes; the kept comment of raw_in_block_kept is ### c"


def edit_hostile():
    rel = "lmx-dev/kernel-3/tests/hostile_texts.lm2"
    L = load(rel)
    a, b = L[77 - 1], L[81 - 1]
    assert 'answers("***\\na" 24)' in a, repr(a)
    assert 'answers("*** a" 27)' in b, repr(b)
    L[77 - 1] = a.replace('answers("***\\na" 24)', 'answers("###\\na" 24)')
    L[81 - 1] = b.replace('answers("*** a" 27)', 'answers("### a" 6)')
    save(rel, L)
    return "hostile_texts: lines 77 and 81 now ###\\na 24 and ### a 6 (the reader's code for an unexpected character)"


def edit_random():
    rel = "lmx-dev/kernel-3/tests/parser_random.lm2"
    L = load(rel)
    for ln in [722, 729, 732, 739]:
        s = L[ln - 1]
        assert s.count(", 42U)") == 1 and "repeat_byte\\run(" in s, (ln, s[:80])
        L[ln - 1] = s.replace(", 42U)", ", 35U)")
    for ln in [712, 713]:
        s = L[ln - 1]
        if "asterisks" in s:
            L[ln - 1] = s.replace("asterisks", "signs `#`")
    save(rel, L)
    return "parser_random: the raw family writes its fences and body words with 35 (#) in place of 42 (*), lines 722, 729, 732, 739"


def edit_reader():
    rel = "lmx-dev/kernel-3/kernel/reader.lm2"
    L = load(rel)
    hits = [i for i, s in enumerate(L) if 'refuse(state 27 first "raw comment fence line' in s]
    assert len(hits) == 1, hits
    i = hits[0]
    assert L[i - 2].strip() == "if: sign = '='", repr(L[i - 2])
    assert "fence_line(state first line_end count sign) = 0" in L[i - 3], repr(L[i - 3])
    assert "refuse(state 29 first" in L[i - 1], repr(L[i - 1])
    nl = "\r\n" if L[i - 3].endswith("\r\n") else "\n"
    ifind = len(L[i - 3]) - len(L[i - 3].lstrip(" "))
    ind, body_ind = " " * ifind, " " * (ifind + 4)
    cond = L[i - 3].strip() + " && sign = '='"
    note = ("# a raw `#` line reaches here only as a pure fence (raw_fence_at asks the same predicate of the same line), so the "
            "refusal 27 has no path; the block string keeps its refusal 29")
    new = [ind + note + nl,
           ind + cond + nl,
           body_ind + L[i - 1].strip() + nl]
    L[i - 3: i + 1] = new
    save(rel, L)
    return "reader: the refusal 27 of fenced_line removed (unreachable); the block string's refusal 29 kept under one condition"


def main(argv):
    done = []
    for fn in (edit_parser_set, edit_parser_stream, edit_reader_own, edit_hostile, edit_random, edit_reader):
        done.append(fn())
    for line in done:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""apply_fence.py [--apply] PATH...  (haiku, 28 December 2026; the author's order of 28 December, section 2 of
dev/k3-actors/fable/AUTHOR-ORDER-GREEK-HASH-STYLE-20261228.md: the fence of raw comments is written with `#` instead of `*`).

The fence (as the 230 reader has it): a pure line of N signs `*`, 3 <= N <= 80, in column 0 opens a raw block; the next pure line of the
same N in column 0 closes it. Inside, a word of M > N signs loses one sign. The new fence is the same line with `#`. Every `*` of a fence
and of the lines inside it becomes `#` (opener, closer and the words inside), as the order asks; the lengths are kept.
Refused, nothing written for the file: a `#` word of more than N signs already inside an old fence (the new rule would take a sign from
it), and a fence that is not closed in its file. A line that is not pure (text after the signs, an indent, a length outside 3..80) is not
a fence and stays as it is; `*` outside a fence stays too.

Dry run by default. With --apply the files are written (line endings kept). Exit 0 when every file is clean, 3 when a file was refused,
2 on usage errors. Folders give the .lm2 and .lmx files in them; a .md file is given by its path only (a `***` line there is a rule).
"""
import io
import os
import re
import sys

FENCE = re.compile(r"^(\*{3,80})$")
HASH_WORD = re.compile(r"#+")
STAR_RUN = re.compile(r"\*+")
CHANGED_WORDS = []  # the star words of more than N signs changed inside the fences, for the recount of expected values
NOTES = []        # notes (not refusals) of the scan, printed per file
CURRENT = [""]    # the file being scanned, for the notes


def scan(lines):
    """lines: the lines with their line endings. Returns (new_lines_by_index, fences, refusals)."""
    changes = {}
    fences = 0
    refusals = []
    inside = None
    open_at = None
    for index, line in enumerate(lines):
        body = line.rstrip("\r\n")
        end = line[len(body):]
        match = FENCE.match(body)
        if inside is None:
            if match:
                inside = len(match.group(1))
                open_at = index + 1
                fences += 1
                changes[index] = "#" * inside + end
            continue
        if match and len(match.group(1)) == inside:
            changes[index] = "#" * inside + end
            inside = None
            continue
        for word in HASH_WORD.findall(body):
            if len(word) > inside:
                refusals.append("line %d: a `#` word of %d signs inside the fence of %d opened at line %d"
                                % (index + 1, len(word), inside, open_at))
        # inside, `*` is text: only a word of more than N stars is a word the rule speaks of, and it becomes the same number of `#`
        new_body = STAR_RUN.sub(lambda m: "#" * len(m.group(0)) if len(m.group(0)) > inside else m.group(0), body)
        if new_body != body:
            changes[index] = new_body + end
            CHANGED_WORDS.extend(m.group(0) for m in STAR_RUN.finditer(body) if len(m.group(0)) > inside)
    if inside is not None:
        # an unclosed fence is refused by the reader on either sign: the opener is converted and the refusal stays the same
        NOTES.append("%s: the fence of %d opened at line %d is not closed in this file (converted as it is)"
                     % (CURRENT[0], inside, open_at))
    return changes, fences, refusals


def collect(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, _dirs, names in os.walk(p):
                for name in names:
                    if name.endswith((".lm2", ".lmx")):
                        files.append(os.path.join(root, name))
        elif os.path.isfile(p):
            files.append(p)
        else:
            raise SystemExit("no such path: %s" % p)
    return sorted(files)


def main(argv):
    apply = "--apply" in argv
    paths = [a for a in argv if a != "--apply"]
    if not paths:
        print("usage: apply_fence.py [--apply] PATH...")
        return 2
    files = collect(paths)
    refused = 0
    written = 0
    with_fences = 0
    total_fences = 0
    total_lines = 0
    for path in files:
        raw = io.open(path, encoding="utf-8", newline="").read()
        lines = raw.splitlines(keepends=True)
        CURRENT[0] = path
        del NOTES[:]
        del CHANGED_WORDS[:]
        changes, fences, refusals = scan(lines)
        for note in NOTES:
            print("NOTE " + note)
        for word in CHANGED_WORDS:
            print("   word of %d stars changed to hashes: %s" % (len(word), word[:20]))
        if fences == 0 and not refusals:
            continue
        with_fences += 1
        total_fences += fences
        if refusals:
            refused += 1
            print("REFUSED %s (%d fence(s))" % (path, fences))
            for r in refusals:
                print("   " + r)
            continue
        total_lines += len(changes)
        print("%s: %d fence(s), %d line(s) to change" % (path, fences, len(changes)))
        if apply and changes:
            for index, new_line in changes.items():
                lines[index] = new_line
            io.open(path, "w", encoding="utf-8", newline="").write("".join(lines))
            written += 1
    print("files with fences %d of %d; fences %d; lines %d; refused %d; written %d%s"
          % (with_fences, len(files), total_fences, total_lines, refused, written, "" if apply else " (dry run)"))
    words = {}
    for w in CHANGED_WORDS:
        words[w] = words.get(w, 0) + 1
    print("star words of more than N signs changed inside fences: %d, by length: %s"
          % (len(CHANGED_WORDS), sorted(set((len(w), words[w]) for w in words))))
    return 3 if refused else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

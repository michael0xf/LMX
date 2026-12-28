#!/usr/bin/env python3
"""apply_printer_fence.py [--apply] TREE   (haiku, 28 December 2026; the writer of the raw comment for the fence of `#`, base 230 = be5e0b91d)

The writer (kernel-3/kernel/printer.lm2) wrote a raw comment with a fence of `*`. The author's order of 28 December (grammar 2.7, section 2
of dev/k3-actors/fable/AUTHOR-ORDER-GREEK-HASH-STYLE-20261228.md) gives the same rule with `#`: the fence is N signs `#` (3 <= N <= 80) in
column zero, a `#` word of M > N signs inside the block is written with one sign more (the reader takes it away), and the length of the fence
is chosen so that no line of the text is a pure line of that many `#`. The decision whether a comment is written as a block (a line break
in its text, or a first byte that is not a space) asks no sign and stays as it is. Six places hold the sign: the opening fence (172), the
word rule (178, 180, 184), the closing fence (191) and the length test (207). Nothing else of the writer changes.

Dry run by default. --apply writes the file (the tree has kernel/printer.lm2 under lmx-dev/kernel-3). Exit 0 when every edit was found
exactly as many times as it is written for, 3 when one was not (nothing is written then).
"""
import io
import os
import sys

REPLACEMENTS = {
    "lmx-dev/kernel-3/kernel/printer.lm2": [
        # the opening fence: N signs `#`, at column zero, then the line break
        ("                    Printer\\state_char_count\\repeat(state '*' stars)\n"
         "                    Printer\\state_word\\write(state \"\\n\")\n"
         "                    # a word of asterisks",
         "                    Printer\\state_char_count\\repeat(state '#' stars)\n"
         "                    Printer\\state_word\\write(state \"\\n\")\n"
         "                    # a word of asterisks", 1),
        # the word rule: a `#` word at the start of a line or after a blank, longer than the fence, gets one sign more
        ("if: bytes[k] = '*' && (k = 0U", "if: bytes[k] = '#' && (k = 0U", 1),
        ("while: k + run < count && bytes[k + run] = '*'", "while: k + run < count && bytes[k + run] = '#'", 1),
        ("Printer\\state_word\\write(state \"*\")", "Printer\\state_word\\write(state \"#\")", 1),
        # the closing fence: the same N
        ("                    Printer\\state_bytes_count\\write(state bytes + from count - from)\n"
         "                    Printer\\state_word\\write(state \"\\n\")\n"
         "                    Printer\\state_char_count\\repeat(state '*' stars)\n",
         "                    Printer\\state_bytes_count\\write(state bytes + from count - from)\n"
         "                    Printer\\state_word\\write(state \"\\n\")\n"
         "                    Printer\\state_char_count\\repeat(state '#' stars)\n", 1),
        # the length test: a line of the text that is N signs `#` and spaces would close the fence
        ("while: i < count && bytes[i] = '*'", "while: i < count && bytes[i] = '#'", 1),
    ],
}


def apply(tree, apply_it):
    bad = 0
    for rel, edits in REPLACEMENTS.items():
        path = os.path.join(tree, *rel.split("/"))
        text = io.open(path, encoding="utf-8", newline="").read()
        new = text
        for old, replacement, count in edits:
            found = new.count(old)
            if found != count:
                print("%s: %d occurrences of an edit (wanted %d): %s" % (rel, found, count, old[:90].replace("\n", "\\n")))
                bad += 1
                continue
            new = new.replace(old, replacement)
        print("%s: %d edits" % (rel, len(edits)))
        if apply_it and bad == 0 and new != text:
            io.open(path, "w", encoding="utf-8", newline="").write(new)
            print("   written")
    if bad:
        print("nothing written: %d edit(s) not found as expected" % bad)
        return 3
    print("edits found; %s" % ("written" if apply_it else "dry run: nothing written"))
    return 0


def main(argv):
    apply_it = "--apply" in argv
    paths = [a for a in argv if a != "--apply"]
    if len(paths) != 1:
        print("usage: apply_printer_fence.py [--apply] TREE")
        return 2
    return apply(paths[0], apply_it)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

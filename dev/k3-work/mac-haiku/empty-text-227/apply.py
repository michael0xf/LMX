#!/usr/bin/env python3
# apply.py (mac-haiku, 27 December 2026), v2: the mend for 227 of the default of an input whose body is empty (opus's letters, 27 December).
# The Array writer (walk.lm2 array_local) opens the default block of an input with `if: unless_given != 0 && ...`. What the block holds is what
# the writers below write into it: the elements, the copy of a source, the characters of a text (`if: chars_text != 0 && chars_count != 0U`),
# and the zero filling of a fixed extent (`if: elements = 0U && count != 0U && structure_base = 0`). v1 (apply_v1.py) tested only the text:
# it dropped the block of `buf :[4]char ""`, whose body is the filling, so the filling ran also when the caller gave the text. v2 asks each
# question once: `fill_wanted` is the filling's question (the filling's own `if:` uses it), `default_body` is the body's question (the block's
# `if:` uses it).
# No base hash is asked: on 227 about fifteen shares lie one over another in walk.lm2, so a pinned sum would refuse there. What guards the
# laying instead:
#   1. each old text occurs exactly once in walk.lm2 (the place is one place);
#   2. nothing is written unless every edit passes: all are checked first, then the text is written once;
#   3. a second laying is refused: an edit whose old text is gone while its new text is in place means the mend is already laid.
#   python3 -B apply.py KERNEL_FOLDER        (the folder that holds walk.lm2: a copy, not the pristine folder)
import pathlib
import sys

EDITS = [
    ("the default block opens when a body writer writes into it (array_local, the block at walk.lm2 9623)",
     "                if: unless_given != 0 && (elements != 0U || source_cell != 0 || chars_text != 0)\n",
     "                # what the default's block holds is what the writers below write into it: the elements, the copy of a source, the\n"
     "                # characters of a text (chars_count != 0U), or the zero filling of a fixed extent; the filling's question is asked once, here\n"
     "                fill_wanted :int (cast: (int) (elements = 0U && count != 0U && structure_base = 0))\n"
     "                default_body :int (cast: (int) (elements != 0U || source_cell != 0 || (chars_text != 0 && chars_count != 0U) || fill_wanted != 0))\n"
     "                if: unless_given != 0 && default_body != 0\n"),
    ("the zero filling asks its question through fill_wanted (walk.lm2 9629)",
     "                if: elements = 0U && count != 0U && structure_base = 0\n",
     "                if: fill_wanted != 0\n"),
]


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 -B apply.py KERNEL_FOLDER")
    path = pathlib.Path(sys.argv[1]) / "walk.lm2"
    if not path.is_file():
        sys.exit(f"refused: {path} is not a file; nothing written")
    text = path.read_bytes().decode("utf-8")
    # 1 and 3: every check against the text as it is now, before anything is changed
    for label, old, new in EDITS:
        found, laid = text.count(old), text.count(new)
        if found == 0 and laid >= 1:
            sys.exit(f"refused: {label}: the mend is already laid (its new text is in place); nothing written")
        if found != 1:
            sys.exit(f"refused: {label}: the old text occurs {found} times, not once; nothing written")
    # 2: all found, so the edits are made on the text in memory and the file is written once
    for label, old, new in EDITS:
        text = text.replace(old, new, 1)
    path.write_bytes(text.encode("utf-8"))
    print(f"applied {len(EDITS)} of {len(EDITS)} blocks")


if __name__ == "__main__":
    main()

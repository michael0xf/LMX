#!/usr/bin/env python3
# make_mail_admit_state.py (haiku, 23 December 2026, for fifth): tests/mail_admit.lm2 with the first-turn state of its entry ends. The original is read
# from a commit (the base of the root-turns tree, 8289933db); the change is two insertions and nothing else: a module MailAdmitEndsState outside
# immutable: with one place turns, and in the entry MailAdmit\ends three lines before its body: the second turn of the root answers 0 at once, and the
# first turn sets the place and then does what it did (the question, and the sys.endturn() of the asked method).
# Usage: make_mail_admit_state.py <original file> <output file>
import io
import sys

src = io.open(sys.argv[1], encoding="utf-8", newline="").read()
lines = src.split("\n")
i = lines.index("MailAdmit:")
state = [
    "# the state of the first turn of the entry ends (haiku, 23 December 2026, for fifth's slice 2): the first turn asks the question and is ended by",
    "# the sys.endturn() of the asked method, as before; the next turn of the root begins at the entry and answers 0 at once, because the place is set.",
    "# The module is outside immutable:, so that the entry may write its place.",
    "MailAdmitEndsState:",
    "    turns :int 0",
]
lines[i:i] = state
j = lines.index("    ends:")
lines[j + 1:j + 1] = [
    "        if: MailAdmitEndsState\\turns != 0",
    "            return: 0",
    "        MailAdmitEndsState\\turns := 1",
]
io.open(sys.argv[2], "w", encoding="utf-8", newline="").write("\n".join(lines))
print("written " + sys.argv[2])

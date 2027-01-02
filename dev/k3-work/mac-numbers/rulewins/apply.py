"""A rule wins over «not written yet» (opus, 2 January, after rowwords found one case).

The walk keeps the first refusal it meets. A try of a TYPE (109 calls of `type` in the walk, about 60 of them going on after a failure)
can leave a note «not written» (15) that nothing asked for; a later refusal by a rule was then dropped, and the program was told the
note's words with 15. Some places forget such a note one by one; the mend is where notes are taken: a rule replaces a kept note, and a
note marks itself as no rule.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over the 234 tree)
"""

import pathlib
import sys

walk = pathlib.Path(sys.argv[1]) / "lmx-dev" / "kernel-3" / "kernel" / "walk.lm2"
text = walk.read_text()


def one(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


one("                    state\\form := form\n                    state\\form_sentence := sentence\n",
    "                    state\\form := form\n                    state\\form_sentence := sentence\n                    state\\ruled := 0\n")
one("            refuse:\n                if: state\\form = 0\n                    state\\form := words\n",
    "            refuse:\n                if: state\\form = 0 || state\\ruled = 0\n                    state\\form := words\n")
walk.write_text(text)
print("a refusal by a rule replaces a kept note of a form not written")

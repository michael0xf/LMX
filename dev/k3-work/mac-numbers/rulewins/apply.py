"""A rule wins over «not written yet» (opus, 2 January, after rowwords found one case).

The walk keeps the first refusal it meets. A try of a TYPE (109 calls of `type` in the walk, about 60 of them going on after a failure)
can leave a note «not written» (15) that nothing asked for; a later refusal by a rule was then dropped, and the program was told the
note's words with 15. Some places forget such a note one by one; the mend is where notes are taken: a rule replaces a kept note, and a
note marks itself as no rule.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over the 234 tree)
"""

import pathlib
import re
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

# a try that saves the kept refusal and puts it back puts back all four of its fields: a rule may now replace a note inside the try, and
# a note put back as its words alone would be told with 11
FIELDS = (("form_sentence", ":@char"), ("form_name", ":@KernelLmx"), ("ruled", ":int"))
lines = text.split("\n")
heads = [i for i, l in enumerate(lines) if re.match(r"^            [A-Za-z_0-9]+:$", l)] + [len(lines)]
completed = []
for at in range(len(heads) - 2, -1, -1):
    body = range(heads[at], heads[at + 1])
    saves = [(i, m) for i in body for m in [re.match(r"^(\s*)(\w+)_form :@char state\\form$", lines[i])] if m]
    for i, m in reversed(saves):
        pad, stem = m.group(1), m.group(2)
        restores = [j for j in body if lines[j].strip() == "state\\form := %s_form" % stem]
        assert restores, (lines[heads[at]].strip(), stem)
        have = {f for f, _ in FIELDS if any(lines[j].strip().startswith("state\\%s := %s_" % (f, stem)) for j in body)}
        missing = [(f, t) for f, t in FIELDS if f not in have]
        if not missing:
            continue
        for j in reversed(restores):
            lines[j + 1:j + 1] = [lines[j][:len(lines[j]) - len(lines[j].lstrip())] + "state\\%s := %s_%s" % (f, stem, f) for f, _ in missing]
        lines[i + 1:i + 1] = [pad + "%s_%s %s state\\%s" % (stem, f, t, f) for f, t in missing]
        completed.append((lines[heads[at]].strip(), stem, [f for f, _ in missing]))
text = "\n".join(lines)
assert len(completed) == 6, completed
for c in completed:
    print("  completed", *c)

# where a note was forgotten before a refusal by a rule, the forgetting is not needed any more (only the name of the place stays); before
# a note it still is, a note never replaces a note
forgot = re.compile(r"( +)if: state\\ruled = 0\n\1    state\\form := 0\n\1    state\\form_sentence := 0\n\1    state\\wanted := (.+)\n"
                    r"(\1return: Walk\\state_rule_to_int\\refuse)")
text, removed = forgot.subn(lambda m: m.group(1) + "state\\wanted := " + m.group(2) + "\n" + m.group(3), text)
assert removed == 3, removed
walk.write_text(text)
print("a refusal by a rule replaces a kept note of a form not written")

# the rows that asked 15 and answer 11 with the rule now, each judged by the book: docs/spec/ARRAY_STORAGE.en.md «Where the table has no row
# for the two element TYPES, the assignment is refused at translation»
table = pathlib.Path(sys.argv[1]) / "tools" / "lmx_dev" / "acceptance_cases.tsv"
if table.exists():
    rows = table.read_text().split("\n")
    judged = {"admit_c4_bad_flat": ("refused:15", "refused:11 the conversion table has no route from the TYPE of the value to the TYPE of the place")}
    renewed = 0
    for i, row in enumerate(rows):
        cells = row.split("\t")
        if len(cells) >= 4 and cells[0] in judged and cells[3] == judged[cells[0]][0]:
            cells[3] = judged[cells[0]][1]
            rows[i] = "\t".join(cells)
            renewed += 1
    table.write_text("\n".join(rows))
    print("rows renewed", renewed)

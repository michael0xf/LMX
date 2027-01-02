"""An index that needs an unwritten extent is refused by a rule: 11, not «not written yet» 15 (opus, 2 January).

The book: with several unknown extents no factorization is chosen (ARRAY_STORAGE.en.md, admission step 4), so the index cannot be
computed; the words already say what to write instead. Three places of the walk said them as a form not yet written. The two rows of the
table that asked them with 15 are renewed.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over the 234 tree)
"""

import pathlib
import sys

root = pathlib.Path(sys.argv[1])
walk = root / "lmx-dev" / "kernel-3" / "kernel" / "walk.lm2"
text = walk.read_text()
old = 'Walk\\state_form_to_int\\note(state "square" "An index of this Array needs an extent that its TYPE does not write'
assert text.count(old) == 3, text.count(old)
walk.write_text(text.replace(old, 'Walk\\state_rule_to_int\\refuse(state "An index of this Array needs an extent that its TYPE does not write'))

table = root / "tools" / "lmx_dev" / "acceptance_cases.tsv"
if table.exists():
    rows = table.read_bytes()
    asked = b"refused:15 An index of this Array needs an extent"
    count = rows.count(asked)
    table.write_bytes(rows.replace(asked, b"refused:11 An index of this Array needs an extent"))
    print("rows renewed", count)
print("an index of an unwritten extent is refused by a rule, 11")

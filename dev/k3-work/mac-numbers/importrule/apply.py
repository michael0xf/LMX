"""An `import:` with no source is refused by a rule: 11, not «not written yet» 15 (opus, 2 January; found on dm234).

sourcecount noted the refusal into the list of what is not written, the only one the check of imports was given. The check now gets the
list of rules too. The other refusals of `import` (a source that is nowhere, a word without `@`) stay as they were, with 15.
`copy` and `merge` refuse through the walk and the interpreter, not through unit.lm2, and say 11 already.

    python3 apply.py <tree>          (over a tree that has sourcecount, such as base234/234dm)
"""

import pathlib
import sys

unit = pathlib.Path(sys.argv[1]) / "lmx-dev" / "kernel-3" / "kernel" / "unit.lm2"
text = unit.read_text()


def one(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


one("        arena_node_to_int_import:\n            arena :@KernelArena\n            refused :@@KernelLmx\n",
    "        arena_node_to_int_import:\n            arena :@KernelArena\n            refused :@@KernelLmx\n            ruled :@@KernelLmx\n")
one("before_imports :size_t length(state\\unwritten)\n",
    "before_imports :size_t length(state\\unwritten)\n                        before_ruled :size_t length(state\\refused)\n")
one("Unit\\arena_node_to_int_import\\checked(arena @(state\\unwritten) top) != 0",
    "Unit\\arena_node_to_int_import\\checked(arena @(state\\unwritten) @(state\\refused) top) != 0")
one("if: outcome = 0 && length(state\\unwritten) != before_imports\n",
    "if: outcome = 0 && (length(state\\unwritten) != before_imports || length(state\\refused) != before_ruled)\n")
one("note(arena refused empty_rule node)", "note(arena ruled empty_rule node)")
one("Unit\\arena_node_to_int_import\\checked(arena refused child) != 0", "Unit\\arena_node_to_int_import\\checked(arena refused ruled child) != 0")
unit.write_text(text)
print("an import with no source is refused by a rule, 11")

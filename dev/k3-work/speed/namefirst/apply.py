# speed, 26 December: Interpreter state_name_to_ref_ref written_above asks a cell's NAME before its kind (both are pure; a kind is dear and
# missed the memo on a scan of a whole level, and in the docs check the search never finds anything). apply.py [KERNEL_FOLDER]
import sys

p = (sys.argv[1] if len(sys.argv) > 1 else "lmx-dev/kernel-3/kernel") + "/interpreter.lm2"
s = open(p, encoding="utf-8", newline="").read()
old = "if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\declaration && Names\\arena_slot\\lookup(arena cells + at) = name"
new = "if: Names\\arena_slot\\lookup(arena cells + at) = name && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\declaration"
assert s.count(old) == 1, s.count(old)
open(p, "w", encoding="utf-8", newline="").write(s.replace(old, new))
print("ok")

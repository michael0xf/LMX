# speed, 26 December: Builder root_from does not type again the blocks of the cells that stood before `from`: the first pass of this same
# run has typed them, and typing walks every ancestor of each typed block (is_method, strchr). apply.py [KERNEL_FOLDER]
import sys

p = (sys.argv[1] if len(sys.argv) > 1 else "lmx-dev/kernel-3/kernel") + "/builder.lm2"
s = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
old = "                        if: failed = 0" + nl + "                            failed := Builder\\arena_level_index_to_int\\typed(arena at declared_at)" + nl
new = "                        if: failed = 0 && old = 0" + nl + "                            failed := Builder\\arena_level_index_to_int\\typed(arena at declared_at)" + nl
assert s.count(old) == 1, s.count(old)
open(p, "w", encoding="utf-8", newline="").write(s.replace(old, new))
print("ok")

# speed, 26 December: after a call of C through a door the lists of the methods are not thrown away but compared with the graph before
# their next use (Interpreter state_heads_to_int aged in place of dropped). apply.py [KERNEL_FOLDER]: two lines of native_rows.lm2.
import sys

p = (sys.argv[1] if len(sys.argv) > 1 else "lmx-dev/kernel-3/kernel") + "/native_rows.lm2"
s = open(p, encoding="utf-8", newline="").read()
old = "Interpreter\\state_heads_to_int\\dropped(state)"
assert s.count(old) == 2, s.count(old)
open(p, "w", encoding="utf-8", newline="").write(s.replace(old, "Interpreter\\state_heads_to_int\\aged(state)"))
print("ok")

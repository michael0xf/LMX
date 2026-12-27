# PROBE, not a share: `continued` does not go under the old cells at all. The upper bound of what a list of waiting cells can give. probe.py KERNEL_FOLDER
import sys
p = sys.argv[1] + "/builder.lm2"; s = open(p, encoding="utf-8", newline="").read()
a = "if: Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena) && (cast: (@) name) != slot@"
assert s.count(a) == 1
s = s.replace(a, a + " && (built = 0 || count != 1U)")
open(p, "w", encoding="utf-8", newline="").write(s)
print("ok")

# every `mixed = word * K; hashed = mixed ^ (mixed >> 15) ^ (mixed >> 31)` of the address table gets a locality-keeping hash: the mixed group above, the place in
# the group below. hash.py IN_C OUT_C GROUP_BITS SKIP_BITS SLOT_BITS
import re, sys
s = open(sys.argv[1]).read()
g, k, j = map(int, sys.argv[3:6])
pat = re.compile(r"(\w+) = \(?(\w+) \* \(?2654435761U?\)?\)?;")
top = "static inline size_t hx(size_t w) { size_t m = (w >> %d) * 2654435761U; m = m ^ (m >> 15U) ^ (m >> 31U); return (m << %d) | ((w >> %d) & %du); }\n" % (g, j, k, (1 << j) - 1)
found = 0
def fix(m):
    global found
    found += 1
    return "%s = hx(%s);" % (m[1], m[2])
# the two lines after (the xor-shift of `mixed` into the result) become a plain copy
s2 = re.sub(r"\(\(?(\w*mixed\w*) \^ \(\1 >> 15U?\)\)? \^ \(\1 >> 31U?\)\)", r"(\1)", s)
s2 = pat.sub(fix, s2)

open(sys.argv[2], "w").write("#include <stddef.h>\n" + top + s2)
print("places", found, "xor lines", len(re.findall(r"mixed\w* >> 15U", s)))

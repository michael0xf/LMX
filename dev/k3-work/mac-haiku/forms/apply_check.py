# apply_check.py TESTSFOLDER (mac-haiku, 24 December 2026): the one case of interpreter_check.lm2 that pinned the old refusal of sizeof(x) for a
# name of a place (`x :int 5`, sizeof(x) is 4 in C99 6.5.3.4). With the sizeof of expressions and names of places in scope (apply.py), that case gives 4.
# Changes nothing else; the old text must occur exactly once, or nothing is written.
import sys, os
p = os.path.join(sys.argv[1], 'interpreter_check.lm2')
t = open(p, encoding='utf-8', newline='').read()
old = '"x :int 5\\n        return: (cast: (int) sizeof(x))" 0 "a sizeof of what is no system TYPE and no pointer is not interpreted yet" "" 0 0)'
new = '"x :int 5\\n        return: (cast: (int) sizeof(x))" 4 0 "" 0 0)'
assert t.count(old) == 1, t.count(old)
open(p, 'w', encoding='utf-8', newline='').write(t.replace(old, new))
print('interpreter_check.lm2 1')

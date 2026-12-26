# `answer:` to a method whose body is a compound assignment alone (mac, 26 December 2026; FINDS-RULES row 19, LMX_semantics :3198): a frame holding a `+=`, a
# `++` and the like is code, so the member is a method, as with `:=`. apply.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'unit.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '"if else while until return break continue os := throws throw catch L2"'
new = '"if else while until return break continue os := += -= *= /= %= &= |= ^= <<= >>= **= ++ -- var++ var-- ++var --var throws throw catch L2"'
assert s.count(old) == 1, s.count(old)
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('a compound assignment makes a method')

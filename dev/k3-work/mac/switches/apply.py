# The switches of a product stop at an undeclared function of C, and at nothing that only a newer gcc warns of (opus, 27 December 2026): gcc 11 of Ubuntu turns on
# -Wformat-security and, with -O1, -Wunused-result by itself, and -Werror ends the build of a program whose thunk calls snprintf or getcwd. Those two stay warnings;
# every other warning stays an error, because TinyCC 0.9.27 has no narrower form that stops (see README.md). apply.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'recipe.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '-Wimplicit-function-declaration -Werror '
assert s.count(old) == 3, s.count(old)
s = s.replace(old, '-Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result ')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('three rows of switches keep two warnings of gcc as warnings')

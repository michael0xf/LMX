"""`@` of a stored `test:` form is the address of its data in the translator, not a method (mac, for 232; books s1548/03a; html/LMX_semantics.en.md 9.1.5: «A stored
`test:` form remains data»).

By one name the check was already passed over (`holds_own_code`); by a path (`@(Stored\\test)`) the form held code by its reference `@check`, so it was taken for a method and its
body translated as statements. Now the cell that holds the Structure found is asked by `Walk state_cell_check_to_int\\form`, and a check gives its address.

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

p = pathlib.Path(sys.argv[1]) / 'walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                # a Structure that holds methods is a Structure, not one of them: `@` of its name is its address
'''
new = '''                # a stored `test:` check is data and does not run (LMX_semantics 9.1.5): `@` of it, by its name or by a path, is its address
                if: addressed != 0
                    beside :@@ (cast: (@@) found\\parent\\storage)
                    placed :size_t 0U
                    while: placed < length(found\\parent)
                        if: (cast: (@byte) beside[placed]) = (cast: (@byte) found) && Walk\\state_cell_check_to_int\\form(state beside + placed) != 0
                            return: found
                        placed := placed + 1U
                # a Structure that holds methods is a Structure, not one of them: `@` of its name is its address
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))

"""Smoke test for scan_names_atoms.parse_tree (scratch; not part of the deliverable)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import scan_names_atoms as s

BQ = chr(96)
out1 = "\n".join([
    'structure fields=1',
    '  frame head="fn" body=structure fields=2',
    '    atom "main"',
    '    structure fields=3',
    '      frame head="s" body=structure fields=1',
    '        atom ""has ' + BQ + 'tick' + BQ + ' inside""',
    '      frame head="t" body=structure fields=1',
    '        atom ""quote \\" and ' + BQ + 'plus' + BQ + ' here""',
    '      frame head="u" body=structure fields=1',
    '        atom "' + BQ + 'weird name' + BQ + '"',
])
a, h, o, sb = s.parse_tree(out1)
print("out1 atoms:", dict(a))
print("out1 heads:", dict(h))
print("out1 other:", dict(o))
print("out1 str_bq:", len(sb))
assert a == {BQ + "weird name" + BQ: 1}, a
assert h == {} and o == {}, (h, o)
assert len(sb) == 2, sb

out2 = "\n".join([
    'structure fields=1',
    '  frame head="a[' + BQ + '->' + BQ + ']" body=structure fields=1',
    '    atom "3"',
    '  frame head="' + BQ + '+' + BQ + '" body=structure fields=4',
    '    atom "+"',
    '  MIX structure fields=1',
    '    frame head="' + BQ + 'k1' + BQ + '" body=structure fields=1',
    '      atom "5"',
])
a, h, o, sb = s.parse_tree(out2)
print("out2 atoms:", dict(a))
print("out2 heads:", dict(h))
print("out2 other:", dict(o))
assert a == {}, a
assert h == {"`->`": 1, "`+`": 1, "`k1`": 1}, h
assert o == {} and sb == {}, (o, sb)

# a string atom with a backquote, and a truncated atom line (no closing quote) -- both skipped
out3 = "\n".join([
    'structure fields=1',
    '  frame head="x" body=structure fields=2',
    '    atom ""a' + BQ + 'b' + BQ + 'c""',
    '    atom "' + BQ + 'lonely',
])
a, h, o, sb = s.parse_tree(out3)
print("out3 atoms:", dict(a), "heads:", dict(h), "other:", dict(o), "str_bq:", len(sb))
assert a == {} and h == {} and o == {}, (a, h, o)
assert len(sb) == 1, sb

print("kind:", bool(s.NAME_IS_OP.match("+")), bool(s.NAME_IS_OP.match("->")),
      bool(s.NAME_IS_OP.match("weird name")), bool(s.NAME_IS_OP.match("k1")))
assert s.NAME_IS_OP.match("+") and s.NAME_IS_OP.match("->")
assert not s.NAME_IS_OP.match("weird name") and not s.NAME_IS_OP.match("k1")
print("OK")

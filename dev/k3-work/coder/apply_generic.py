"""A method of an automatic TYPE has no one machine entry: a field that holds its address keeps its node (CALL-THROUGH-A-FIELD-20261225.md,
«a method without machine code keeps its node»; fable_pc, 28 December). The unit no longer lists such a method among the entries its fields
take, so `operation :@ @(Percent\\addPercent)` translates. A call through such a field is a slice of its own. Over 229.
Usage: python3 -I apply_generic.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/unit.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                        left_link := (cast: (@@) left_link[1])
                    if: top != 0 && top = program_top && out = 0
                        state\\callee := one
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '''                        left_link := (cast: (@@) left_link[1])
                    # an automatic TYPE gives no one machine entry: the field keeps the node
                    if: out = 0 && one != 0 && (Walk\\state_auto_to_ref_lmx\\kept(state one) != 0 || (one\\parent != 0 && Walk\\state_auto_to_ref_lmx\\kept(state one\\parent) != 0))
                        out := 1
                    if: top != 0 && top = program_top && out = 0
                        state\\callee := one
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied generic')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'generic-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3' / sub_dir).mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('generic rows written')

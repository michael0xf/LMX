"""`p := -8`, `p := 3 - 5` into a place of a pointer TYPE: the C put an integer into a `void*` with no cast (mac-haiku; GCC 14 and clang
refuse it). Only a zero needs none: a negative result of the fold has no magnitude told and is no zero. Usage: python3 -I apply_ptrint.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                    if: wanted\\family != Types\\arena_to_ref_lmx\\pointer(arena) || shown\\magnitude = 0ULL
                        return: 0
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '''                    if: wanted\\family != Types\\arena_to_ref_lmx\\pointer(arena) || (shown\\integer != 0 && shown\\magnitude = 0ULL)
                        return: 0
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
# the interpreter wrote a negative integer into a pointer by its magnitude alone: the sign is C's two's complement
import re
p = tree / 'lmx-dev/kernel-3/kernel/interpreter.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
line = re.compile(r'^( +)address :uintptr_t \(cast: \(uintptr_t\) value\\magnitude\)\n', re.M)
assert len(line.findall(s)) == 3, len(line.findall(s))
s = line.sub(lambda m: m.group(0) + m.group(1) + 'if: value\\negative != 0\n' + m.group(1) + '    address := (cast: (uintptr_t) (0ULL - value\\magnitude))\n', s)
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied ptrint')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'ptrint-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('ptrint rows written')

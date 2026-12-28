"""A silent wrong value of apply_convert (found by mac, 28 December): `filled` converted a library's number (`decimal`, `bigint`, `real`)
by the primitive road and wrote garbage into the input of a made Thread. A library's number is converted by its library only: such a pair of
TYPEs is refused again, and the caller takes its former road. Over apply_convert.py. Usage: python3 -I apply_convfix.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/calls.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                        if: ConversionTable\\arena_type_value_to_int\\pointer(arena Records\\value\\type_of(record) value) = 0 && Calls\\arena_type_answered_value_to_int\\read(arena Records\\value\\type_of(record) record value) = 0
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '''                        primitive :int (cast: (int) (InterpreterNumbers\\arena_type_to_ref_char\\module(arena wanted) = 0 && InterpreterNumbers\\arena_type_to_ref_char\\module(arena Records\\value\\type_of(record)) = 0))
                        if: primitive != 0 && ConversionTable\\arena_type_value_to_int\\pointer(arena Records\\value\\type_of(record) value) = 0 && Calls\\arena_type_answered_value_to_int\\read(arena Records\\value\\type_of(record) record value) = 0
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied convfix')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'convfix-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('convfix rows written')

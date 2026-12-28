"""A result TYPE named by a path (`return: @at\\Parts`; mac-numbers, finds/path-result): the reader gives the path `\\` whose first step is
`@at`, and the word `\\` stood as the TYPE in the native rows, which the translator's own reader refused. Such a path is a pointer to a
Structure of another group: `@void`, as `return: @Parts` is. Over 229. Usage: python3 -I apply_path.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/l1_emit_decl.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                if: printed = 0 || base = 0
                    return: refusal\\refuse(rule\\declaration(), owner\\of(arena current name))
                if: noted != 0
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '''                if: printed = 0 || base = 0
                    return: refusal\\refuse(rule\\declaration(), owner\\of(arena current name))
                # a result whose TYPE is named by a path (`@at\\Parts`): a pointer to a Structure of another group, spelled as `@Parts` is
                if: name != 0 && base@ = '\\\\'
                    base := "void"
                    base_size := 4U
                    if: steps = 0U
                        steps := 1U
                if: noted != 0
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied path')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'path-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3' / sub_dir).mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
lib = tree / 'lmx-dev/libraries/pathpk'
lib.mkdir(parents=True, exist_ok=True)
(lib / 'pathpk.lm2').write_bytes((HERE / 'libraries/pathpk/pathpk.lm2').read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('path rows written')

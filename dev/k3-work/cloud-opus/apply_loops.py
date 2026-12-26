#!/usr/bin/env python3
# apply_loops.py: usage: python3 -I apply_loops.py TREE
# A loop of a Structure selected by sys.translate counts its work and is left once its Thread is asked to stop, as a loop of any program.
# The base: 222 (80b4601155) with ecdcc28c2f, 812b69c59e, apply_spelled.py and apply_bodies.py beside this script. The emitter is taken whole from kernel-3/tests.
import sys, pathlib
TREE = pathlib.Path(sys.argv[1])
KERNEL = TREE / 'lmx-dev/kernel-3/kernel'
texts, breaks = {}, {}
def change(name, old, new):
    if name not in texts:
        b = (KERNEL / name).read_bytes()
        breaks[name] = '\r\n' if b'\r\n' in b else '\n'
        texts[name] = b.decode('utf-8').replace('\r\n', '\n')
    assert texts[name].count(old) == 1, (name, texts[name].count(old), old[:160])
    texts[name] = texts[name].replace(old, new)
change('walk.lm2', r"""                if: Walk\state_to_int\system_method(state) != 0
""", r"""                # sys.translate is told of no system (system_end is 0): the methods of the selected Structure are the program's, and those of the kernel that go with them are the system's
                if: Walk\state_to_int\system_method(state) != 0 && (state\protos = 0 || Unit\state_node_to_int\selected(state state\method) = 0)
""")
# nothing is written unless every text was found
for name, text in texts.items():
    (KERNEL / name).write_bytes(text.replace('\n', breaks[name]).encode('utf-8'))
print('applied', ', '.join(sorted(texts)))
HERE = pathlib.Path(__file__).resolve().parent
TESTS = TREE / 'lmx-dev/kernel-3/tests'
for f in sorted((HERE / 'kernel-3/tests').glob('*.lm2')):
    (TESTS / f.name).write_bytes(f.read_bytes().replace(b'\r\n', b'\n'))
rows = [r for r in (HERE / 'ACCEPTANCE-ROWS.tsv').read_text(encoding='utf-8').splitlines() if r]
p = TREE / 'tools/lmx_dev/acceptance_cases.tsv'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {l.split('\t')[0] for l in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('tests and rows written')

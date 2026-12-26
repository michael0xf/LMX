#!/usr/bin/env python3
# apply_program_graph.py: usage: python3 -I apply_program_graph.py TREE
# The start of a program notes the product's graph in the canonical arena too, where Calls\product_graph\root looks for it: without it a Thread of a graph read from a text falls (thread_of_read_graph, exit 139 on 223).
# The base: 223 (b194e2387); it needs none of the other scripts.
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
change('stub.lm2', r"""                arena\program_graph := root
""", r"""                arena\program_graph := root
                # the kernel's entries ask the canonical arena, which every Thread knows (Calls\product_graph\root)
                if: canonical != 0
                    canonical\program_graph := root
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

"""A Thread made by `sys.thread` starts with a copy of its maker's `sys.operators` as it stands at the making, and nothing is shared afterwards (fable_pc,
28 December; LMX_semantics 15.5, 15.8.1; the guide :1712 of the conversion table: a child actor inherits the table and sets its own). The Array of the records
is copied by the one map of the graph's copy, so a record's method is the child's copy where the method was copied. Over apply_operatorstore.py and mac's
copy-frames (its one-pass copy of a made Thread). Usage: python3 -I apply_operatorcopy.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/graph_transfer.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                    (of_thread\\lexical)@ := 1
                    result := (cast: (@KernelLmx) context_value\\copy(context, (cast: (@byte) graph) 0))
                    if: result = 0 || GraphTransfer\\env\\pointers(context) != 0
'''
new = '''                    (of_thread\\lexical)@ := 1
                    result := (cast: (@KernelLmx) context_value\\copy(context, (cast: (@byte) graph) 0))
                    # its maker's registered operators, as they stand at the making, by the same map
                    maker_roots :@KernelRootFields (cast: (@KernelRootFields) source\\root\\storage)
                    if: result != 0 && maker_roots\\operators != 0 && (maker_roots\\operators)@ != 0
                        table :@KernelLmx (cast: (@KernelLmx) context_value\\copy(context, (cast: (@byte) (maker_roots\\operators)@) 0))
                        made_roots :@KernelRootFields (cast: (@KernelRootFields) destination\\root\\storage)
                        if: table = 0 || made_roots\\operators = 0
                            result := 0
                        else:
                            (made_roots\\operators)@ := table
                    if: result = 0 || GraphTransfer\\env\\pointers(context) != 0
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied operator copy')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'operatorcopy-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
    print('operator copy rows written')

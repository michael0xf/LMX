"""`parent(S)` where the program does not import the kernel's layout: its TYPE is the kernel's header pointer, as `type(x)`
already takes it, not a name that only the layout declares.

Usage: python3 -I apply_parent.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                if: held = 0
                    return: Walk\\state_form_to_int\\note(state "call_parent" "A call whose lexical parent is needed here is not written yet.")
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '''                if: held = 0
                    held := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
''')
# `parent(@(A\Item))`: the address is read out of a storage of bare pointers and is written as the header's, as `length` of a frame is
old = '''                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && (length_bare != 0 || Printer\\arena_place\\field(arena operands) = Printer\\field\\frame || Walk\\state_local_to_ref_lmx\\pointed(state operands) != 0 || Walk\\state_element_to_int\\structure(state operands) != 0)))
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, old + '''                    if: Walk\\lmx_text_to_int\\among(name "parent") != 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena operands) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena operands) "@") != 0
                        frame_operand := 1
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied parent')
# the rows: the two book programs (the semantics of sys.changeParent and the query of a parent), which need no layout
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'parent-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1][len('../programs/'):]
    (tree / 'lmx-dev/kernel-3/programs').mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3/programs' / f).write_bytes((HERE / 'kernel-3/programs' / f).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('parent rows written')

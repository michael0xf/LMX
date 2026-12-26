#!/usr/bin/env python3
# A path that ends at a Structure of data is no value, as its single name is none (LMX_semantics 6.2.1): `x :@ Ops\Path` and `@Ops\Path` (which is `(@Ops)\Path`) became the address of
# the Structure's C function and the program crashed. usage: python3 -I apply_pathvalue.py TREE (over kernel 222 and apply_untyped.py)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
def sub(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80])
    s=s.replace(old,new)
# the older version of this script asked the question where the path is typed, before the count of the fields of a Structure assigned whole (opus): it goes
older="""                # a path that ends at a Structure of data is no value, as its single name is none; its address is written `@(A\\B)` (`@A\\B` is `(@A)\\B`, the Structure itself)
                if: outcome = 0 && out\\container != 0 && state\\flat != 0 && Walk\\state_holder_to_int\\declared_data(state out\\container) != 0
                    outcome := Walk\\state_rule_to_int\\refuse(state "a named block that has no value stands where a value is due; for the address of a Structure write @(path)")
                    out\\container := 0
"""
if older in s:
    sub(older,'')
if 'declared_data:' not in s:
    sub("""            holds_data:
                cells :@@ (cast: (@@) holder\\storage)
""","""            declared_data:
                # every cell declares a field: no statement, so no method
                declared_cells :@@ (cast: (@@) holder\\storage)
                declared_at :size_t 0U
                fields_found :int 0
                while: declared_at < length(holder)
                    declared_kind :int Printer\\arena_place\\field(state\\arena declared_cells + declared_at)
                    if: declared_kind = Printer\\field\\record || declared_kind = Printer\\field\\declaration
                        fields_found := 1
                    else:
                        if: declared_kind != Printer\\field\\comment && declared_kind != Printer\\field\\skip && declared_kind != Printer\\field\\mark && declared_kind != Printer\\field\\string_mark && declared_kind != Printer\\field\\disabled_mark
                            return: 0
                    declared_at := declared_at + 1U
                return: fields_found
            holds_data:
                cells :@@ (cast: (@@) holder\\storage)
""")
# a path that would be written as the address of a C function and names a Structure of data is refused where it is written (`@A\\B` is `(@A)\\B`, the Structure itself; its address is `@(A\\B)`)
if 'graph_cell\\method_ref) != 0' not in s:
    mark="""                    if: graph_outcome = 0 && graph_cell\\method_ref != 0 && graph_cell\\method_hidden != 0 && Walk\\state_slot_to_int_handed\\on(state slot) = 0
"""
    sub(mark,"""                    if: graph_outcome = 0 && graph_cell\\method_ref != 0 && Walk\\state_holder_to_int\\declared_data(state graph_cell\\method_ref) != 0
                        return: Walk\\state_rule_to_int\\refuse(state "a named block that has no value stands where a value is due; for the address of a Structure write @(path)")
"""+mark)
p.write_bytes(s.replace('\n',nl).encode('utf-8'))
print('applied pathvalue')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'pathvalue-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f=r.split('\t')[1]
    (TESTS/f).write_bytes((HERE/'kernel-3/tests'/f).read_bytes().replace(b'\r\n',b'\n'))
p=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
have={l.split('\t')[0] for l in lines}
lines+=[r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('pathvalue rows written')

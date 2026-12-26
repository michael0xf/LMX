#!/usr/bin/env python3
# An untyped address (`@`, `lmx`, an element of `@@`) says nothing of its Model: nothing certainly lacks, it is taken, as C takes a void pointer; refused only where the TYPE told
# lacks what the Model asks (opus, 26 December). usage: python3 -I apply_untyped.py TREE (over kernel 222)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old='''                offered :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state shown\\type 0)
                if: offered != model && (offered = 0 || Walk\\state_layout_to_int\\lacks(state model offered) != 0)
                    return: 0
'''
assert s.count(old)==1,s.count(old)
new='''                offered :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state shown\\type 0)
                if: offered = 0 && shown\\type != 0
                    # an untyped address (`@`, `lmx`, an element of `@@`) says nothing of its Model: nothing certainly lacks, it is taken, as C takes a void pointer
                    if: shown\\type = Types\\arena_to_ref_lmx\\pointer(arena) || shown\\type = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || shown\\type = Walk\\state_head_to_ref_lmx\\pointed(state Names\\arena_bytes_count\\intern(arena "@KernelLmx" 10U))
                        return: 1
                    # the Structure a pointer TYPE names, one that holds code too: its places are compared as any other's
                    if: Walk\\arena_type_to_int\\pointer(arena shown\\type) != 0
                        pointee :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena shown\\type)
                        if: pointee != 0 && Walk\\arena_type_to_int\\structure(arena pointee) != 0
                            offered := (cast: (@KernelLmx) (((cast: (@KernelTypeFields) pointee\\storage))\\target)@)
                if: offered != model && (offered = 0 || Walk\\state_layout_to_int\\lacks(state model offered) != 0)
                    return: 0
'''
s=s.replace(old,new)
p.write_bytes(s.replace('\n',nl).encode('utf-8'))
print('applied untyped')

# the program and its row
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'untyped-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f=r.split('\t')[1]
    (TESTS/f).write_bytes((HERE/'kernel-3/tests'/f).read_bytes().replace(b'\r\n',b'\n'))
p=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
have={l.split('\t')[0] for l in lines}
lines+=[r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('untyped row written')

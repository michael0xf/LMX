#!/usr/bin/env python3
# `@[]Model` keeps its pointer, as `@[]int` does: the input is a pointer to the caller's Array, `@xs` is taken and `xs` refused by the conversion table.
# usage: python3 -I apply_modelarray.py TREE
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old='''                        if: fields\\family = Types\\arena_to_ref_lmx\\characters(arena)
                            return: target
                return: read
'''
assert s.count(old)==1,s.count(old)
new='''                        if: fields\\family = Types\\arena_to_ref_lmx\\characters(arena)
                            element :@KernelLmx (cast: (@KernelLmx) (fields\\target)@)
                            if: element != 0 && Walk\\arena_type_to_int\\structure(arena element) != 0
                                return: read
                            return: target
                return: read
'''
p.write_bytes(s.replace(old,new).replace('\n',nl).encode('utf-8'))
print('applied modelarray')
# the interpreter: a path through a pointer to an Array of Structures goes as through the Array itself
p=K/'interpreter.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old='''                    if: found = 0 || found@ = 0 || Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of((cast: (@byte) found@))) = 0
                        return: -1
'''
assert s.count(old)==1,s.count(old)
new='''                    if: found = 0 || found@ = 0 || Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of((cast: (@byte) found@))) = 0
                        return: -1
                    # `xs :@[]Model`: the pointer to the Array is read as the Array is, by the path of its elements
                    pointed_at :@KernelTypeFields (cast: (@KernelTypeFields) (Records\\value\\type_of((cast: (@byte) found@)))\\storage)
                    over :@KernelLmx (cast: (@KernelLmx) (pointed_at\\target)@)
                    if: over != 0 && Walk\\arena_type_to_int\\array(arena over) != 0
                        under :@KernelTypeFields (cast: (@KernelTypeFields) over\\storage)
                        item :@KernelLmx (cast: (@KernelLmx) (under\\target)@)
                        if: item != 0 && Walk\\arena_type_to_int\\structure(arena item) != 0
                            return: -1
'''
p.write_bytes(s.replace(old,new).replace('\n',nl).encode('utf-8'))
print('applied modelarray interpreter')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'modelarray-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f=r.split('\t')[1]
    (TESTS/f).write_bytes((HERE/'kernel-3/tests'/f).read_bytes().replace(b'\r\n',b'\n'))
q=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=q.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
have={l.split('\t')[0] for l in lines}
lines+=[r for r in rows if r.split('\t')[0] not in have]
q.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('modelarray rows written')

#!/usr/bin/env python3
# `@[]Model` is read by its head, as `@[]int` is: a pointer to the caller's Array, not an Array of its own. usage: python3 -I apply_modelarray.py TREE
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
                                return: 0
                            return: target
                return: read
'''
p.write_bytes(s.replace(old,new).replace('\n',nl).encode('utf-8'))
print('applied modelarray')

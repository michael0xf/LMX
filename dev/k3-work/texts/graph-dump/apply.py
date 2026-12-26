# apply.py TESTSFOLDER: tests/graph_dump.lm2 prints a nameless value of a pointer TYPE, `@: second := 0` after the pass of the Builder. Exact lines, each once.
import sys
p=sys.argv[1]+'/graph_dump.lm2'; t=open(p,encoding='utf-8').read()
a='''                target :@KernelLmx Types\\arena_record_to_ref_lmx\\numeric(arena literal)
                if: target = 0
                    target := (cast: (@KernelLmx) (type_fields\\target)@)
                if: family = Types\\arena_to_ref_lmx\\quoted(arena)
'''
b='''                # a pointer that a number was typed to, `@: second := 0`: the address it holds, as the number was written. A bare `@` has no target whose size could be asked
                if: family = Types\\arena_to_ref_lmx\\pointer(arena)
                    typed_value\\add(type literal)
                    return
'''
if t.count(a)!=1: sys.exit('%d times'%t.count(a))
open(p,'w',encoding='utf-8').write(t.replace(a,b+a))

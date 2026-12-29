# apply_tests.py KERNEL3 (the folder that holds tests/): interpreter_check read its programs into an arena that is its own canonical one. The values of a canonical arena are shared by all Threads, and merge
# copies none of them (Checkpoint\scratch_arena\mark refuses it), so nothing of such an arena is an instance's Model. A program of a Thread never stands there. The method `program` opens its arena beside the
# Thread's canonical one, as two others of the same file do (texts, 29 December 2026)
import sys,os
p=os.path.join(sys.argv[1],'tests/interpreter_check.lm2'); s=open(p,encoding='utf-8',newline='').read()
i=s.index('    text_expected_rule_to_int:\n'); j=s.index('            document :@P0Document',i); a=s[i:j]
old='''            own :@KernelArena Arena\\chunk_size\\create(4096U)
            if: own = 0 || Types\\arena_to_int\\start(own) != 0
                return: 1
'''
if a.count(old)!=1: sys.exit('interpreter_check.lm2 has another shape')
a=a.replace(old,'''            # beside the canonical arena of the Thread, as the arena of a program is: the values of a canonical one are shared, and merge copies none of them
            home :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            own :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(home), home\\chunk_size)
            if: own = 0
                return: 1
''')
open(p,'w',encoding='utf-8',newline='').write(s[:i]+a+s[j:]); print('interpreter_check: the arena of a program')

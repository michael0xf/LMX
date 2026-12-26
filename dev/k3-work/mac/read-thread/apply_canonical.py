# The second half of read-thread/apply.py (mac, 26 December 2026): the start noted `program_graph` in the main Thread's arena alone, and a new Thread asks it
# of the CANONICAL arena, so `Calls\product_graph\root` fell back to the root of `lexical` and the first half changed nothing. apply_canonical.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'stub.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '''                arena\\program_graph := root
'''
new = '''                arena\\program_graph := root
                # the canonical arena keeps it too: the arena of every Thread is opened over that one (read-thread)
                noted :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: noted != 0
                    noted\\program_graph := root
'''
assert s.count(old) == 1, s.count(old)
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('program_graph noted in the canonical arena')

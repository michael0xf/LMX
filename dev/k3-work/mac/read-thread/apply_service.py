# read-thread, the third step, in place of apply_canonical.py (mac, 26 December 2026; opus: the canonical note reached the SERVICES, whose turns go on while main
# gives its graph back, exit 139). The product's graph is noted in the arena of a Thread THE PROGRAM makes, at its creation, from its maker's arena
# (Thread\made_to_ref_lmx), and `Calls\product_graph\root` asks the Thread's own arena: a service's arena holds none and climbs its own graph, as in 223.
# apply_service.py KERNELFOLDER, over 223 (b194e2387, which holds apply.py)
import os, sys
folder = sys.argv[1]
def edit(rel, old, new):
    p = os.path.join(folder, rel)
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == 1, (rel, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))

edit('calls.lm2', '''                    product :@KernelLmx Types\\arena_to_ref_KernelArena\\canonical(arena)\\program_graph
''', '''                    product :@KernelLmx arena\\program_graph
''')
edit('thread.lm2', '''                own :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
                if: own = 0
                    return: 0
''', '''                own :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
                if: own = 0
                    return: 0
                # a Thread the program makes reads the methods of the kernel in the graph of the product, as its maker does (Calls product_graph)
                own\\program_graph := arena\\program_graph
''')
print('the product graph goes to the Threads the program makes, not to the services')

# apply_entry.py FILE: interpreter.lm2: a Structure that is its own group (a handler of a post: inputs and body in one): its inputs are given at the entry, so they are no statements of the body
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
o="""            statement:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
"""
assert t.count(o)==1,t.count(o)
t=t.replace(o,o+"""                # a cell of the frame's own group met as a statement: the group is a handler of a `post:`, whose inputs stand beside its statements (LMX_semantics 15.11) and were given at the entry
                if: state\\frame != 0
                    own_cells :@@ (cast: (@@) state\\frame\\group\\storage)
                    if: slot >= own_cells && slot < own_cells + length(state\\frame\\group)
                        if: Builder\\list_place_to_int\\cell(state\\list slot) = Builder\\cells\\declaration || Interpreter\\state_block_to_ref_lmx\\body(state slot) != 0
                            return: Interpreter\\flows\\next
""")
open(p,'w',encoding='utf-8').write(t); print('laid')

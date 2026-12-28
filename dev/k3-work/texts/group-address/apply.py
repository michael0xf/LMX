# apply.py KERNELFOLDER, for 230: `@(A\G)`, the address of a group of methods named by a path, is the address of that Structure, as `@G` by one name is
import sys
q=sys.argv[1]+'/walk.lm2'; s=open(q,encoding='utf-8').read()
for a,c in (('''                if: addressed != 0 && steps = 0U && Walk\\state_holder_to_int\\holds_code(state found) != 0
''','''                # by a path too, where it is a group: a member that holds methods is a group, any other with code is a method
                if: addressed != 0 && ((steps = 0U && Walk\\state_holder_to_int\\holds_code(state found) != 0) || (steps != 0U && Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @found)) != 0))
'''),('''                    if: Names\\arena_slot\\lookup(arena inner + at) = wanted && Records\\value\\type_of((cast: (@byte) (inner[at]))) = Types\\arena_to_ref_lmx\\structure(arena)
                        return: (cast: (@KernelLmx) inner[at])
                    at := at + 1U
                return: 0
        ---
        # does the Consumer use''','''                    if: Names\\arena_slot\\lookup(arena inner + at) = wanted && Records\\value\\type_of((cast: (@byte) (inner[at]))) = Types\\arena_to_ref_lmx\\structure(arena)
                        # a group of methods is none of them
                        if: Unit\\state_slot_to_int\\holds_method(state inner + at) != 0
                            return: 0
                        return: (cast: (@KernelLmx) inner[at])
                    at := at + 1U
                return: 0
        ---
        # does the Consumer use''')):
    assert s.count(a)==1,(s.count(a),a[:110]); s=s.replace(a,c)
open(q,'w',encoding='utf-8').write(s); print('group-address lies')

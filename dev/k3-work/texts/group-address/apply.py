# apply.py KERNELFOLDER, for 230: `@(A\G)`, the address of a group of methods named by a path, is the address of that Structure, as `@G` by one name is
import sys
q=sys.argv[1]+'/walk.lm2'; s=open(q,encoding='utf-8').read()
for a,c in (('''        state_data_to_ref_lmx:
''','''        state_group_to_int_methods:
            state :@WalkState
            group :@KernelLmx
            return: int
            # 1 where a member of the Structure is a method: it is a group then. A block of a modifier (`context: x :int` in a method) and `catch:`, `throws:` are none
            stand:
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                # a statement of its own makes it a method, whatever its blocks hold
                while: at < length(group)
                    word :@KernelLmx 0
                    if: Printer\\arena_place\\field(state\\arena cells + at) = Printer\\field\\frame
                        word := Names\\arena_slot\\lookup(state\\arena cells + at)
                    if: word != 0 && Printer\\arena_name\\composite(state\\arena word) = 0
                        if: Walk\\lmx_text_to_int\\among(word "if else while until for each break continue catch throw throws finally") != 0 || Operations\\list_name_to_ref_sign\\row(state\\ops word) != 0
                            return: 0
                    at := at + 1U
                at := 0U
                while: at < length(group)
                    if: Unit\\state_slot_to_int\\method(state cells + at) != 0
                        name :@KernelLmx Names\\arena_slot\\lookup(state\\arena cells + at)
                        if: name != 0 && Modifiers\\arena_name_to_int\\modifier(state\\arena name) = 0 && Walk\\lmx_text_to_int\\among(name "context required catch throws post finally") = 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_data_to_ref_lmx:
'''),('''                if: addressed != 0 && steps = 0U && Walk\\state_holder_to_int\\holds_code(state found) != 0
''','''                # by a path too, where it is a group: a member that holds methods is a group, any other with code is a method
                if: addressed != 0 && ((steps = 0U && Walk\\state_holder_to_int\\holds_code(state found) != 0) || (steps != 0U && Walk\\state_group_to_int_methods\\stand(state found) != 0))
'''),('''                    if: Names\\arena_slot\\lookup(arena inner + at) = wanted && Records\\value\\type_of((cast: (@byte) (inner[at]))) = Types\\arena_to_ref_lmx\\structure(arena)
                        return: (cast: (@KernelLmx) inner[at])
                    at := at + 1U
                return: 0
        ---
        # does the Consumer use''','''                    if: Names\\arena_slot\\lookup(arena inner + at) = wanted && Records\\value\\type_of((cast: (@byte) (inner[at]))) = Types\\arena_to_ref_lmx\\structure(arena)
                        # a group of methods is none of them
                        if: Walk\\state_group_to_int_methods\\stand(state (cast: (@KernelLmx) inner[at])) != 0
                            return: 0
                        return: (cast: (@KernelLmx) inner[at])
                    at := at + 1U
                return: 0
        ---
        # does the Consumer use''')):
    assert s.count(a)==1,(s.count(a),a[:110]); s=s.replace(a,c)
open(q,'w',encoding='utf-8').write(s); print('group-address lies')

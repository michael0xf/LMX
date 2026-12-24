# apply_structure.py FOLDER: `@S` of a Structure that holds groups of methods (walk.lm2), so that `sys.thread(@Counter)` takes a Counter with methods; and an `answer:` leads to a method
import sys,os
p=os.path.join(sys.argv[1],'walk.lm2'); t=open(p,encoding='utf-8').read()
def r(o,n,c=1):
    global t
    assert t.count(o)==c,(t.count(o),o[:90]); t=t.replace(o,n)
r("""        state_data_to_ref_lmx:
            state :@WalkState
            slot :@@
            return: @KernelLmx
""","""        state_data_to_ref_lmx:
            state :@WalkState
            slot :@@
            # 1 where only the address is asked, `@Counter`: a Structure that holds groups of methods has one as any other («@Struct это разумеется адрес Struct», the author, 23 December); a method, or a Structure
            # with code of its own, is no data either way
            addressed :int 0
            return: @KernelLmx
""")
r("Walk\\state_group_to_int\\declares_result(state found) != 0 || Walk\\state_holder_to_int\\holds_code(state found) != 0\n                    return: 0\n","""Walk\\state_group_to_int\\declares_result(state found) != 0
                    return: 0
                if: addressed = 0 || steps != 0U
                    if: Walk\\state_holder_to_int\\holds_code(state found) != 0
                        return: 0
                else:
                    if: Walk\\state_holder_to_int\\holds_own_code(state found) != 0
                        return: 0
""")
r("""            holds_code:
                cells :@@ (cast: (@@) holder\\storage)
""","""            # whether it holds a method itself: a group of it, whose methods stand one level lower, is none
            holds_own_code:
                own_cells :@@ (cast: (@@) holder\\storage)
                own_at :size_t 0U
                while: own_at < length(holder)
                    if: Walk\\state_cell_check_to_int\\form(state own_cells + own_at) = 0 && UnitDeclarations\\arena_slot_to_int\\is_method(state\\arena own_cells + own_at) != 0
                        if: Unit\\state_slot_to_int\\holds_method(state own_cells + own_at) = 0
                            return: 1
                    own_at := own_at + 1U
                return: 0
            holds_code:
                cells :@@ (cast: (@@) holder\\storage)
""")
r("                    model :@KernelLmx Walk\\state_data_to_ref_lmx\\node(state (cast: (@@) holder\\storage))\n","                    model :@KernelLmx Walk\\state_data_to_ref_lmx\\node(state (cast: (@@) holder\\storage) 1)\n",2)
r("""                            return: Walk\\state_form_to_int\\note(state "post (an answer by a path that does not begin at the root)")
""","""                            if: step != from
                                return: Walk\\state_rule_to_int\\refuse(state "answer: leads to a method that is not there")
                            return: Walk\\state_form_to_int\\note(state "post (an answer by a path that does not begin at the root)")
                        if: step + 1U = count && Unit\\state_slot_to_int\\method(state found) = 0
                            state\\wanted := step_name
                            return: Walk\\state_rule_to_int\\refuse(state "answer: leads to what is no method")
""")
open(p,'w',encoding='utf-8').write(t); print('walk.lm2 laid')

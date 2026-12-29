# apply.py KERNEL3: a path to a computed declaration reads its record and computes nothing (LMX_semantics #path-reads-no-execution; fable_pc, 29 December): where a value is due, both roads refuse by one set of words.
# Laid over base233 with the tables of the modifiers (texts/modifier-tables, texts/immutable-address), and over base233 alone (mac-opus)
import os,sys
K=os.path.join(sys.argv[1],'kernel')
def ed(f,L):
    p=os.path.join(K,f); s=open(p,encoding='utf-8',newline='').read()
    for a,b,n in L:
        if s.count(a)!=n: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s)
W='"the field is a computed declaration: a path reads its record and computes nothing (LMX_semantics, an explicit path)"'
N='return: Walk\\state_form_to_int\\note(state "the field is a declaration that is not one record" 0)\n'
ed('walk.lm2',[
('''        # the same asked of the declaration's Structure: its cells are the colon, the TYPE and what was written after it
''','''        # 1 where the declaration `name :T value` of a system numeric TYPE holds an expression or a name for its value: a computed declaration
        state_node_to_int_computed:
            state :@WalkState
            declared :@KernelLmx
            return: int
            written:
                arena :@KernelArena state\\arena
                if: declared = 0 || Records\\value\\type_of((cast: (@byte) declared)) != Types\\arena_to_ref_lmx\\structure(arena) || length(declared) < 3U
                    return: 0
                cells :@@ (cast: (@@) declared\\storage)
                head :@KernelLmx Names\\arena_slot\\lookup(arena cells + 1U)
                if: head = 0 || Records\\value\\type_of((cast: (@byte) head)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                type :@KernelLmx Types\\arena_spelling\\system(arena head)
                if: type = 0 || Types\\item_to_ref_lmx\\numeric(type) = 0
                    return: 0
                at :size_t 2U
                while: at < length(declared)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    if: field = Printer\\field\\atom || field = Printer\\field\\frame || field = Printer\\field\\group
                        return: 1
                    at := at + 1U
                return: 0
        ---
        # the same asked of the declaration's Structure: its cells are the colon, the TYPE and what was written after it
''',1),
('''                    if: of_line != 0 && Records\\value\\type_of(of_line) = Types\\arena_to_ref_lmx\\structure(arena)
                        state\\wanted := member
                        '''+N,'''                    if: of_line != 0 && Records\\value\\type_of(of_line) = Types\\arena_to_ref_lmx\\structure(arena)
                        state\\wanted := member
                        return: Walk\\state_rule_to_int\\refuse(state '''+W+''')
''',1),
('''                    if: leaf@ != 0 && Records\\value\\type_of((cast: (@byte) leaf@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        '''+N,'''                    if: leaf@ != 0 && Records\\value\\type_of((cast: (@byte) leaf@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        return: Walk\\state_rule_to_int\\refuse(state '''+W+''')
''',1),
])
p=os.path.join(K,'walk.lm2'); s=open(p,encoding='utf-8',newline='').read()
for of in ('marked_at@','leaf@'):
    a='''                    if: Walk\\state_node_to_int_marked\\within(state (cast: (@KernelLmx) %s)) != 0
'''%of
    if s.count(a)!=1: sys.exit('walk.lm2: %d places of the mark at %s'%(s.count(a),of))
    i=s.index(a); j=s.index('                    '+N,i)
    s=s[:j]+'''                    if: Walk\\state_node_to_int_computed\\written(state (cast: (@KernelLmx) %s)) != 0
                        return: Walk\\state_rule_to_int\\refuse(state %s)
'''%(of,W)+s[j:]
open(p,'w',encoding='utf-8',newline='').write(s)
ed('interpreter.lm2',[('''                        Interpreter\\state_rule_to_int\\refuse(state "a named block of several expressions in an operation is not interpreted yet")
''','''                        if: unfit_walking != 0 && Walk\\state_node_to_int_computed\\written(unfit_walking within) != 0
                            Interpreter\\state_rule_to_int\\refuse(state '''+W+''')
                            return: 0
                        Interpreter\\state_rule_to_int\\refuse(state "a named block of several expressions in an operation is not interpreted yet")
''',1)])
# `@(path)` of such a declaration addresses its record (LMX_semantics #computed-field-address): the form is not written yet, and is said so, not refused by the rule
ed('walk.lm2',[('''                    marked :int Walk\\state_slot_text_to_int\\marked_address(state operand text)
''','''                    if: Walk\\state_slot_to_int_recorded\\computed(state operand) != 0
                        return: Walk\\state_form_to_int\\note(state "the address of the record of a computed declaration" 0)
                    marked :int Walk\\state_slot_text_to_int\\marked_address(state operand text)
''',1),
('''        # 1 where the declaration `name :T value` of a system numeric TYPE holds an expression or a name for its value: a computed declaration
''','''        state_slot_to_int_recorded:
            state :@WalkState
            slot :@@
            return: int
            # 1 where the path at slot ends at a computed declaration of the graph
            computed:
                arena :@KernelArena state\\arena
                if: state\\flat = 0 || Walk\\arena_slot_to_int\\path(arena slot) = 0
                    return: 0
                cell :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: cell = 0
                    return: 0
                outcome :int Walk\\state_slot_out_to_int\\type(state slot cell)
                # the record goes back to the stack: its answer is taken first
                place :@@ cell\\path_cell
                state\\top := state\\top - 1U
                if: outcome != 0 || place = 0 || Printer\\arena_place\\field(arena place) != Printer\\field\\declaration
                    return: 0
                return: Walk\\state_node_to_int_computed\\written(state (cast: (@KernelLmx) place@))
        ---
        # 1 where the declaration `name :T value` of a system numeric TYPE holds an expression or a name for its value: a computed declaration
''',1)])
print('a path to a computed declaration: the words of the refusal')

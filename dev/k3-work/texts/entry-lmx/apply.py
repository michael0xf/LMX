# apply.py KERNELFOLDER, over entry-kind: `p[i]` of a pointer of TYPE `lmx` goes the way of a bare `@`: one entry, one question
import sys
p=sys.argv[1]+'/walk.lm2'; t=open(p,encoding='utf-8').read()
a='''                if: type = Types\\arena_to_ref_lmx\\pointer(state\\arena)
                    return: 1
                return: (cast: (int) (Walk\\arena_type_to_int\\pointer(state\\arena type) != 0 && Walk\\state_model_to_ref_lmx\\of_type(state type 0) != 0))
'''
assert t.count(a)==1
t=t.replace(a,'''                if: type = Types\\arena_to_ref_lmx\\pointer(state\\arena) || Walk\\arena_type_to_int\\link(state\\arena type) != 0
                    return: 1
                return: (cast: (int) (Walk\\arena_type_to_int\\pointer(state\\arena type) != 0 && Walk\\state_model_to_ref_lmx\\of_type(state type 0) != 0))
''')
open(p,'w',encoding='utf-8').write(t); print('entry-lmx lies')
# THE INTERPRETER: the same question at its store
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:110]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('layout.lm2',('''            aimed_at :@@
''','''            aimed_at :@@
            # the slot of an entry that an index took last, `p[i]`: an assignment asks whether its place is one
            entered_at :@byte
'''))
NO='"the conversion table has no route from the TYPE of the value to the TYPE of the place"'
ed('interpreter.lm2',
('''                state\\target := (cast: (@byte) ((cast: (@@) whole\\storage) + (cast: (size_t) answer\\magnitude)))
                state\\aimed_type := Types\\arena_to_ref_lmx\\pointer(arena)
''','''                state\\target := (cast: (@byte) ((cast: (@@) whole\\storage) + (cast: (size_t) answer\\magnitude)))
                state\\entered_at := state\\target
                state\\aimed_type := Types\\arena_to_ref_lmx\\pointer(arena)
'''),
('''        # whether a place of this TYPE points to a Structure of the graph, so that `p[i]` is its entry i''','''        # 1 where the value, computed of the cell slot, has no route to an entry by an index: a number, a text, an address of characters. The entry holds the address of a record; a written 0 is the null
        # address. The translator asks the same (walk.lm2 state_place_value_to_int_entry)
        state_slot_value_to_int_entry:
            state :@InterpreterState
            slot :@@
            value :@StaticValue
            return: int
            numbered:
                arena :@KernelArena state\\arena
                literal :int (cast: (int) (Printer\\arena_place\\field(arena slot) = Printer\\field\\literal))
                if: value\\floating != 0 || (literal != 0 && value\\magnitude != 0ULL)
                    return: 1
                given :@KernelLmx value\\type
                if: given = 0
                    return: 0
                if: Interpreter\\state_type_to_int\\pointered(state given) != 0
                    aims :@KernelTypeFields (cast: (@KernelTypeFields) given\\storage)
                    return: (cast: (int) ((cast: (@KernelLmx) (aims\\target)@) = Types\\arena_to_ref_lmx\\character(arena)))
                if: given = Types\\arena_to_ref_lmx\\structure(arena) || Interpreter\\state_type_to_ref_lmx\\element(state given) != 0
                    return: 0
                return: (cast: (int) (literal = 0))
        ---
        # whether a place of this TYPE points to a Structure of the graph, so that `p[i]` is its entry i'''),
('''                aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)
''','''                state\\entered_at := 0
                aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)
                entered :int (cast: (int) (state\\entered_at != 0 && state\\entered_at = state\\target))
'''),
('''                if: named != 0
                    Interpreter\\state_from_found_to_int\\written(state state\\frame named)
                stored_now :int''','''                if: entered != 0 && (Printer\\arena_name_word\\equals(arena word ":=") = 0 || Interpreter\\state_slot_value_to_int_entry\\numbered(state cells + 1U state\\answer) != 0)
                    return: Interpreter\\state_rule_to_int\\refuse(state '''+NO+''')
                if: named != 0
                    Interpreter\\state_from_found_to_int\\written(state state\\frame named)
                stored_now :int'''),
('''                    flow := Interpreter\\state_slot_to_int\\targeted(state left_cells + at)
                    if: flow = Interpreter\\flows\\next && Interpreter\\state_cell_to_int_const''','''                    state\\entered_at := 0
                    flow := Interpreter\\state_slot_to_int\\targeted(state left_cells + at)
                    if: flow = Interpreter\\flows\\next && state\\entered_at != 0 && state\\entered_at = state\\target && Interpreter\\state_slot_value_to_int_entry\\numbered(state right_cells + at held + at) != 0
                        flow := Interpreter\\state_rule_to_int\\refuse(state '''+NO+''')
                    if: flow = Interpreter\\flows\\next && Interpreter\\state_cell_to_int_const'''),
('''                aimed :int Interpreter\\state_slot_to_int\\targeted(state (cast: (@@) holder\\storage))
                if: aimed != Interpreter\\flows\\next
                    return: aimed
                if: state\\stored_into != 0 && Modifiers''','''                state\\entered_at := 0
                aimed :int Interpreter\\state_slot_to_int\\targeted(state (cast: (@@) holder\\storage))
                if: aimed != Interpreter\\flows\\next
                    return: aimed
                if: state\\entered_at != 0 && state\\entered_at = state\\target
                    return: Interpreter\\state_rule_to_int\\refuse(state '''+NO+''')
                if: state\\stored_into != 0 && Modifiers'''))
print('entry-lmx: the interpreter too')
# no sign but `:=` writes an entry: `p[i] += 1`, `++p[i]` would move an address that the graph holds
ed('walk.lm2',('''                # a group at the left, or the bare name of a Structure there: the group assignment (state_many_text_to_int)
''','''                # no sign but `:=` writes an entry by an index: it would move an address that the graph holds
                if: Walk\\lmx_text_to_int\\among(word ":=") = 0 && Walk\\lmx_text_to_int\\among(word "+= -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var") != 0 && length(body) != 0U && Walk\\state_slot_to_int_entry\\indexed(state inner) != 0
                    state\\wanted := Walk\\state_place_name_to_ref_lmx\\of(state inner)
                    return: Walk\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the place")
                # a group at the left, or the bare name of a Structure there: the group assignment (state_many_text_to_int)
'''))

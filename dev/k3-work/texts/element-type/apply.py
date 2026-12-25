# apply.py KERNELFOLDER: the TYPE of an element by an index, told without computing it: `choose(type(row[i]))`. interpreter.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); n=0
def lay(o,w):
    global t,n
    assert t.count(o)==1,(t.count(o),o[:100]); t=t.replace(o,w); n+=1
lay('''                    return: Interpreter\\state_slot_to_ref_lmx\\told(state (cast: (@@) grouped\\storage))
                if: what != Printer\\field\\frame || slot@ = 0
                    return: 0
''','''                    return: Interpreter\\state_slot_to_ref_lmx\\told(state (cast: (@@) grouped\\storage))
                # an element by an index: what the Array holds; neither the index nor the element is computed
                if: slot@ != 0 && Interpreter\\state_slot_to_int\\subscript(state slot) != 0 && Interpreter\\state_slot_to_int\\behind_group(state slot) = 0
                    return: Interpreter\\state_slot_to_ref_lmx\\of_element(state slot)
                if: what != Printer\\field\\frame || slot@ = 0
                    return: 0
''')
lay('''            spelled:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
''','''            # the TYPE of `name[i]` and `name[i][j]`: of the elements of the Array, or of what the pointer points to; 0 for an Array of Structures and for a name that no place has
            of_element:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                under :@@ slot
                while: word != 0 && Printer\\arena_name_word\\equals(arena word "var[]") != 0
                    under := (cast: (@@) ((cast: (@KernelLmx) under@))\\storage)
                    word := Names\\arena_slot\\lookup(arena under)
                named :@KernelLmx 0
                if: word != 0 && length(word) > 1U
                    named := Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) length(word) - 1U)
                if: named = 0
                    return: 0
                if: Interpreter\\state_name_to_int\\selected(state named) != Interpreter\\flows\\next
                    return: 0
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                if: found = 0
                    found := Interpreter\\state_name_to_ref_ref\\declared_in_graph(state named)
                if: found = 0
                    found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
                if: found = 0 || found@ = 0
                    return: 0
                place_type :@KernelLmx Records\\value\\type_of((cast: (@byte) found@))
                behind_it :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state place_type)
                if: behind_it != 0
                    place_type := behind_it
                kind :@KernelLmx Interpreter\\state_type_to_ref_lmx\\element(state place_type)
                if: kind != 0
                    return: kind
                if: under != slot || Interpreter\\state_type_to_int\\pointered(state place_type) = 0
                    return: 0
                of_place :@KernelTypeFields (cast: (@KernelTypeFields) place_type\\storage)
                return: (cast: (@KernelLmx) (of_place\\target)@)
            spelled:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
''')
# the branch is chosen by the TYPE itself: no value of it is made up for the question
lay('''                    if: Types\\item_to_ref_lmx\\numeric(of_expression) = 0
                        return: 0
                    sample :@StaticValue state\\answer
                    Memory\\destination_value_count\\fill(sample 0 sizeof(StaticValue))
                    sample\\state := Static\\states\\known
                    stood_for :@byte Interpreter\\state_type_value_to_ref_byte\\record(state of_expression sample)
                    if: stood_for = 0
                        return: 0
                    its_type :@ (cast: (@) Printer\\arena_value\\head(arena stood_for))
''','''                    its_type :@ (cast: (@) of_expression)
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',n)

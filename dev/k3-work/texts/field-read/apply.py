# apply.py KERNELFOLDER: a field of a Structure behind a pointer, `b\x`, `p\next\n`, is read, stored and addressed in place (find of cloud-sonnet-3; over 223, after ../list-elements). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# It was a call that asked for the owner, the length, the TYPE of the cell and its bytes at every read and store: twelve times the price of the field in C. The number of the field and its TYPE are facts of
# the translation (LMX_semantics :1514, :1541; the ruling of fable_pc, 26 December). A null owner keeps its words, for the comparison costs 2 % of the instructions of n bodies. The interpreter asks all, as before
edit('walk.lm2',[(r"""        state_through_fields_text_to_int:
""",r"""        # A FIELD OF A STRUCTURE BEHIND A POINTER, IN PLACE: the storage of the Structure at the number that the Model gives, once more for each block that the line of the field stands in. The numbers are
        # facts of the translation, so nothing is asked when the program runs but whether the pointer is null (Records owner_to_ref_lmx present)
        state_model_cell_text_to_int:
            state :@WalkState
            model :@KernelLmx
            cell :@@
            text :@LowerText
            return: int
            # what stands before the pointer. 0, the note, or 2 where memory is short
            before_pointer:
                left :size_t Walk\state_owner_cell_to_size_t\reads(state model cell)
                if: LowerOut\text_word_to_int\add(text "((cast: (@@) ") != 0
                    return: 2
                while: left != 0U
                    if: LowerOut\text_word_to_int\add(text "(cast: (@KernelLmx) ((cast: (@@) ") != 0
                        return: 2
                    left := left - 1U
                present_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_to_ref_lmx")
                # the source of an older kernel has no such method: the null owner is the machine's signal there
                if: present_call = 0
                    return: (cast: (int) (LowerOut\text_char_to_int\put(text '(') != 0)) * 2
                state\callee := present_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := 0
                return: 0
            # what stands after it: the slot that holds the address of the field's value
            after_pointer:
                if: LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                left :size_t Walk\state_owner_cell_to_size_t\reads(state model cell)
                while: left != 0U
                    inner :@KernelLmx Walk\state_owner_cell_number_to_ref_lmx\holding(state model cell left - 1U)
                    if: inner = 0 || inner\parent = 0
                        return: 2
                    if: LowerOut\text_word_to_int\add(text "\\storage))[") != 0 || LowerOut\text_number_to_int\write(text Records\arena_list_child_to_size_t\position(state\arena inner\parent inner)) != 0 || LowerOut\text_word_to_int\add(text "U])") != 0
                        return: 2
                    left := left - 1U
                if: LowerOut\text_word_to_int\add(text "\\storage))[") != 0 || LowerOut\text_number_to_int\write(text Walk\state_owner_cell_to_size_t\last(state model cell)) != 0 || LowerOut\text_word_to_int\add(text "U]") != 0
                    return: 2
                return: 0
        ---
        state_through_fields_text_to_int:
"""),
(r"""                found_type :@KernelLmx 0
                number :size_t 0U
                while: step <= at
""",r"""                found_type :@KernelLmx 0
                # the last field of the path and the Model it stands in
                last_model :@KernelLmx 0
                last_cell :@@ 0
                while: step <= at
"""),
(r"""                            number := Records\arena_list_slot_to_size_t\index(arena model met\cell)
                            found_type := behind_field
""",r"""                            last_model := model
                            last_cell := met\cell
                            found_type := behind_field
"""),
(r"""                    number := Records\arena_list_slot_to_size_t\index(arena model met\cell)
                    found_type := met\type
""",r"""                    last_model := model
                    last_cell := met\cell
                    found_type := met\type
"""),
(r"""                read_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_method_input_to_ref")
                if: read_call = 0 || LowerOut\text_word_to_int\add(text "((cast: (@") != 0
                    return: 2
                if: Walk\state_model_text_to_int\spelled(state found_type text) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                state\callee := read_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := 0
""",r"""                if: last_cell = 0 || LowerOut\text_word_to_int\add(text "((cast: (@") != 0
                    return: 2
                if: Walk\state_model_text_to_int\spelled(state found_type text) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                opened_so :int Walk\state_model_cell_text_to_int\before_pointer(state last_model last_cell text)
                if: opened_so != 0
                    return: opened_so
"""),
(r"""                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                    return: 2
                kept_callee_of :@KernelLmx state\bind_callee
                kept_name :@KernelLmx state\want_name
                state\bind_callee := state\method
                state\want_name := Names\arena_slot\lookup(arena operands + at)
                named :int Walk\state_text_to_int\graph_names(state text)
                state\bind_callee := kept_callee_of
                state\want_name := kept_name
                if: named != 0 || LowerOut\text_word_to_int\add(text ")))@") != 0
""",r"""                closed_so :int Walk\state_model_cell_text_to_int\after_pointer(state last_model last_cell text)
                if: closed_so != 0
                    return: closed_so
                if: LowerOut\text_word_to_int\add(text "))@") != 0
"""),
(r"""                number :size_t Walk\state_owner_cell_to_size_t\last(state model met\cell)
""",r""""""),
(r"""                field_names :@LowerText LowerOut\to_ref_text\new()
                if: field_names = 0
                    return: 2
                bound_before :@KernelLmx state\bind_callee
                name_before :@KernelLmx state\want_name
                state\bind_callee := state\method
                state\want_name := member
                names_said :int Walk\state_text_to_int\graph_names(state field_names)
                state\bind_callee := bound_before
                state\want_name := name_before
                if: names_said != 0
                    return: 2
""",r""""""),
(r"""                read_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_method_input_to_ref")
                if: read_call = 0
                    return: Walk\state_form_to_int\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                if: """,r"""                if: """),
(r"""                state\callee := read_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                if: Walk\state_owner_cell_names_text_to_int\opened(state model met\cell field_names text) != 0
                    return: 2
                state\callee := 0
""",r"""                opened_so :int Walk\state_model_cell_text_to_int\before_pointer(state model met\cell text)
                if: opened_so != 0
                    return: opened_so
"""),
(r"""                if: Walk\state_owner_cell_names_text_to_int\stepped(state model met\cell field_names text) != 0
                    return: 2
                LowerOut\text_to_int\release(field_names)
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                    return: 2
                kept_callee_of :@KernelLmx state\bind_callee
                kept_name :@KernelLmx state\want_name
                state\bind_callee := state\method
                state\want_name := member
                named :int Walk\state_text_to_int\graph_names(state text)
                state\bind_callee := kept_callee_of
                state\want_name := kept_name
                if: named != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text ")))@") != 0
""",r"""                closed_so :int Walk\state_model_cell_text_to_int\after_pointer(state model met\cell text)
                if: closed_so != 0
                    return: closed_so
                if: LowerOut\text_word_to_int\add(text "))@") != 0
""")])
edit('records.lm2',[(r"""        owner_index_method_input_to_ref:
""",r"""        # the Structure behind a pointer whose field compiled code reads or writes in place: a null one is said in the words of the interpreter. So small a method is put in place by a compiler of C
        owner_to_ref_lmx:
            owner :@KernelLmx
            return: @KernelLmx
            present:
                if: owner = 0
                    Platform\text\abort("a dereference of a null pointer")
                return: owner
            ---
        owner_index_method_input_to_ref:
""")])

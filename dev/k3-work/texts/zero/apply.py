# apply.py KERNELFOLDER: a record of the registry of C as a local place, `v :c.T sys.c\zero(c.T)`, and a refused declaration names its TYPE, in the interpreter. interpreter.lm2; over ../reach
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''            declared:
                arena :@KernelArena state\\arena
                name :@KernelLmx 0
                type :@KernelLmx 0
                flow :int Interpreter\\flows\\next
''','''            # a declaration; where its TYPE is not taken, the refusal names the TYPE as it is written
            declared:
                came :int declared_of()
                if: came != Interpreter\\flows\\refused || state\\rule = 0 || state\\library_rule != 0
                    return: came
                if: c.strcmp(state\\rule "a place of this TYPE is not interpreted yet") != 0 || Printer\\arena_place\\field(state\\arena slot) != Printer\\field\\declaration
                    return: came
                called :@KernelLmx 0
                written :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(state\\arena slot @called)
                said :@char (cast: (@char) Memory\\count_size\\allocate(256U 1U))
                # a TYPE that is a name is told; a composed one (`[2]Model`, `@@T`) is a Structure, no text
                plain :int (cast: (int) (written != 0 && length(written) != 0U && length(written) < 180U))
                looked :size_t 0U
                while: plain != 0 && looked < length(written)
                    if: ((cast: (@char) written\\storage))[looked] < 33 || ((cast: (@char) written\\storage))[looked] > 126
                        plain := 0
                    looked += 1U
                if: plain != 0 && said != 0
                    c.snprintf(said 256U "%s: %.*s" state\\rule (cast: (int) length(written)) (cast: (@char) written\\storage))
                    # the words live with the arena, as the names do
                    kept :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena said Memory\\text\\measure(said) + 1U)
                    if: kept != 0
                        state\\rule := (cast: (@char) kept\\storage)
                Memory\\address\\free(said)
                return: came
            # `v :c.T sys.c\\zero(c.T)`, T a record of the registry of C: a place that holds the record itself, its bytes 0; `@v` is then the address of the record. -1 where the declaration is another; refused where T is no such record
            zeroed:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                name :@KernelLmx 0
                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena slot @name)
                if: head = 0 || name = 0 || length(holder) != 3U || length(head) < 3U
                    return: -1
                spelled_as :@char (cast: (@char) head\\storage)
                if: spelled_as[0] != 'c' || spelled_as[1] != '.'
                    return: -1
                given :@@ (cast: (@@) holder\\storage) + 2U
                if: Printer\\arena_place\\field(arena given) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena given) "\\\\") = 0
                    return: -1
                path :@KernelLmx (cast: (@KernelLmx) given@)
                steps :@@ (cast: (@@) path\\storage)
                if: length(path) != 2U || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena steps) "sys.c") = 0 || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena steps + 1U) "zero") = 0
                    return: -1
                asked :@KernelLmx (cast: (@KernelLmx) steps[1])
                if: Printer\\arena_place\\field(arena steps + 1U) != Printer\\field\\frame || length(asked) != 1U || Names\\arena_slot\\lookup(arena (cast: (@@) asked\\storage)) != head
                    return: -1
                kind :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena spelled_as + 2U length(head) - 2U))
                if: kind = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\registered(state Builder\\arena_type_count\\pointers(arena kind 1U 0))
                if: owner = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                size :size_t (cast: (size_t) Interpreter\\state_owner_name_offset_type_to_int\\whole(state owner 0 0 0))
                if: size = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                # a value of the arena: its TYPE stands before it; the header of the TYPE says the size of a Structure, not of the record, so the room is taken here
                before :size_t sys.alignof(ldouble)
                if: before < sizeof(@)
                    before := sizeof(@)
                base :@byte Arena\\arena_count_alignment\\allocate(arena before + size before)
                if: base = 0
                    return: Interpreter\\flows\\memory
                Memory\\destination_value_count\\fill(base 0 before + size)
                record :@byte base + before
                ((cast: (@@) (record - sizeof(@))))[0] := (cast: (@) kind)
                return: Interpreter\\state_slot_name_record_to_int\\declare(state slot name record)
            declared_of:
                arena :@KernelArena state\\arena
                name :@KernelLmx 0
                type :@KernelLmx 0
                flow :int Interpreter\\flows\\next
''')
lay('''                    type := Interpreter\\state_word_to_ref_lmx\\typed(state head)
                    # two cells are the colon and the TYPE: a place with no value
''','''                    of_zero :int zeroed()
                    if: of_zero != -1
                        return: of_zero
                    type := Interpreter\\state_word_to_ref_lmx\\typed(state head)
                    # two cells are the colon and the TYPE: a place with no value
''')
lay('''                owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\registered(state kind)
                if: owner = 0
                    return: apart
                ready :int''','''                owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\registered(state kind)
                # a place that holds the record itself, not a pointer to one
                itself :int 0
                if: owner = 0 && kind != 0 && kind != Types\\arena_to_ref_lmx\\structure(arena)
                    if: ((cast: (@KernelTypeFields) kind\\storage))\\family = Types\\arena_to_ref_lmx\\structure(arena)
                        owner := Interpreter\\state_type_to_ref_lmx_record\\registered(state Builder\\arena_type_count\\pointers(arena kind 1U 0))
                        itself := 1
                if: owner = 0
                    return: apart
                ready :int''')
lay('''                    address :@byte (cast: (@byte) ((cast: (@@) place))[0])
                    if: address = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                    offset :size_t 0U
''','''                    address :@byte place
                    if: itself = 0
                        address := (cast: (@byte) ((cast: (@@) place))[0])
                    itself := 0
                    if: address = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                    offset :size_t 0U
''')
lay('''                            Memory\\destination_source_count\\copy(held record Types\\item\\bytes(Records\\value\\type_of(held)))
''','''                            # a record of the registry of C stands in the place itself: all its bytes, not those of the header that its TYPE speaks of
                            span :size_t Types\\item\\bytes(Records\\value\\type_of(held))
                            its_type :@KernelLmx Records\\value\\type_of(held)
                            if: its_type != Types\\arena_to_ref_lmx\\structure(arena) && ((cast: (@KernelTypeFields) its_type\\storage))\\family = Types\\arena_to_ref_lmx\\structure(arena)
                                its_owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\registered(state Builder\\arena_type_count\\pointers(arena its_type 1U 0))
                                if: its_owner != 0
                                    span := (cast: (size_t) Interpreter\\state_owner_name_offset_type_to_int\\whole(state its_owner 0 0 0))
                            Memory\\destination_source_count\\copy(held record span)
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)

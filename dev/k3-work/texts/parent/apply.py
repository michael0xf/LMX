# apply.py KERNELFOLDER: `sys.changeParent(a b)`, and a read of a field that a group declares with the address of a Structure, `X\bindings\asking`. interpreter.lm2; over ../owner
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''                if: Printer\\arena_name_word\\equals(arena word "parent") != 0 && length(holder) = 1U
''','''                if: Printer\\arena_name_word\\equals(arena word "sys.changeParent") != 0 && length(holder) = 2U
                    return: Interpreter\\state_slot_to_int\\moved_under(state slot)
                if: Printer\\arena_name_word\\equals(arena word "parent") != 0 && length(holder) = 1U
''')
lay('''            # `parent(p)`: the Structure that the one p points to stands in,''','''            # the Structure that the expression at slot points to into state\\target, 0 there where it gives 0
            pointed:
                arena :@KernelArena state\\arena
                came :int Interpreter\\state_slot_to_int\\computed(state slot)
                if: came != Interpreter\\flows\\next
                    return: came
                state\\target := 0
                given :@StaticValue state\\answer
                if: given\\floating = 0 && given\\magnitude = 0ULL
                    return: Interpreter\\flows\\next
                if: Interpreter\\state_type_to_int\\header(state given\\type) = 0 && Interpreter\\state_type_to_ref_lmx_record\\described(state given\\type) = 0 && given\\type != Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                    return: Interpreter\\state_rule_to_int\\refuse(state "a change of the parent of what is no pointer to a Structure is not interpreted yet")
                node :@byte (cast: (@byte) (cast: (uintptr_t) given\\magnitude))
                if: Arena\\arena_address\\held_value(arena node) = 0 && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")
                # a Structure of another arena has the TYPE of that arena's own table, which is not to be compared with this one: there the TYPE of the pointer tells, as in machine code
                foreign :int (cast: (int) (Arena\\arena_address\\held_value(arena node) = 0 && (Interpreter\\state_type_to_int\\header(state given\\type) != 0 || Interpreter\\state_type_to_ref_lmx_record\\registered(state given\\type) = 0)))
                if: foreign = 0 && Records\\value\\type_of(node) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: Interpreter\\state_rule_to_int\\refuse(state "a change of the parent of what is no pointer to a Structure is not interpreted yet")
                state\\target := node
                return: Interpreter\\flows\\next
            # `sys.changeParent(@Struct @Parent)` writes the header `parent` of Struct alone, 0 takes the link away (html/LMX_semantics :2250); frames that stand do not change
            moved_under:
                cells :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)
                first :int Interpreter\\state_slot_to_int\\pointed(state cells)
                if: first != Interpreter\\flows\\next
                    return: first
                moved :@KernelLmx (cast: (@KernelLmx) state\\target)
                if: moved = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                second :int Interpreter\\state_slot_to_int\\pointed(state cells + 1U)
                if: second != Interpreter\\flows\\next
                    return: second
                moved\\parent := (cast: (@KernelLmx) state\\target)
                # the levels above a method may be others now: the lists of the outer names are compared before they are taken
                Interpreter\\state_heads_to_int\\aged(state)
                Memory\\destination_value_count\\fill(state\\answer 0 sizeof(StaticValue))
                return: Interpreter\\flows\\next
            # `parent(p)`: the Structure that the one p points to stands in,''')
lay('''                    if: Printer\\arena_place\\field(arena steps + length(holder) - 1U) != Printer\\field\\frame
                        met :int Interpreter\\state_holder_to_int\\reached(state holder)
''','''                    if: Printer\\arena_place\\field(arena steps + length(holder) - 1U) != Printer\\field\\frame
                        fixed :int Interpreter\\state_holder_to_int\\declared_address(state holder)
                        if: fixed != -1
                            return: fixed
                        met :int Interpreter\\state_holder_to_int\\reached(state holder)
''')
lay('''            reached:
                in_record :int recorded()
''','''            # a read of a field that a group of the graph declares with the address of a Structure, `asking :@Host @(X\\lexical\\asking)`: its value into state\\answer. The names of the address are those
            # that the group sees, not those of the method that reads. -1 where the path names no such field
            declared_address:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) holder\\storage)
                if: length(holder) < 2U || Printer\\arena_place\\field(arena steps) != Printer\\field\\atom || Printer\\arena_place\\field(arena steps + length(holder) - 1U) != Printer\\field\\atom
                    return: -1
                start :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                if: Interpreter\\state_name_to_ref_ref\\visible(state start) != 0
                    return: -1
                base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state start)
                i :size_t 1U
                while: base != 0 && i + 1U < length(holder)
                    base := Interpreter\\state_base_step_to_ref_lmx\\reached(state base steps + i)
                    i := i + 1U
                if: base = 0
                    return: -1
                last :@KernelLmx Names\\arena_slot\\lookup(arena steps + length(holder) - 1U)
                cells :@@ (cast: (@@) base\\storage)
                found :@@ 0
                at :size_t 0U
                while: at < length(base)
                    if: Names\\arena_slot\\lookup(arena cells + at) = last
                        if: found != 0 || Printer\\arena_place\\field(arena cells + at) != Printer\\field\\declaration
                            return: -1
                        found := cells + at
                    at := at + 1U
                if: found = 0
                    return: -1
                declared :@KernelLmx (cast: (@KernelLmx) found@)
                parts :@@ (cast: (@@) declared\\storage)
                if: length(declared) != 3U || Printer\\arena_place\\field(arena parts + 2U) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena parts + 2U) "@") = 0
                    return: -1
                called :@KernelLmx 0
                type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Builder\\arena_place_declared_to_ref_lmx\\head(arena found @called))
                if: type = 0 || Interpreter\\state_type_to_int\\pointered(state type) = 0
                    return: -1
                seen :@InterpreterFrame (cast: (@InterpreterFrame) Memory\\count_size\\allocate(1U sizeof(InterpreterFrame)))
                if: seen = 0
                    return: Interpreter\\flows\\memory
                Memory\\destination_value_count\\fill(seen 0 sizeof(InterpreterFrame))
                seen\\group := base
                seen\\places := Graph\\arena_parent_count\\create(arena 0 0U)
                reading :@InterpreterFrame state\\frame
                state\\frame := seen
                flow :int Interpreter\\flows\\memory
                if: seen\\places != 0
                    flow := Interpreter\\state_slot_to_int\\computed(state parts + 2U)
                state\\frame := reading
                Memory\\address\\free(seen)
                if: flow != Interpreter\\flows\\next
                    return: flow
                record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state type state\\answer)
                if: record = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                return: Interpreter\\state_record_value_to_int\\loaded(state record state\\answer)
            reached:
                in_record :int recorded()
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)

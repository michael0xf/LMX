# apply_result.py FOLDER: the value that comes back may be a Structure (a copy) or a Thread (its address); a result that is any other address is refused at the check, before the call (fable_pc, B); exchange.lm2 of FOLDER, after apply_undelivered.py
import sys,os
p=os.path.join(sys.argv[1],'exchange.lm2'); t=open(p,encoding='utf-8').read()
def r(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:90]); t=t.replace(o,n)
r("""                        # an address of this Thread is nothing in another one
                        if: Interpreter\\state_type_to_int\\pointered(state value\\type) = 0
                            record := Interpreter\\state_type_value_to_ref_byte\\record(state value\\type value)
""","""                        # an address of this Thread is nothing in another one, but that of a Structure, which goes as a copy, and that of a Thread
                        if: Interpreter\\state_type_to_int\\pointered(state value\\type) = 0
                            record := Interpreter\\state_type_value_to_ref_byte\\record(state value\\type value)
                        else:
                            if: Exchange\\arena_type_to_int\\travels(arena value\\type) != 0
                                record := Exchange\\source_destination_value_to_ref_byte\\carried(arena donor (cast: (@KernelLmx) (cast: (uintptr_t) value\\magnitude)))
""")
r("""                rule :@char 0
                flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(""","""                # the plan holds the «result destinations» once the check is done (15.10), so a result that no letter carries is a refusal before the call, and not work done for nobody
                if: answered != 0
                    if: Exchange\\arena_method_to_int\\returns_address(arena method) != 0
                        words@ := "its result is an address, which is nothing in another Thread"
                        return: Exchange\\served\\refused
                rule :@char 0
                flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(""")
r("""        arena_path_inputs_value_words:
            arena :@KernelArena
            @KernelLmx: path inputs
            value :@StaticValue
""","""        arena_type_to_int:
            arena :@KernelArena
            type :@KernelLmx
            return: int
            # whether an address of the TYPE goes with a letter: of a Structure or of a Thread
            travels:
                if: type = Types\\arena_to_ref_lmx\\thread_pointer(arena)
                    return: 1
                aimed :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena type)
                if: aimed = 0
                    return: 0
                return: (cast: (int) (Walk\\arena_type_to_int\\link(arena aimed) != 0 || Walk\\arena_type_to_int\\structure(arena aimed) != 0))
        ---
        arena_method_to_int:
            arena :@KernelArena
            method :@KernelLmx
            return: int
            # whether the group of the method describes a result that is an address no letter carries
            returns_address:
                signed :size_t 0U
                signs :@ExpressionSign Operations\\arena_to_ref_sign\\table(arena @signed)
                state :@InterpreterState (cast: (@InterpreterState) Memory\\count_size\\allocate(1U sizeof(InterpreterState)))
                found :int 0
                if: signs != 0 && state != 0
                    state\\arena := arena
                    state\\list := Operations\\arena_signs_count_to_ref_list\\open(arena signs signed)
                    cells :@@ (cast: (@@) method\\parent\\storage)
                    at :size_t 0U
                    while: state\\list != 0 && at < length(method\\parent)
                        name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: name != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena name "return") != 0
                            described :@KernelLmx (cast: (@KernelLmx) cells[at])
                            if: length(described) = 1U
                                type :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) described\\storage))
                                if: type != 0
                                    found := (cast: (int) (Interpreter\\state_type_to_int\\pointered(state type) != 0 && Exchange\\arena_type_to_int\\travels(arena type) = 0))
                        at := at + 1U
                    if: state\\names != 0
                        Walk\\state_to_int\\release(state\\names)
                    if: state\\list != 0
                        Operations\\list_to_int\\release(state\\list)
                Memory\\address\\free(state)
                Memory\\address\\free(signs)
                return: found
        ---
        arena_path_inputs_value_words:
            arena :@KernelArena
            @KernelLmx: path inputs
            value :@StaticValue
            # 1 where the value goes back by a letter
            answered :int
""")
r("called(arena path inputs value @words)","called(arena path inputs value (cast: (int) (wait@ != 0ULL)) @words)")
r("called(arena ask\\path inputs value @words)","called(arena ask\\path inputs value 0 @words)")
open(p,'w',encoding='utf-8').write(t); print('exchange laid')

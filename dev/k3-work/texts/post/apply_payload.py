# apply_payload.py FILE: the values of a throw in the letter of a failure (15.11.2); exchange.lm2, after the Array as a result (3ebe99486)
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n,c=1):
    global t
    assert t.count(o)==c,(t.count(o),o[:90]); t=t.replace(o,n)
# one rule for a value that leaves its Thread
a=t.index("                        # an address of this Thread is nothing in another one, but that of a Structure"); b=t.index("                        if: record = 0\n                            outcome := Exchange\\served\\refused\n",a)
t=t[:a]+"                        record := Exchange\\arena_state_value_to_ref_byte\\travelled(arena state value)\n"+t[b:]
r("""        arena_asker_wait_value:
            arena :@KernelArena
""","""        arena_state_value_to_ref_byte:
            arena :@KernelArena
            state :@InterpreterState
            value :@StaticValue
            return: @byte
            # A VALUE THAT LEAVES ITS THREAD, a result or one that was thrown, as a record in the arena of state, which is the letter's: a number as it is; an Array, a text among them, by a copy, for the value holds the address of
            # its header; the address of a Structure as a copy of it, and that of a Thread as it is. Any other address of this Thread is nothing in another one: 0
            travelled:
                if: Walk\\arena_type_to_int\\array(arena value\\type) != 0
                    return: Exchange\\source_destination_value_to_ref_byte\\carried(arena state\\arena (cast: (@KernelLmx) (cast: (uintptr_t) value\\magnitude)))
                if: Interpreter\\state_type_to_int\\pointered(state value\\type) = 0
                    return: Interpreter\\state_type_value_to_ref_byte\\record(state value\\type value)
                if: Exchange\\arena_type_to_int\\travels(arena value\\type) != 0
                    return: Exchange\\source_destination_value_to_ref_byte\\carried(arena state\\arena (cast: (@KernelLmx) (cast: (uintptr_t) value\\magnitude)))
                return: 0
        ---
        arena_donor_values_to_ref_lmx:
            @KernelArena: arena donor
            values :@KernelLmx
            return: @KernelLmx
            # the values of a throw in their order, for the letter; 0 where one of them cannot leave its Thread, or memory is short
            thrown:
                count :size_t 0U
                if: values != 0
                    count := length(values)
                made :@KernelLmx Graph\\arena_parent_count\\create(donor 0 count)
                state :@InterpreterState (cast: (@InterpreterState) Memory\\count_size\\allocate(1U sizeof(InterpreterState)))
                value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
                if: state = 0 || value = 0
                    made := 0
                if: made != 0 && count != 0U
                    state\\arena := donor
                    from :@@ (cast: (@@) values\\storage)
                    into :@@ (cast: (@@) made\\storage)
                    at :size_t 0U
                    while: made != 0 && at < count
                        held :@byte (cast: (@byte) from[at])
                        kind :@KernelLmx Records\\value\\type_of(held)
                        record :@byte 0
                        if: Walk\\arena_type_to_int\\array(arena kind) != 0
                            record := Exchange\\source_destination_value_to_ref_byte\\carried(arena donor (cast: (@KernelLmx) held))
                        else:
                            if: Interpreter\\state_record_value_to_int\\loaded(state held value) = 0
                                record := Exchange\\arena_state_value_to_ref_byte\\travelled(arena state value)
                        into[at] := (cast: (@) record)
                        if: record = 0
                            made := 0
                        at := at + 1U
                Memory\\address\\free(value)
                Memory\\address\\free(state)
                return: made
        ---
        arena_asker_wait_value:
            arena :@KernelArena
""")
t=t.replace("arena_method_inputs_value_words","arena_method_inputs_value_words_thrown")
r("""            words :@@char
            return: int
            # THE ONE CALL of a letter""","""            words :@@char
            # where it is not 0: the values of a failure that left the method
            thrown :@@KernelLmx
            return: int
            # THE ONE CALL of a letter""")
r("\\run(arena group method inputs value @rule 1)","\\run(arena group method inputs value @rule 1 thrown)")
r("(cast: (int) (wait@ != 0ULL)) 0 @words)","(cast: (int) (wait@ != 0ULL)) 0 @words @thrown)")
r("slot@) values value 0 0 @words)","slot@) values value 0 0 @words 0)")
r("ask\\handler whole value 0 1 @words)","ask\\handler whole value 0 1 @words 0)")
r("inputs value 0 (cast: (int) (ask\\handler != 0)) @words)","inputs value 0 (cast: (int) (ask\\handler != 0)) @words 0)")
r("                answer :int Exchange\\arena_method_inputs_value_words_thrown","                thrown :@KernelLmx 0\n                answer :int Exchange\\arena_method_inputs_value_words_thrown")
r("value\\rule handles path)","value\\rule handles path thrown)")
r("            name :@char\n            @KernelLmx: handles path\n","            name :@char\n            @KernelLmx: handles path thrown\n")
r("""                    pair :@KernelLmx Graph\\arena_parent_count\\create(donor 0 2U)
                    if: pair != 0
""","""                    pair :@KernelLmx Graph\\arena_parent_count\\create(donor 0 2U)
                    given :@KernelLmx Exchange\\arena_donor_values_to_ref_lmx\\thrown(arena donor thrown)
                    if: given = 0
                        Ownership\\arena\\release(donor)
                        if: Exchange\\arena_from_to_wait_words\\refused(arena me asker wait "the method threw a value that no letter carries") != 0
                            return: Exchange\\served\\memory
                        return: Exchange\\served\\done
                    if: pair != 0
""")
r("[1] := (cast: (@) Graph\\arena_parent_count\\create(donor 0 0U))","[1] := (cast: (@) given)")
open(p,'w',encoding='utf-8').write(t); print('laid')

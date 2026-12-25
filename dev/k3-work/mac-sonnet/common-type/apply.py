# apply.py KERNELFOLDER, interpreter.lm2, over 217 (9685b27632). NOT PROVEN yet.
# `T :lmx` of a call is the common TYPE of the arguments at all the group's inputs of the TYPE T, as the translator has it: the typed arguments' (C's common TYPE of two
# machine numbers), else the written numbers' (LMX_semantics, the operator forms: «It infers a common type from the available operands using the usual rules, including
# literal conversions»; :448 «under the common operation-type rules»). The interpreter took each input's own, and the first argument's for a block `T: a b c`.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('interpreter.lm2', '''        # the names of a block whose head is an Array TYPE, each with its written list, with another Array, or with nothing
        state_holder_type_to_int:''', '''        # the TYPE that the arguments at the group's inputs of the TYPE label give together: the typed ones', else the written numbers'; 0 where none stands at such an input,
        # or they have no common TYPE
        state_group_label_from_count_present_to_ref_lmx:
            state :@InterpreterState
            group :@KernelLmx
            label :@KernelLmx
            from :size_t
            count :size_t
            present :@byte
            return: @KernelLmx
            common:
                arena :@KernelArena state\\arena
                joining :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: joining = 0 || label = 0
                    return: 0
                cells :@@ (cast: (@@) group\\storage)
                typed :@KernelLmx 0
                bare :@KernelLmx 0
                over :size_t 0U
                while: over < length(group)
                    names_of :@KernelLmx 0
                    alone :@KernelLmx 0
                    if: Builder\\list_place_to_int\\cell(state\\list cells + over) = Builder\\cells\\declaration
                        declared :@KernelLmx 0
                        head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + over @declared)
                        if: head = label
                            alone := declared
                        ---
                    else:
                        if: Printer\\arena_place\\field(arena cells + over) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + over) = label
                            names_of := (cast: (@KernelLmx) (cells + over)@)
                        ---
                    one :size_t 0U
                    of_one :size_t 0U
                    if: alone != 0
                        of_one := 1U
                    else:
                        if: names_of != 0
                            of_one := length(names_of)
                        ---
                    while: one < of_one
                        name :@KernelLmx alone
                        if: names_of != 0
                            name := Interpreter\\state_block_to_ref_lmx\\named(state (cast: (@@) names_of\\storage) + one)
                        if: name != 0
                            position :size_t Interpreter\\state_group_label_to_size_t\\position(state group name)
                            if: position < count && (present = 0 || present[position] != 0)
                                value :@StaticValue state\\values + from + position
                                if: value\\type != 0
                                    typed := Walk\\state_auto_common_to_ref_lmx\\merged(joining typed value\\type)
                                    if: typed = 0
                                        return: 0
                                    ---
                                else:
                                    if: value\\floating = 0
                                        bare := Walk\\state_auto_common_to_ref_lmx\\merged(joining bare Static\\arena_negative_magnitude_to_ref_lmx\\holding(arena value\\negative value\\magnitude))
                                    ---
                                ---
                            ---
                        one := one + 1U
                    over := over + 1U
                if: typed != 0
                    return: typed
                return: bare
        ---
        # the names of a block whose head is an Array TYPE, each with its written list, with another Array, or with nothing
        state_holder_type_to_int:''')
# the marker's record, declared where the marker stands, before the inputs of its TYPE take their values
lay('interpreter.lm2', '''                    if: what = Builder\\cells\\declaration && marker = 0
''', '''                    if: what = Builder\\cells\\declaration && marker != 0
                        of_call :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        joined :@KernelLmx Interpreter\\state_group_label_from_count_present_to_ref_lmx\\common(state group of_call from count present)
                        if: joined != 0
                            lmx_type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                            joined_record :@byte Records\\arena_description_source\\write(arena lmx_type (cast: (@) @joined))
                            if: joined_record != 0
                                declared_flow :int Interpreter\\state_slot_name_record_to_int\\declare(state cells + at of_call joined_record)
                                if: declared_flow != Interpreter\\flows\\next
                                    return: declared_flow
                                ---
                            ---
                        ---
                    if: what = Builder\\cells\\declaration && marker = 0
''')
lay('interpreter.lm2', '''                    kind := given\\type
''', '''                    kind := given\\type
                    # the TYPE of the call, where its arguments gave one together
                    told_alone :@@ Interpreter\\frame_name_to_ref_ref\\place(state\\arena state\\frame head)
                    if: told_alone != 0
                        kind := (cast: (@@KernelLmx) told_alone@)@
                    ---
''')
lay('interpreter.lm2', '''                            marker_word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
''', '''                            marker_word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                            told_block :@@ Interpreter\\frame_name_to_ref_ref\\place(arena state\\frame marker_word)
                            if: told_block != 0
                                of_block := (cast: (@@KernelLmx) told_block@)@
                            ---
''')
print('common-type laid')

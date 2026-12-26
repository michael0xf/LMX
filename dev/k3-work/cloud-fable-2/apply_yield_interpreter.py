#!/usr/bin/env python3
# `yield` in the interpreter (html/LMX_semantics.en.md #suspension; FROM-OPUS.md, 26 December 12:51, condition 6: «the interpreter gives the same answers on the same rows;
# where it is not written yet, the same words of refusal»). After apply_restart.py, apply_labels.py and apply_yield.py:
#     python3 -I apply_yield_interpreter.py TREE
# Every place is found by its text and must stand there once: where it does not, the script stops and nothing of that file is written.
import sys, pathlib
TREE = pathlib.Path(sys.argv[1]); K = TREE/'lmx-dev/kernel-3/kernel'


class File:
    def __init__(self, path):
        self.path = path
        raw = path.read_bytes()
        self.nl = '\r\n' if b'\r\n' in raw else '\n'
        self.s = raw.decode('utf-8').replace('\r\n', '\n')

    def once(self, old):
        assert self.s.count(old) == 1, (self.path.name, self.s.count(old), old[:90])

    def before(self, mark, add):
        self.once(mark)
        self.s = self.s.replace(mark, add + mark)

    def after(self, mark, add):
        self.once(mark)
        self.s = self.s.replace(mark, mark + add)

    def swap(self, old, new):
        self.once(old)
        self.s = self.s.replace(old, new)

    def write(self):
        self.path.write_bytes(self.s.replace('\n', self.nl).encode('utf-8'))


# ---------------------------------------------------------------- the records
f = File(K/'layout.lm2')
f.after('''            flow_label :@KernelLmx
''', '''            # `yield` (LMX_semantics #suspension): the list that the statement which suspends the running activation stands in and its number there; the list and the number
            # that an activation which goes on is led to, 0 once it is reached; and the `yield` that was last asked whether the slice writes it
            yield_list :@KernelLmx
            yield_at :size_t
            seek_list :@KernelLmx
            seek_at :size_t
            yield_checked :@@
''')
f.after('''            suspended :@
''', '''            # the same for the activations that the interpreter runs (kernel/interpreter.lm2 state_method_to_ref_lmx_yield): a list of its own, for a frame of the interpreter
            # and the words of a compiled method are not one record
            producers :@
''')
f.write()

f = File(K/'arena.lm2')
f.after(r'''                arena\suspended := 0
''', r'''                arena\producers := 0
''')
f.write()

f = File(K/'collection.lm2')
f.after(r'''                        if: arena\suspended != 0 && state_value_ref_to_int\push(state (cast: (@) arena\suspended)) != 0
                            return: 1
''', r'''                        if: arena\producers != 0 && state_value_ref_to_int\push(state (cast: (@) arena\producers)) != 0
                            return: 1
''')
f.write()
print('applied yield in the interpreter: layout.lm2 arena.lm2 collection.lm2')

# ---------------------------------------------------------------- the walk: what the slice does not write, asked by the interpreter in the translator's sentences
w = File(K/'walk.lm2')
w.before('''        state_whole_to_int:
''', r'''        state_stage_to_ref_char_yield:
            state :@WalkState
            stage :int
            return: @char
            # what the first slice of `yield` does not write, asked of the statement that state stands at (its method, its group, the list and the number of the statement): the
            # sentence of the refusal, 0 where the slice writes it. They are the sentences and the order of the translator's writer of the statement
            # (state_slot_indent_text_to_int_yield written); the interpreter asks here, so that both roads refuse alike. Stage 1 is what the writer asks before the TYPE of the
            # value, stage 2 what it asks after
            unwritten:
                arena :@KernelArena state\arena
                if: stage = 1
                    if: Walk\state_list_word_to_int_yield\holds(state state\method "catch") != 0
                        return: "A `yield` in a method that holds a `catch:` is not written yet."
                    if: Walk\state_list_word_to_int_yield\holds(state state\method "context") != 0
                        return: "A `yield` in a method that has to do with a `context:` place is not written yet."
                    owning :@KernelLmx state\group
                    while: owning != 0
                        owned :@@ (cast: (@@) owning\storage)
                        owned_at :size_t 0U
                        if: owning\parent = 0
                            owned_at := state\arena\system_end
                        while: owned_at < length(owning)
                            if: Printer\arena_place\field(arena owned + owned_at) = Printer\field\frame && Names\arena_slot\lookup(arena owned + owned_at) != 0 && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena owned + owned_at) "context") != 0
                                return: "A `yield` in a method that has to do with a `context:` place is not written yet."
                            owned_at := owned_at + 1U
                        owning := owning\parent
                    # the regions around the statement
                    level :@KernelLmx state\list
                    while: level != state\method
                        above :@KernelLmx level\parent
                        if: above = 0
                            return: "A `yield` of this form is not written yet."
                        cells :@@ (cast: (@@) above\storage)
                        at :size_t 0U
                        while: at < length(above) && (cast: (@byte) cells[at]) != (cast: (@byte) level)
                            at := at + 1U
                        if: at = length(above)
                            return: "A `yield` of this form is not written yet."
                        head :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                        if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && (head = 0 || Printer\arena_name_word\equals(arena head "while") = 0)
                            return: "A `yield` in the body of `for:`, `each:` or `until:` is not written yet."
                        level := above
                    kept_list :@KernelLmx state\list
                    state\list := state\method
                    whole :int Walk\state_whole_to_int\loop(state)
                    state\list := kept_list
                    if: whole != 0
                        return: "A `yield` in the body of `for:`, `each:` or `until:` is not written yet."
                    return: 0
                # the places that the method names
                room :size_t 256U
                found :@@ (cast: (@@) Memory\count_size\allocate(room sizeof(@)))
                if: found = 0
                    return: "A `yield` in a method of so many names is not written yet."
                count :size_t 0U
                if: Walk\state_list_found_room_count_to_int_yield\gathered(state state\method found room @count) != 0
                    Memory\address\free(found)
                    return: "A `yield` in a method of so many names is not written yet."
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                kept_rule :@char state\rule
                said :@char 0
                each :size_t 0U
                while: said = 0 && each < count
                    cell :@@ (cast: (@@) found[each])
                    met :c.NameHit sys.c\zero(c.NameHit)
                    shape :int 0
                    state\wanted := Walk\state_slot_shape_to_ref_lmx_yield\named(state cell @shape)
                    hit :int 0
                    if: state\wanted != 0
                        hit := Walk\state_into_to_int\find(state @met)
                    if: hit != 0
                        if: met\place != 1 && (met\place != 2 || met\owner != state\group)
                            said := "A `yield` in a method that names a place of an owner above its group is not written yet."
                            break
                        if: shape = 1
                            said := "A `yield` in a method that takes the address of one of its places is not written yet."
                            break
                        if: shape != 0 || hit != 1 || met\unknown != 0 || met\type = 0 || Types\arena_type_to_int\scalar(arena met\type) = 0
                            said := "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet."
                            break
                        if: met\place = 1 && met\owner != 0 && met\owner != state\method && met\owner\parent != 0
                            inner_list :@KernelLmx state\list
                            inner_index :size_t state\index
                            hidden :c.NameHit sys.c\zero(c.NameHit)
                            state\list := met\owner\parent
                            state\index := Records\arena_list_child_to_size_t\position(arena met\owner\parent met\owner)
                            outer_hit :int Walk\state_into_to_int\find(state @hidden)
                            state\list := inner_list
                            state\index := inner_index
                            if: outer_hit != 0 && (hidden\place = 1 || (hidden\place = 2 && hidden\owner = state\group))
                                said := "A `yield` where a local hides a place of the same name is not written yet."
                                break
                    each := each + 1U
                Memory\address\free(found)
                state\wanted := kept_wanted
                state\found := kept_found
                state\rule := kept_rule
                return: said
        ---
''')
w.write()
print('applied yield in the interpreter: walk.lm2')

# ---------------------------------------------------------------- the interpreter
i = File(K/'interpreter.lm2')

# 1. the flow of a `yield`
i.after('''            retried_to :int 16
''', '''            # `yield`: the activation is suspended; the flow goes out through its blocks, whose places stay, to the call, which keeps the frame and answers the value
            yielded :int 17
''')

# 2. the statement
i.before(r'''                if: what = Builder\cells\word_if
                    return: branched()
''', r'''                if: word != 0 && Printer\arena_place\field(arena slot) = Printer\field\frame && Printer\arena_name_word\equals(arena word "yield") != 0 && Interpreter\state_name_to_ref_lmx\modeled(state word) = 0
                    return: yielding()
''')
i.before(r'''            # `return: x` — x converted into the TYPE the method's group describes
            answered:
''', r'''            # `yield: x` (LMX_semantics #suspension: «`yield` returns a produced value while suspending its activation»): x is converted into the TYPE that the group of the
            # method describes, as the x of `return: x` is, and the activation is suspended where it stands. What the translator's first slice does not write is refused here
            # in its sentences and in its order (walk.lm2 state_stage_to_ref_char_yield unwritten)
            yielding:
                arena :@KernelArena state\arena
                code :@KernelLmx state\running_block
                if: state\frame = 0 || state\frame\rooted != 0 || state\frame\block != 0 || state\running_method = 0 || code = 0
                    return: Interpreter\state_rule_to_int\refuse(state "A `yield` outside the code of a method is not written yet.")
                stands :@@ (cast: (@@) code\storage)
                if: slot < stands || slot >= stands + length(code) || length((cast: (@KernelLmx) slot@)) != 1U
                    return: Interpreter\state_rule_to_int\refuse(state "A `yield` of this form is not written yet.")
                if: state\yield_checked != slot
                    walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                    if: walking = 0
                        return: Interpreter\flows\memory
                    kept_method :@KernelLmx walking\method
                    kept_group :@KernelLmx walking\group
                    kept_list :@KernelLmx walking\list
                    kept_index :size_t walking\index
                    walking\method := state\running_method
                    walking\group := state\frame\group
                    walking\list := code
                    walking\index := (cast: (size_t) (slot - stands))
                    said :@char Walk\state_stage_to_ref_char_yield\unwritten(walking 1)
                    if: said = 0 && state\frame\type = 0
                        said := "yield: value in a method whose group describes no result"
                    if: said = 0 && Types\arena_type_to_int\scalar(arena state\frame\type) = 0
                        said := "A `yield` of a value that is no scalar of a system TYPE is not written yet."
                    if: said = 0
                        said := Walk\state_stage_to_ref_char_yield\unwritten(walking 2)
                    walking\method := kept_method
                    walking\group := kept_group
                    walking\list := kept_list
                    walking\index := kept_index
                    if: said != 0
                        return: Interpreter\state_rule_to_int\refuse(state said)
                    state\yield_checked := slot
                flow :int answered()
                if: flow != Interpreter\flows\returned
                    return: flow
                state\yield_list := code
                state\yield_at := (cast: (size_t) (slot - stands))
                return: Interpreter\flows\yielded
''')

# 3. an activation that goes on is led to the statement after its `yield`
i.after(r'''                whole :int Interpreter\state_structure_to_int\until_whole(state code)
''', r'''                # an activation that goes on (LMX_semantics #suspension) is led to the statement after its `yield`: in the list of that statement the walk begins after it; in a
                # list around it, at the statement that holds it, whose condition is not asked again
                if: state\seek_list != 0
                    if: state\seek_list = code
                        at := state\seek_at + 1U
                        state\seek_list := 0
                    else:
                        leading :@KernelLmx state\seek_list
                        while: leading != 0 && leading\parent != code
                            leading := leading\parent
                        if: leading = 0
                            state\seek_list := 0
                            return: Interpreter\state_rule_to_int\refuse(state "the statement that a suspended activation goes on after is not found")
                        at := Records\arena_list_child_to_size_t\position(state\arena code leading)
                        if: at < length(code) && Builder\list_place_to_int\cell(state\list cells + at) = Builder\cells\word_else
                            taken := 0
''')
i.swap(r'''                                if: round != Interpreter\flows\next && round != Interpreter\flows\continued
                                    return: round
''', r'''                                if: round = Interpreter\flows\yielded
                                    return: Interpreter\state_rule_to_int\refuse(state "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
                                if: round != Interpreter\flows\next && round != Interpreter\flows\continued
                                    return: round
''')
i.before(r'''                    if: whole != 0 && flow = Interpreter\flows\redone
''', r'''                    if: whole != 0 && flow = Interpreter\flows\yielded
                        return: Interpreter\state_rule_to_int\refuse(state "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
''')

# 4. `if:` and `while:` on the way to that statement: the condition is not asked
i.swap(r'''                    return: Interpreter\state_rule_to_int\refuse(state "an if: of this form is not interpreted yet")
                cells :@@ (cast: (@@) holder\storage)
''', r'''                    return: Interpreter\state_rule_to_int\refuse(state "an if: of this form is not interpreted yet")
                cells :@@ (cast: (@@) holder\storage)
                # on the way to the statement that a suspended activation goes on after: the branch was taken when it was suspended
                if: state\seek_list != 0
                    led :int Interpreter\state_slot_to_int\bodied(state cells + 1U)
                    state\taken := 1
                    return: led
''')
i.swap(r'''                while: 1
                    flow :int Interpreter\state_slot_to_int\computed(state cells)
                    if: flow != Interpreter\flows\next
                        return: flow
                    answer :@StaticValue state\answer
                    if: answer\floating = 3
''', r'''                while: 1
                    # on the way to the statement that a suspended activation goes on after, the round is the one it was suspended in: its condition is not asked again
                    led :int (cast: (int) (state\seek_list != 0))
                    flow :int Interpreter\flows\next
                    if: led = 0
                        flow := Interpreter\state_slot_to_int\computed(state cells)
                    if: flow != Interpreter\flows\next
                        return: flow
                    answer :@StaticValue state\answer
                    if: led = 0 && answer\floating = 3
''')
i.swap(r'''                    if: Interpreter\state_value_to_int\truth(state answer) = 0
                        return: Interpreter\flows\next
                    flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\bodied(state cells + 1U) named_loop 1)
''', r'''                    if: led = 0 && Interpreter\state_value_to_int\truth(state answer) = 0
                        return: Interpreter\flows\next
                    flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\bodied(state cells + 1U) named_loop 1)
''')

# 5. a block: one that a suspended activation stands in keeps its level and its places
i.swap(r'''            walked:
                flow :int Interpreter\state_frame_to_int\entered_block(state)
                if: flow != Interpreter\flows\next
                    return: flow
                kept_block :@KernelLmx state\running_block
                state\running_block := code
                flow := Interpreter\state_structure_to_int\statements(state code)
                state\running_block := kept_block
                Interpreter\state_frame_to_int\left_block(state)
                return: flow
''', r'''            walked:
                flow :int Interpreter\flows\next
                # a block that a suspended activation stands in has its level already
                if: state\seek_list = 0
                    flow := Interpreter\state_frame_to_int\entered_block(state)
                if: flow != Interpreter\flows\next
                    return: flow
                kept_block :@KernelLmx state\running_block
                state\running_block := code
                flow := Interpreter\state_structure_to_int\statements(state code)
                state\running_block := kept_block
                # the places of a block that the activation is suspended in stay with it
                if: flow != Interpreter\flows\yielded
                    Interpreter\state_frame_to_int\left_block(state)
                return: flow
''')

# 6. the other blocks and loops: a `yield` that comes out through them is not written
i.swap(r'''                    at := at + 1U
                Interpreter\state_frame_to_int\left_block(state)
                return: flow
            # the body of `if:`, `while:`, `for:`: a block is walked with a level of its own; one statement written on the line is performed as a statement
''', r'''                    at := at + 1U
                if: flow = Interpreter\flows\yielded
                    flow := Interpreter\state_rule_to_int\refuse(state "A `yield` of this form is not written yet.")
                Interpreter\state_frame_to_int\left_block(state)
                return: flow
            # the body of `if:`, `while:`, `for:`: a block is walked with a level of its own; one statement written on the line is performed as a statement
''')
i.swap(r'''                    at := at + 1U
                left :int Interpreter\state_frame_to_int\left_block(state)
                if: flow = Interpreter\flows\next
                    return: left
                return: flow
            looped:
''', r'''                    at := at + 1U
                if: flow = Interpreter\flows\yielded
                    flow := Interpreter\state_rule_to_int\refuse(state "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
                left :int Interpreter\state_frame_to_int\left_block(state)
                if: flow = Interpreter\flows\next
                    return: left
                return: flow
            looped:
''')
i.swap(r'''                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_slot_to_int\statement(state step)
                Interpreter\state_frame_to_int\left_block(state)
                return: flow
''', r'''                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_slot_to_int\statement(state step)
                if: flow = Interpreter\flows\yielded
                    flow := Interpreter\state_rule_to_int\refuse(state "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
                Interpreter\state_frame_to_int\left_block(state)
                return: flow
''')
i.swap(r'''                            if: ran >= Interpreter\flows\redone && ran <= Interpreter\flows\retried_to
                                state\flow_label := 0
''', r'''                            if: ran = Interpreter\flows\yielded
                                return: Interpreter\state_rule_to_int\refuse(state "A `yield` in a body handed to another method is not written yet.")
                            if: ran >= Interpreter\flows\redone && ran <= Interpreter\flows\retried_to
                                state\flow_label := 0
''')

# 7. the call: a suspended activation of the method goes on in its frame; an activation that suspends leaves its frame with the method
i.swap(r'''                    flow := Interpreter\state_group_same_from_count_to_int\described(state group same from count present)
''', r'''                    # a suspended activation of the method goes on: its frame as it stood, not the actuals of this call («A later caller of `next` does not replace them with its
                    # own dynamic context», LMX_semantics #suspension)
                    going_on :@KernelLmx Interpreter\state_method_to_ref_lmx_yield\kept(state method)
                    if: going_on != 0
                        flow := Interpreter\state_method_frame_to_int_yield\restored(state method frame)
                    else:
                        flow := Interpreter\state_group_same_from_count_to_int\described(state group same from count present)
''')
i.swap(r'''                    if: flow = Interpreter\flows\next && (caller != 0 || state\lettered != 0)
                        flow := Interpreter\state_group_method_from_count_to_int\by_row(state group method from count present)
                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_frame_method_to_int\at_call(state frame method)
''', r'''                    if: going_on = 0 && flow = Interpreter\flows\next && (caller != 0 || state\lettered != 0)
                        flow := Interpreter\state_group_method_from_count_to_int\by_row(state group method from count present)
                    if: going_on = 0 && flow = Interpreter\flows\next
                        flow := Interpreter\state_frame_method_to_int\at_call(state frame method)
''')
i.swap(r'''                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_group_method_to_int\started(state group method)
''', r'''                    if: going_on = 0 && flow = Interpreter\flows\next
                        flow := Interpreter\state_group_method_to_int\started(state group method)
''')
i.swap(r'''                        flow := Interpreter\state_structure_to_int\statements(state method)
                        state\running_method := kept_caller
                        state\running_block := kept_running
''', r'''                        flow := Interpreter\state_structure_to_int\statements(state method)
                        state\running_method := kept_caller
                        state\running_block := kept_running
                        state\seek_list := 0
                        # the activation is suspended: its frame stays with the method, and the call answers the value of the `yield`
                        if: flow = Interpreter\flows\yielded
                            flow := Interpreter\state_method_frame_to_int_yield\suspended(state method frame)
''')

# 8. the suspended activations
i.before(r'''        state_frame_to_int:
            state :@InterpreterState
            return: int
            # a block entered: its places are of its depth
''', r'''        # THE SUSPENDED ACTIVATIONS OF THE INTERPRETER (LMX_semantics #suspension: «The activation retains its inputs, namespace, and working values for resumption. They are neither
        # published into the graph nor reloaded from source on resumption»). What an activation retains is its frame. The record of the frame and its four rows by the number
        # of a place go into an Array of words of the arena, hung on the method (its occurrence in the graph of the Thread) by a link of the list that the field `producers`
        # of the arena holds: the method, the Array, the next link, and the Structure of the places, which the collector keeps with what its records hold. It is frame, not
        # graph. Word 0 of the Array is 1 while the activation stands suspended, 0 while it runs and after it has ended; words 1 and 2 are the list of its `yield` and the number
        # of that statement there; word 3 is how many places it has; then the record of the frame; then, for each place, the cell that declared it, its level, and its two marks.
        # The link stays with its method: a later activation takes the record of one that has ended
        state_method_to_ref_lmx_yield:
            state :@InterpreterState
            method :@KernelLmx
            return: @KernelLmx
            # the link of the method, 0 where it has none
            linked:
                link :@KernelLmx (cast: (@KernelLmx) state\arena\producers)
                while: link != 0
                    cells :@@ (cast: (@@) link\storage)
                    if: (cast: (@byte) cells[0]) = (cast: (@byte) method)
                        return: link
                    link := (cast: (@KernelLmx) cells[2])
                return: 0
            # the Array of the suspended activation of the method, 0 where none stands suspended
            kept:
                link :@KernelLmx Interpreter\state_method_to_ref_lmx_yield\linked(state method)
                if: link = 0
                    return: 0
                held :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) link\storage))[1])
                if: held = 0 || ((cast: (@size_t) held\storage))[0] = 0U
                    return: 0
                return: held
        ---
        state_method_frame_to_int_yield:
            state :@InterpreterState
            method :@KernelLmx
            frame :@InterpreterFrame
            return: int
            # the activation that runs in the frame is suspended: the frame goes into the Array of the method, made here where the method has none that holds it. The flow of a
            # result (the value of the `yield` stands in the state), or the refusal: two suspended activations of one occurrence are not written yet
            suspended:
                arena :@KernelArena state\arena
                header :size_t 4U
                record :size_t (sizeof(InterpreterFrame) + sizeof(size_t) - 1U) / sizeof(size_t)
                words :size_t header + record + frame\used * 4U
                link :@KernelLmx Interpreter\state_method_to_ref_lmx_yield\linked(state method)
                kept :@KernelLmx 0
                if: link != 0
                    kept := (cast: (@KernelLmx) ((cast: (@@) link\storage))[1])
                    if: kept != 0 && ((cast: (@size_t) kept\storage))[0] != 0U
                        return: Interpreter\state_rule_to_int\refuse(state "yield: the activation is not suspended: memory is short, or another activation of the same method is suspended already")
                if: kept = 0 || length(kept) < words
                    axes :@KernelLmx Arrays\rank_to_ref_lmx\axes(1U)
                    if: axes = 0
                        return: Interpreter\flows\memory
                    extents :@@ (cast: (@@) axes\storage)
                    extents[0] := (cast: (@) Arrays\to_ref_byte\open())
                    description :@KernelLmx Types\arena_element_axes\intern(arena Types\arena_to_ref_lmx\size(arena) axes)
                    if: description = 0
                        return: Interpreter\flows\memory
                    kept := Arrays\arena_description_parent_count_source\create(arena description 0 words 0)
                    if: kept = 0
                        return: Interpreter\flows\memory
                if: link = 0
                    link := RuntimeRecords\arena_parent_count\create_shape(arena, arena\root, 4U)
                    if: link = 0
                        return: Interpreter\flows\memory
                    fresh :@@ (cast: (@@) link\storage)
                    fresh[0] := (cast: (@) method)
                    fresh[2] := arena\producers
                    arena\producers := (cast: (@) link)
                hung :@@ (cast: (@@) link\storage)
                hung[1] := (cast: (@) kept)
                hung[3] := (cast: (@) frame\places)
                held :@size_t (cast: (@size_t) kept\storage)
                held[1] := (cast: (size_t) (cast: (uintptr_t) state\yield_list))
                held[2] := state\yield_at
                held[3] := frame\used
                Memory\destination_source_count\copy(held + header frame sizeof(InterpreterFrame))
                rows :@size_t held + header + record
                at :size_t 0U
                while: at < frame\used
                    rows[at * 4U] := (cast: (size_t) (cast: (uintptr_t) frame\declarers[at]))
                    rows[at * 4U + 1U] := (cast: (size_t) frame\level[at])
                    rows[at * 4U + 2U] := (cast: (size_t) frame\unmade[at])
                    rows[at * 4U + 3U] := (cast: (size_t) frame\opened[at])
                    at := at + 1U
                held[0] := 1U
                state\yield_list := 0
                return: Interpreter\flows\returned
            # the suspended activation of the method goes on in the frame given, which a call has just made: the frame takes what was kept, with rows of its own for the places,
            # and keeps the caller and the lexical owner of this call. The walk is led to the statement after the `yield`. The flow next, or memory
            restored:
                link :@KernelLmx Interpreter\state_method_to_ref_lmx_yield\linked(state method)
                kept :@KernelLmx Interpreter\state_method_to_ref_lmx_yield\kept(state method)
                if: link = 0 || kept = 0
                    return: Interpreter\state_rule_to_int\refuse(state "the statement that a suspended activation goes on after is not found")
                header :size_t 4U
                record :size_t (sizeof(InterpreterFrame) + sizeof(size_t) - 1U) / sizeof(size_t)
                held :@size_t (cast: (@size_t) kept\storage)
                places :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) link\storage))[3])
                used :size_t held[3]
                if: places = 0 || length(places) < used || length(places) = 0U
                    return: Interpreter\state_rule_to_int\refuse(state "the statement that a suspended activation goes on after is not found")
                room :size_t length(places)
                declarers :@@ (cast: (@@) Memory\count_size\allocate(room sizeof(@)))
                unmade :@byte (cast: (@byte) Memory\count_size\allocate(room 1U))
                level :@int (cast: (@int) Memory\count_size\allocate(room sizeof(int)))
                opened :@byte (cast: (@byte) Memory\count_size\allocate(room 1U))
                if: declarers = 0 || unmade = 0 || level = 0 || opened = 0
                    Memory\address\free(declarers)
                    Memory\address\free(unmade)
                    Memory\address\free(level)
                    Memory\address\free(opened)
                    return: Interpreter\flows\memory
                Memory\destination_value_count\fill(declarers 0 room * sizeof(@))
                Memory\destination_value_count\fill(unmade 0 room)
                Memory\destination_value_count\fill(level 0 room * sizeof(int))
                Memory\destination_value_count\fill(opened 0 room)
                Memory\address\free(frame\declarers)
                Memory\address\free(frame\unmade)
                Memory\address\free(frame\level)
                Memory\address\free(frame\opened)
                caller :@InterpreterFrame frame\caller
                owner :@InterpreterFrame frame\parent
                Memory\destination_source_count\copy(frame held + header sizeof(InterpreterFrame))
                frame\caller := caller
                frame\parent := owner
                frame\places := places
                frame\declarers := declarers
                frame\unmade := unmade
                frame\level := level
                frame\opened := opened
                frame\links := 0
                frame\link_count := 0U
                frame\link_room := 0U
                rows :@size_t held + header + record
                at :size_t 0U
                while: at < used
                    declarers[at] := (cast: (@) (cast: (uintptr_t) rows[at * 4U]))
                    level[at] := (cast: (int) rows[at * 4U + 1U])
                    unmade[at] := (cast: (uchar) rows[at * 4U + 2U])
                    opened[at] := (cast: (uchar) rows[at * 4U + 3U])
                    at := at + 1U
                state\seek_list := (cast: (@KernelLmx) (cast: (uintptr_t) held[1]))
                state\seek_at := held[2]
                held[0] := 0U
                return: Interpreter\flows\next
        ---
''')
i.write()
print('applied yield in the interpreter: interpreter.lm2')

# ---------------------------------------------------------------- the programs of the checks and their rows
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE/'yield-interpreter-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1].split('/')[-1]
    part = 'programs' if r.split('\t')[1].startswith('../programs/') else 'tests'
    if (HERE/'kernel-3'/part/f).is_file():
        (TREE/'lmx-dev/kernel-3'/part/f).write_bytes((HERE/'kernel-3'/part/f).read_bytes().replace(b'\r\n', b'\n'))
    assert (TREE/'lmx-dev/kernel-3'/part/f).is_file(), f
p = TREE/'tools/lmx_dev/acceptance_cases.tsv'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {l.split('\t')[0] for l in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('yield rows of the interpreter written:', len(rows))

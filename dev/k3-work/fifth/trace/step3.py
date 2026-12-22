# interpreter step 3: a frame for each activation, calls, `:=` and the steps, while, else
import io
def rd(p): return io.open(p,encoding='utf-8',newline='').read()
def wr(p,s): io.open(p,'w',encoding='utf-8',newline='').write(s)
F='dev/k3-work/fifth/kernel-3/kernel/'
s=rd(F+'interpreter.lm2')
threads=s[s.index("    # THE CHECKS OF A BUILD, in a Thread of their own"):]
head='''include: "<stddef.h>"

# THE INTERPRETER (dev/k3-work/fifth/INTERPRETER-SLICE1-20261222.md; LMX_semantics :1443, the `test` phase starts in the interpreter). One walk of a method's CODE. An
# activation is a group's frame (:328, :330): an ordinary Structure of places, each a {type value} record that the table names, in the arena of the interpreter's Thread,
# and the frame of the lexical owner that the call carries. What a cell is, is told by Builder (the translator's walk asks the same); an operation by the sign's row,
# its value by Static. The graph is read and never written. WRITTEN: integer inputs (an argument in order, else the active frame of the same group, else the declared
# source; a surplus argument is refused, :2644), integer places, the operations, `:=` and the compound and step forms, `if:`/`else:`, `while:` with break and
# continue, `return:`, calls by name and by path. Every other form is refused by its name, never passed over. No check stands but those of :1436-1437; the end of the
# C stack of a deep recursion is not measured yet (no door of the platform tells it)
Interpreter:
    import: @layout
    # what a step says: go on, the method returned, a refusal (its rule in the state), no memory, leave the loop, go to its next turn
    flows:
        next :int 0
        returned :int 1
        refused :int 2
        memory :int 3
        broken :int 4
        continued :int 5
    ---
    state_rule_to_int:
        state :@InterpreterState
        rule :@char
        return: int
        refuse:
            state\\rule := rule
            return: Interpreter\\flows\\refused
    ---
    # THE STACK OF VALUES, one for the run: an operation puts the values of its operands there and takes them back, and a call its arguments, so a visit allocates
    # nothing. It grows by a wider Array, so a place in it is told by its position, never by an address that a deeper step would outlive
    state_to_int:
        state :@InterpreterState
        return: int
        # room for two more above top; 0, or 1 where memory is short
        widened:
            if: state\\top + 2U <= state\\room
                return: 0
            wider :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(state\\room * 2U, sizeof(StaticValue)))
            if: wider = 0
                return: 1
            Memory\\destination_source_count\\copy(wider state\\values state\\top * sizeof(StaticValue))
            Memory\\address\\free(state\\values)
            state\\values := wider
            state\\room := state\\room * 2U
            return: 0
    ---
    # the place of a name in one frame: the address of its slot, 0 where there is none
    frame_name_to_ref_ref:
        arena :@KernelArena
        frame :@InterpreterFrame
        name :@KernelLmx
        return: @@
        place:
            slots :@@ (cast: (@@) frame\\places\\storage)
            at :size_t 0U
            while: at < frame\\used
                if: Names\\arena_slot\\lookup(arena slots + at) = name
                    return: slots + at
                at := at + 1U
            return: 0
    ---
    # the place of a name among the frames that the activation sees: its own, then those of its lexical owners; never a caller's (:1169)
    state_name_to_ref_ref:
        state :@InterpreterState
        name :@KernelLmx
        return: @@
        visible:
            at :@InterpreterFrame state\\frame
            while: at != 0
                found :@@ Interpreter\\frame_name_to_ref_ref\\place(state\\arena at name)
                if: found != 0
                    return: found
                at := at\\parent
            return: 0
        # where no frame holds the name, the declared source in the graph: a record of that name in the group of the activation or in an owner of it
        declared_in_graph:
            arena :@KernelArena state\\arena
            here :@KernelLmx state\\frame\\group
            while: here != 0
                cells :@@ (cast: (@@) here\\storage)
                at :size_t 0U
                while: at < length(here)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells + at) = name
                        return: cells + at
                    at := at + 1U
                here := here\\parent
            return: 0
    ---
    # the activation of a group among those the caller's lexical chain holds, 0 where it has none
    state_group_to_ref_InterpreterFrame:
        state :@InterpreterState
        group :@KernelLmx
        return: @InterpreterFrame
        active:
            at :@InterpreterFrame state\\frame
            while: at != 0 && at\\group != group
                at := at\\parent
            return: at
    ---
    # the Structure of that name that is a field of structure, 0 where there is none or more than one
    structure_name_to_ref_lmx:
        arena :@KernelArena
        structure :@KernelLmx
        name :@KernelLmx
        return: @KernelLmx
        field:
            cells :@@ (cast: (@@) structure\\storage)
            found :@KernelLmx 0
            at :size_t 0U
            while: at < length(structure)
                if: Names\\arena_slot\\lookup(arena cells + at) = name && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                    if: found != 0
                        return: 0
                    found := (cast: (@KernelLmx) cells[at])
                at := at + 1U
            return: found
    ---
    # a new place of the activation, declared by the cell at slot: the record takes the name and a slot; the places grow as they are reached. A declaration that is
    # reached again (the body of a loop) fills its own place again, whose address stays
    state_slot_name_record_to_int:
        state :@InterpreterState
        slot :@@
        name :@KernelLmx
        record :@byte
        return: int
        declare:
            arena :@KernelArena state\\arena
            frame :@InterpreterFrame state\\frame
            old :@@ (cast: (@@) frame\\places\\storage)
            found :@@ Interpreter\\frame_name_to_ref_ref\\place(arena frame name)
            if: found != 0
                position :size_t 0U
                while: old + position != found
                    position := position + 1U
                if: frame\\declarers[position] != (cast: (@) slot)
                    return: Interpreter\\state_rule_to_int\\refuse(state "a second place of one name in one method is not interpreted yet")
                held :@byte (cast: (@byte) found@)
                Memory\\destination_source_count\\copy(held record Types\\item\\bytes(Records\\value\\type_of(held)))
                return: Interpreter\\flows\\next
            if: Names\\arena_address_record\\bind(arena record name) != 0
                return: Interpreter\\flows\\memory
            if: frame\\used = length(frame\\places)
                wider :@KernelLmx Graph\\arena_parent_count\\create(arena 0 frame\\used * 2U)
                more :@@ (cast: (@@) Memory\\count_size\\allocate(frame\\used * 2U, sizeof(@)))
                if: wider = 0 || more = 0
                    Memory\\address\\free(more)
                    return: Interpreter\\flows\\memory
                fresh :@@ (cast: (@@) wider\\storage)
                at :size_t 0U
                while: at < frame\\used
                    fresh[at] := old[at]
                    more[at] := frame\\declarers[at]
                    at := at + 1U
                Memory\\address\\free(frame\\declarers)
                frame\\declarers := more
                frame\\places := wider
            slots :@@ (cast: (@@) frame\\places\\storage)
            slots[frame\\used] := record
            frame\\declarers[frame\\used] := (cast: (@) slot)
            frame\\used := frame\\used + 1U
            return: Interpreter\\flows\\next
    ---
    # value converted into the integer TYPE of a place and written there, the low bits kept (:209)
    state_record_value_to_int:
        state :@InterpreterState
        record :@byte
        value :@StaticValue
        return: int
        stored:
            arena :@KernelArena state\\arena
            type :@KernelLmx Records\\value\\type_of(record)
            if: Static\\arena_type_to_int\\scalar(arena type) = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a write into a place of this TYPE is not interpreted yet")
            if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena) && value\\magnitude > 1ULL
                return: Interpreter\\state_rule_to_int\\refuse(state "a write into a place of this TYPE is not interpreted yet")
            width :size_t Types\\item\\bytes(type)
            ulonglong: bits := Static\\arena_type_negative_magnitude_to_ulonglong\\bits(arena type value\\negative value\\magnitude)
            byte_value :uchar (cast: (uchar) bits)
            short_value :ushort (cast: (ushort) bits)
            int_value :uint (cast: (uint) bits)
            source :@byte (cast: (@byte) @bits)
            if: width = sizeof(uchar)
                source := (cast: (@byte) @byte_value)
            if: width = sizeof(ushort)
                source := (cast: (@byte) @short_value)
            if: width = sizeof(uint)
                source := (cast: (@byte) @int_value)
            Memory\\destination_source_count\\copy(record source width)
            return: Interpreter\\flows\\next
    ---
    # value converted into an integer TYPE, the low bits kept (:209), and put into a record of its own; 0 where the TYPE takes no integer or memory is short
    state_type_value_to_ref_byte:
        state :@InterpreterState
        type :@KernelLmx
        value :@StaticValue
        return: @byte
        record:
            arena :@KernelArena state\\arena
            if: type = 0 || Static\\arena_type_to_int\\scalar(arena type) = 0
                return: 0
            return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)
    ---
    state_slot_to_int:
        state :@InterpreterState
        slot :@@
        return: int
        # one cell of CODE
        statement:
            arena :@KernelArena state\\arena
            word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            if: word != 0 && Printer\\arena_name_word\\equals(arena word "break") != 0
                return: Interpreter\\flows\\broken
            if: word != 0 && Printer\\arena_name_word\\equals(arena word "continue") != 0
                return: Interpreter\\flows\\continued
            what :int Builder\\list_place_to_int\\cell(state\\list slot)
            if: what = Builder\\cells\\declaration
                return: declared()
            if: what = Builder\\cells\\word_if
                return: branched()
            if: what = Builder\\cells\\word_while
                return: looped()
            if: what = Builder\\cells\\word_return
                return: answered()
            if: what = Builder\\cells\\call
                return: called()
            if: what = Builder\\cells\\operation
                if: Printer\\arena_name_word\\equals(arena word "\\\\") != 0
                    return: called()
                if: Printer\\arena_name_word\\equals(arena word "var++") != 0 || Printer\\arena_name_word\\equals(arena word "++var") != 0 || Printer\\arena_name_word\\equals(arena word "var--") != 0 || Printer\\arena_name_word\\equals(arena word "--var") != 0
                    return: stepped()
                size :size_t length(word)
                first :char ((cast: (@char) word\\storage))[0]
                if: ((cast: (@char) word\\storage))[size - 1U] = '=' && Printer\\arena_name_word\\equals(arena word "==") = 0 && Printer\\arena_name_word\\equals(arena word "!=") = 0 && Printer\\arena_name_word\\equals(arena word "<=") = 0 && Printer\\arena_name_word\\equals(arena word ">=") = 0
                    return: assigned()
            return: Interpreter\\state_rule_to_int\\refuse(state "a statement of this form is not interpreted yet")
        # the integer of the expression at slot, in the state's answer
        computed:
            arena :@KernelArena state\\arena
            what :int Builder\\list_place_to_int\\cell(state\\list slot)
            if: what = Builder\\cells\\value
                held :@byte (cast: (@byte) slot@)
                answer :@StaticValue state\\answer
                if: Records\\value\\type_of(held) = Types\\arena_to_ref_lmx\\name(arena)
                    named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                    if: found = 0
                        found := Interpreter\\state_name_to_ref_ref\\declared_in_graph(state named)
                    if: found = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")
                    # a place is a record that bears the declared name: its TYPE and its number (a numeral of the graph, which bears its digits, is read as the builder reads it)
                    answer\\floating := 0
                    answer\\exponent := 0
                    Static\\arena_record_result_to_int\\literal(arena (cast: (@byte) found@) answer)
                else:
                    Fold\\list_slot_value_to_int\\known(state\\list slot answer)
                if: answer\\state != Static\\states\\known || answer\\floating != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a value that is no integer is not interpreted yet")
                return: Interpreter\\flows\\next
            if: what = Builder\\cells\\block
                group :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(group) != 1U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a group of several expressions has no one value")
                return: Interpreter\\state_slot_to_int\\computed(state (cast: (@@) group\\storage))
            if: what = Builder\\cells\\call
                return: called()
            if: what = Builder\\cells\\operation
                return: operated()
            return: Interpreter\\state_rule_to_int\\refuse(state "an expression of this form is not interpreted yet")
        # the operands are obtained and then the operation is made, in no order that the language promises; && and || do not read the right operand where the left one decides, as in C
        operated:
            arena :@KernelArena state\\arena
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            cells :@@ (cast: (@@) holder\\storage)
            name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
            if: Printer\\arena_name_word\\equals(arena name "\\\\") != 0
                return: called()
            code :int Static\\arena_name_to_int\\operator(arena name)
            if: code = Static\\operators\\none || length(holder) > 2U
                return: Interpreter\\state_rule_to_int\\refuse(state "an operation of this sign is not interpreted yet")
            sign :@ExpressionSign Operations\\list_name_to_ref_sign\\row(state\\list name)
            if: Interpreter\\state_to_int\\widened(state) != 0
                return: Interpreter\\flows\\memory
            at :size_t state\\top
            state\\top := at + 2U
            flow :int Interpreter\\state_slot_to_int\\computed(state cells)
            if: flow = Interpreter\\flows\\next
                Memory\\destination_source_count\\copy(state\\values + at, state\\answer, sizeof(StaticValue))
                left :@StaticValue state\\values + at
                decided :int 0
                if: code = Static\\operators\\logical_and && left\\magnitude = 0ULL
                    decided := 1
                if: code = Static\\operators\\logical_or && left\\magnitude != 0ULL
                    decided := 1
                if: decided != 0
                    value :@StaticValue state\\answer
                    value\\state := Static\\states\\known
                    value\\negative := 0
                    value\\magnitude := (cast: (ulonglong) (left\\magnitude != 0ULL))
                    value\\type := 0
                    value\\floating := 0
                    value\\exponent := 0
                else:
                    if: length(holder) = 2U
                        flow := Interpreter\\state_slot_to_int\\computed(state cells + 1U)
                        if: flow = Interpreter\\flows\\next
                            Memory\\destination_source_count\\copy(state\\values + at + 1U, state\\answer, sizeof(StaticValue))
                    if: flow = Interpreter\\flows\\next
                        other :@StaticValue 0
                        if: length(holder) = 2U
                            other := state\\values + at + 1U
                        if: Static\\arena_sign_left_right_result_to_int\\applied(arena sign state\\values + at, other, state\\answer) != Static\\outcomes\\known
                            flow := Interpreter\\state_rule_to_int\\refuse(state "an operation with no value")
            state\\top := at
            return: flow
        # a call: by the name of a method that the lexical owners hold, or by a path whose last step is the call. The arguments are obtained in the caller's frame and
        # stand on the stack while the method's frame opens
        called:
            arena :@KernelArena state\\arena
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            actuals :@KernelLmx holder
            callee :@KernelLmx 0
            here :@KernelLmx state\\frame\\group
            if: Printer\\arena_name_word\\equals(arena word "\\\\") != 0
                steps :@@ (cast: (@@) holder\\storage)
                if: length(holder) < 2U || Printer\\arena_place\\field(arena steps + length(holder) - 1U) != Printer\\field\\frame
                    return: Interpreter\\state_rule_to_int\\refuse(state "a path that is no call is not interpreted yet")
                start :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                base :@KernelLmx 0
                while: here != 0 && base = 0
                    base := Interpreter\\structure_name_to_ref_lmx\\field(arena here start)
                    here := here\\parent
                i :size_t 1U
                while: base != 0 && i + 1U < length(holder)
                    base := Interpreter\\structure_name_to_ref_lmx\\field(arena base Names\\arena_slot\\lookup(arena steps + i))
                    i := i + 1U
                actuals := (cast: (@KernelLmx) steps[length(holder) - 1U])
                if: base != 0
                    callee := Interpreter\\structure_name_to_ref_lmx\\field(arena base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))
            else:
                while: here != 0 && callee = 0
                    callee := Interpreter\\structure_name_to_ref_lmx\\field(arena here word)
                    here := here\\parent
            if: callee = 0 || callee\\parent = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
            cells :@@ (cast: (@@) actuals\\storage)
            count :size_t length(actuals)
            from :size_t state\\top
            flow :int Interpreter\\flows\\next
            at :size_t 0U
            while: flow = Interpreter\\flows\\next && at < count
                given :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                if: given != 0 && Printer\\arena_name_word\\equals(arena given ":=") != 0
                    flow := Interpreter\\state_rule_to_int\\refuse(state "a named argument is not interpreted yet")
                else:
                    if: Interpreter\\state_to_int\\widened(state) != 0
                        flow := Interpreter\\flows\\memory
                    else:
                        flow := Interpreter\\state_slot_to_int\\computed(state cells + at)
                        if: flow = Interpreter\\flows\\next
                            Memory\\destination_source_count\\copy(state\\values + state\\top, state\\answer, sizeof(StaticValue))
                            state\\top := state\\top + 1U
                at := at + 1U
            if: flow = Interpreter\\flows\\next
                flow := Interpreter\\state_group_method_from_count_to_int\\entered(state callee\\parent callee from count)
                if: flow = Interpreter\\flows\\returned
                    Memory\\destination_source_count\\copy(state\\answer state\\result sizeof(StaticValue))
                    flow := Interpreter\\flows\\next
            state\\top := from
            return: flow
        # a place declared with a value: a record the graph holds is its source, or the expression after the TYPE is; the place gets a record of its own
        declared:
            arena :@KernelArena state\\arena
            name :@KernelLmx 0
            type :@KernelLmx 0
            flow :int Interpreter\\flows\\next
            if: Printer\\arena_place\\field(arena slot) = Printer\\field\\declaration
                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena slot @name)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: head = 0 || length(holder) != 3U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a declaration of this form is not interpreted yet")
                type := Types\\arena_spelling\\system(arena head)
                flow := Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage) + 2U)
            else:
                name := Names\\arena_slot\\lookup(arena slot)
                type := Records\\value\\type_of((cast: (@byte) slot@))
                answer :@StaticValue state\\answer
                answer\\floating := 0
                answer\\exponent := 0
                Static\\arena_record_result_to_int\\literal(arena (cast: (@byte) slot@) answer)
                if: answer\\state != Static\\states\\known || answer\\floating != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place with no integer value is not interpreted yet")
            if: flow != Interpreter\\flows\\next
                return: flow
            record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state type state\\answer)
            if: record = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
            return: Interpreter\\state_slot_name_record_to_int\\declare(state slot name record)
        # `target := value` and `target op= value`: the target is a place of a frame that the activation sees
        assigned:
            arena :@KernelArena state\\arena
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            cells :@@ (cast: (@@) holder\\storage)
            if: length(holder) != 2U
                return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
            found :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena cells))
            if: found = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a write to what is no place of an activation is not interpreted yet")
            record :@byte (cast: (@byte) found@)
            flow :int Interpreter\\state_slot_to_int\\computed(state cells + 1U)
            if: flow != Interpreter\\flows\\next
                return: flow
            if: Printer\\arena_name_word\\equals(arena word ":=") = 0
                base :@KernelLmx Names\\arena_bytes_count\\intern(arena, (cast: (@char) word\\storage), length(word) - 1U)
                if: base = 0
                    return: Interpreter\\flows\\memory
                sign :@ExpressionSign Operations\\list_name_to_ref_sign\\row(state\\list base)
                if: sign = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this sign is not interpreted yet")
                if: Interpreter\\state_to_int\\widened(state) != 0
                    return: Interpreter\\flows\\memory
                at :size_t state\\top
                left :@StaticValue state\\values + at
                left\\floating := 0
                left\\exponent := 0
                Static\\arena_record_result_to_int\\literal(arena record left)
                Memory\\destination_source_count\\copy(state\\values + at + 1U, state\\answer, sizeof(StaticValue))
                if: Static\\arena_sign_left_right_result_to_int\\applied(arena sign left state\\values + at + 1U, state\\answer) != Static\\outcomes\\known
                    return: Interpreter\\state_rule_to_int\\refuse(state "an operation with no value")
            return: Interpreter\\state_record_value_to_int\\stored(state record state\\answer)
        # `x++`, `--x`: one more or one less, in the bits of the place
        stepped:
            arena :@KernelArena state\\arena
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            if: length(holder) != 1U
                return: Interpreter\\state_rule_to_int\\refuse(state "a step of this form is not interpreted yet")
            found :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))
            if: found = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a write to what is no place of an activation is not interpreted yet")
            record :@byte (cast: (@byte) found@)
            answer :@StaticValue state\\answer
            answer\\floating := 0
            answer\\exponent := 0
            Static\\arena_record_result_to_int\\literal(arena record answer)
            if: answer\\state != Static\\states\\known
                return: Interpreter\\state_rule_to_int\\refuse(state "a value that is no integer is not interpreted yet")
            ulonglong: bits := Static\\arena_type_negative_magnitude_to_ulonglong\\bits(arena Records\\value\\type_of(record) answer\\negative answer\\magnitude)
            if: Printer\\arena_name_word\\equals(arena word "var++") != 0 || Printer\\arena_name_word\\equals(arena word "++var") != 0
                bits := bits + 1ULL
            else:
                bits := bits - 1ULL
            answer\\negative := 0
            answer\\magnitude := bits
            return: Interpreter\\state_record_value_to_int\\stored(state record answer)
        # `if:` — the condition is true where it is not zero; the block is the cell after it. The state keeps whether it was taken, for an `else:` that follows
        branched:
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            if: length(holder) != 2U
                return: Interpreter\\state_rule_to_int\\refuse(state "an if: of this form is not interpreted yet")
            cells :@@ (cast: (@@) holder\\storage)
            flow :int Interpreter\\state_slot_to_int\\computed(state cells)
            if: flow != Interpreter\\flows\\next
                return: flow
            answer :@StaticValue state\\answer
            if: answer\\magnitude = 0ULL
                state\\taken := 0
                return: flow
            flow := Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[1]))
            state\\taken := 1
            return: flow
        looped:
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            if: length(holder) != 2U
                return: Interpreter\\state_rule_to_int\\refuse(state "a while: of this form is not interpreted yet")
            cells :@@ (cast: (@@) holder\\storage)
            while: 1
                flow :int Interpreter\\state_slot_to_int\\computed(state cells)
                if: flow != Interpreter\\flows\\next
                    return: flow
                answer :@StaticValue state\\answer
                if: answer\\magnitude = 0ULL
                    return: Interpreter\\flows\\next
                flow := Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[1]))
                if: flow = Interpreter\\flows\\broken
                    return: Interpreter\\flows\\next
                if: flow != Interpreter\\flows\\next && flow != Interpreter\\flows\\continued
                    return: flow
            return: Interpreter\\flows\\next
        # `return: x` — x converted into the TYPE the method's group describes
        answered:
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            if: length(holder) != 1U
                return: Interpreter\\state_rule_to_int\\refuse(state "a return: of this form is not interpreted yet")
            flow :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage))
            if: flow != Interpreter\\flows\\next
                return: flow
            type :@KernelLmx state\\frame\\type
            result :@StaticValue state\\result
            Memory\\destination_source_count\\copy(result state\\answer sizeof(StaticValue))
            ulonglong: bits := Static\\arena_type_negative_magnitude_to_ulonglong\\bits(state\\arena type result\\negative result\\magnitude)
            Static\\arena_type_bits_result_to_int\\stored(state\\arena type bits result)
            result\\type := type
            return: Interpreter\\flows\\returned
    ---
    state_structure_to_int:
        state :@InterpreterState
        code :@KernelLmx
        return: int
        # the statements of a block, in their order; an `else:` runs where the `if:` just before it was not taken
        walked:
            cells :@@ (cast: (@@) code\\storage)
            taken :int -1
            at :size_t 0U
            while: at < length(code)
                what :int Builder\\list_place_to_int\\cell(state\\list cells + at)
                flow :int Interpreter\\flows\\next
                if: what = Builder\\cells\\word_else
                    if: taken < 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "an else: with no if: before it is not interpreted yet")
                    if: taken = 0
                        flow := Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[at]))
                    taken := -1
                else:
                    flow := Interpreter\\state_slot_to_int\\statement(state cells + at)
                    taken := -1
                    if: what = Builder\\cells\\word_if
                        taken := state\\taken
                if: flow != Interpreter\\flows\\next
                    return: flow
                at := at + 1U
            return: Interpreter\\flows\\next
    ---
    # THE DATA OF THE GROUP OF THE METHOD: its declarations are the inputs, in their order, and `return: int` describes the result. An input takes the argument of its
    # position (the values from `from` on the stack), else the place of the same group's active frame, else its declared source in the graph; a surplus argument is
    # refused before anything runs (:2644 «A wrong arity is rejected before the target runs»)
    state_group_same_from_count_to_int:
        state :@InterpreterState
        group :@KernelLmx
        same :@InterpreterFrame
        from :size_t
        count :size_t
        return: int
        described:
            arena :@KernelArena state\\arena
            cells :@@ (cast: (@@) group\\storage)
            taken :size_t 0U
            at :size_t 0U
            while: at < length(group)
                what :int Builder\\list_place_to_int\\cell(state\\list cells + at)
                if: what = Builder\\cells\\declaration
                    flow :int Interpreter\\state_slot_same_position_from_count_to_int\\filled(state cells + at, same taken from count)
                    if: flow != Interpreter\\flows\\next
                        return: flow
                    taken := taken + 1U
                if: what = Builder\\cells\\word_return
                    holder :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                    if: length(holder) = 1U
                        state\\frame\\type := Types\\arena_spelling\\system(arena Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))
                at := at + 1U
            if: count > taken
                return: Interpreter\\state_rule_to_int\\refuse(state "more arguments than the method has inputs")
            if: state\\frame\\type = 0 || Static\\arena_type_to_int\\scalar(arena state\\frame\\type) = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a method whose group describes no integer result is not interpreted yet")
            return: Interpreter\\flows\\next
    ---
    # the place of the input at position, declared by the cell at slot
    state_slot_same_position_from_count_to_int:
        state :@InterpreterState
        slot :@@
        same :@InterpreterFrame
        position :size_t
        from :size_t
        count :size_t
        return: int
        filled:
            arena :@KernelArena state\\arena
            if: Printer\\arena_place\\field(arena slot) = Printer\\field\\declaration
                return: Interpreter\\state_rule_to_int\\refuse(state "an input whose source is computed is not interpreted yet")
            name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            source :@byte (cast: (@byte) slot@)
            type :@KernelLmx Records\\value\\type_of(source)
            type_fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
            # an input declared without a value holds the absence of one: its TYPE is the one that is absent
            if: type_fields\\family = Types\\arena_to_ref_lmx\\absent_size(arena)
                type := (cast: (@KernelLmx) (type_fields\\target)@)
                source := 0
            answer :@StaticValue state\\answer
            answer\\floating := 0
            answer\\exponent := 0
            if: position < count
                Memory\\destination_source_count\\copy(answer state\\values + from + position, sizeof(StaticValue))
            else:
                if: same != 0
                    active :@@ Interpreter\\frame_name_to_ref_ref\\place(arena same name)
                    if: active != 0
                        source := (cast: (@byte) active@)
                if: source = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an input with no value is not interpreted yet")
                Static\\arena_record_result_to_int\\literal(arena source answer)
            if: answer\\state != Static\\states\\known || answer\\floating != 0
                return: Interpreter\\state_rule_to_int\\refuse(state "an input that is no integer is not interpreted yet")
            record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state type answer)
            if: record = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
            return: Interpreter\\state_slot_name_record_to_int\\declare(state slot name record)
    ---
    # ONE ACTIVATION: the frame of the method of a group, its inputs from the values [from, from + count) of the stack, its CODE walked, the frame left. The frame of
    # the group's lexical owner is carried by the call
    state_group_method_from_count_to_int:
        state :@InterpreterState
        group :@KernelLmx
        method :@KernelLmx
        from :size_t
        count :size_t
        return: int
        entered:
            frame :@InterpreterFrame (cast: (@InterpreterFrame) Memory\\count_size\\allocate(1U sizeof(InterpreterFrame)))
            if: frame = 0
                return: Interpreter\\flows\\memory
            frame\\group := group
            frame\\places := Graph\\arena_parent_count\\create(state\\arena 0 4U)
            frame\\used := 0U
            frame\\declarers := (cast: (@@) Memory\\count_size\\allocate(4U sizeof(@)))
            frame\\type := 0
            frame\\parent := Interpreter\\state_group_to_ref_InterpreterFrame\\active(state group\\parent)
            same :@InterpreterFrame Interpreter\\state_group_to_ref_InterpreterFrame\\active(state group)
            caller :@InterpreterFrame state\\frame
            state\\frame := frame
            flow :int Interpreter\\flows\\memory
            if: frame\\places != 0 && frame\\declarers != 0
                flow := Interpreter\\state_group_same_from_count_to_int\\described(state group same from count)
                if: flow = Interpreter\\flows\\next
                    flow := Interpreter\\state_structure_to_int\\walked(state method)
                    if: flow != Interpreter\\flows\\returned && flow != Interpreter\\flows\\refused && flow != Interpreter\\flows\\memory
                        flow := Interpreter\\state_rule_to_int\\refuse(state "a method that ends without return: is not interpreted yet")
            state\\frame := caller
            Memory\\address\\free(frame\\declarers)
            Memory\\address\\free(frame)
            return: flow
    ---
    # THE ENTRY: the method `method` of the group `group` run with the arguments (a Structure of value records in their order, 0 where there is none); its value in
    # result, its refusal in rule
    arena_group_method_arguments_result_rule_to_int:
        arena :@KernelArena
        @KernelLmx: group method arguments
        result :@StaticValue
        rule :@@char
        return: int
        run:
            rule@ := 0
            state :@InterpreterState (cast: (@InterpreterState) Memory\\count_size\\allocate(1U sizeof(InterpreterState)))
            if: state = 0
                return: Interpreter\\flows\\memory
            signed :size_t 0U
            signs :@ExpressionSign Operations\\arena_to_ref_sign\\table(arena @signed)
            state\\arena := arena
            state\\result := result
            state\\frame := 0
            state\\rule := 0
            state\\list := 0
            if: signs != 0
                state\\list := Operations\\arena_signs_count_to_ref_list\\open(arena signs signed)
            state\\answer := (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
            state\\values := (cast: (@StaticValue) Memory\\count_size\\allocate(16U sizeof(StaticValue)))
            state\\room := 16U
            state\\top := 0U
            flow :int Interpreter\\flows\\memory
            if: state\\list != 0 && state\\answer != 0 && state\\values != 0
                flow := Interpreter\\flows\\next
                count :size_t 0U
                if: arguments != 0
                    count := length(arguments)
                at :size_t 0U
                while: flow = Interpreter\\flows\\next && at < count
                    if: Interpreter\\state_to_int\\widened(state) != 0
                        flow := Interpreter\\flows\\memory
                    else:
                        given :@@ (cast: (@@) arguments\\storage)
                        value :@StaticValue state\\values + state\\top
                        value\\floating := 0
                        value\\exponent := 0
                        Static\\arena_record_result_to_int\\literal(arena (cast: (@byte) given[at]) value)
                        if: value\\state != Static\\states\\known
                            flow := Interpreter\\state_rule_to_int\\refuse(state "an input that is no integer is not interpreted yet")
                        state\\top := state\\top + 1U
                    at := at + 1U
                if: flow = Interpreter\\flows\\next
                    flow := Interpreter\\state_group_method_from_count_to_int\\entered(state group method 0U count)
            rule@ := state\\rule
            if: state\\list != 0
                Operations\\list_to_int\\release(state\\list)
            Memory\\address\\free(signs)
            Memory\\address\\free(state\\answer)
            Memory\\address\\free(state\\values)
            Memory\\address\\free(state)
            return: flow
    ---
'''
wr(F+'interpreter.lm2',head+threads)

s=rd(F+'layout.lm2')
a=s.index("    InterpreterState:\n")
b=s.index("    # a sign of the language: its word, its built-in syntactic uses",a)
s=s[:a]+'''    InterpreterState:
        arena :@KernelArena
        list :@OperationList
        frame :@InterpreterFrame
        result :@StaticValue
        rule :@char
        # the value an expression was just computed to, the stack of operand and argument values (its Array, its room and its top), and whether the last `if:` was taken
        answer :@StaticValue
        values :@StaticValue
        room :size_t
        top :size_t
        taken :int
    # one activation: its group, its places (an ordinary Structure, each slot a {type value} record named in the table) and how many are filled, for each the cell that
    # declared it, the TYPE of the result, and the frame of the lexical owner that the call carried
    InterpreterFrame:
        group :@KernelLmx
        places :@KernelLmx
        used :size_t
        declarers :@@
        type :@KernelLmx
        parent :@InterpreterFrame
'''+s[b:]
wr(F+'layout.lm2',s)

# the cases
p='dev/k3-work/fifth/kernel-3/tests/interpreter_check.lm2'; s=rd(p)
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
rep('''        failed := failed + InterpreterCheck\\text_value_rule_to_int\\one("x :int 1\\n        while: x < 3\\n            return: x\\n        return: 0" 0 "a statement of this form is not interpreted yet" "" 0 0)\n''','')
def case(body,value,rule='0',inputs='""',count=0,arg=0):
    return '        failed := failed + InterpreterCheck\\text_value_rule_to_int\\one("%s" %s %s %s %d %d)\n'%(body.replace('\n','\\n        '),value,rule,inputs,count,arg)
new=''.join([
 case("x :int 0\nwhile: x < 5\n    x := x + 1\nreturn: x",5),
 case("x :int 0\nsum :int 0\nwhile: x < 10\n    x++\n    if: x == 3\n        continue\n    if: x == 6\n        break\n    sum += x\nreturn: sum",12),
 case("x :int 3\nif: x < 2\n    return: 1\nelse:\n    x := 7\nreturn: x",7),
 case("x :int 1\nif: x < 2\n    x := 4\nelse:\n    x := 7\nreturn: x",4),
 case("i :int 0\nwhile: i < 3\n    t :int i * 10\n    i := t / 10 + 1\nreturn: i",3),
 case("x :int 2147483647\nx++\nreturn: x < 0",1),
 case("x :int 10\nx -= 3\nx *= 4\nx >>= 1\nx--\nreturn: x",13),
 case("x :int 1\nx <<= 3\nx |= 1\nreturn: x",9),
 case("x :int 1\ny := 2\nreturn: x",0,'"a write to what is no place of an activation is not interpreted yet"'),
 case("x :int 1\nx /= 0\nreturn: x",0,'"an operation with no value"'),
 case("else:\n    return: 1\nreturn: 0",0,'"an else: with no if: before it is not interpreted yet"'),
 case("x :int 1\nx :int 2\nreturn: x",0,'"a second place of one name in one method is not interpreted yet"') if False else '',
])
rep('''        Platform\\text_code\\line("interpreter check: failed " failed)
        if: failed != 0''',new+'''        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("add:\\n    a :int\\n    b :int 1\\n    return: int\\n    sum:\\n        return: a + b\\nrec:\\n    n :int\\n    return: int\\n    fact:\\n        if: n < 2\\n            return: 1\\n        return: n * fact(n - 1)\\n    twice:\\n        return: add\\\\sum(n n) + add\\\\sum(n)\\nmain:\\n    return: int\\n    run:\\n        x :int rec\\\\fact(5)\\n        y :int rec\\\\twice(3)\\n        return: x * 100 + y\\n" 12010 0)
        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("main:\\n    g :int 40\\n    return: int\\n    two:\\n        return: g + 2\\n    run:\\n        g := 5\\n        return: two() * 10 + g\\n" 75 0)
        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("g:\\n    a :int 1\\n    return: int\\n    f:\\n        return: a\\nmain:\\n    return: int\\n    run:\\n        return: g\\\\f(1 2)\\n" 0 "more arguments than the method has inputs")
        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("main:\\n    return: int\\n    run:\\n        return: nothing(1)\\n" 0 "a call of what is not one method of the program is not interpreted yet")
        Platform\\text_code\\line("interpreter check: failed " failed)
        if: failed != 0''')
rep('''    # the road of the build tool: a check of a graph''','''    # a whole program: the method `run` of the group `main`
    text_expected_rule_to_int:
        text :@char
        expected :int
        rule :@char
        return: int
        program:
            own :@KernelArena Arena\\chunk_size\\create(4096U)
            if: own = 0 || Types\\arena_to_int\\start(own) != 0
                return: 1
            document :@P0Document Reader\\arena_source_count\\read(own text Memory\\text\\measure(text))
            if: document = 0 || document\\code != 0 || Builder\\arena_root\\graph(own document\\root) != 0
                Platform\\text\\line("a program of the check is refused:")
                Platform\\text\\line(text)
                return: 1
            group :@KernelLmx InterpreterCheck\\arena_structure_word_to_ref_lmx\\named(own document\\root "main")
            method :@KernelLmx 0
            if: group != 0
                method := InterpreterCheck\\arena_structure_word_to_ref_lmx\\named(own group "run")
            result :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
            if: method = 0 || result = 0
                return: 1
            said :@char 0
            flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(own group method 0 result @said)
            good :int 0
            if: rule = 0
                if: flow = Interpreter\\flows\\returned && result\\negative = 0 && result\\magnitude = (cast: (ulonglong) expected)
                    good := 1
            else:
                if: flow = Interpreter\\flows\\refused && said != 0
                    size :size_t Memory\\text\\measure(rule)
                    if: Memory\\text\\measure(said) = size && Memory\\left_right_count\\compare(said rule size) = 0
                        good := 1
            if: good = 0
                Platform\\text\\line("failed program:")
                Platform\\text\\line(text)
                if: said != 0
                    Platform\\text\\line(said)
                if: flow = Interpreter\\flows\\returned
                    Platform\\text_code\\line("another value:" (cast: (int) result\\magnitude))
                Platform\\text_code\\line("flow" flow)
            Memory\\address\\free(result)
            Document\\document\\close(document)
            if: good != 0
                return: 0
            return: 1
    ---
    # the road of the build tool: a check of a graph''')
wr(p,s)
print('ok')

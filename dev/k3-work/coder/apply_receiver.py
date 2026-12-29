# apply_receiver.py TREE (over refs/opus/233M), plan 74: the receiver of a conversion table's row is called where the conversion is made. First slice, the interpreter:
# a value that is written into a place (`stored`), computed for a place (an argument, an initial value, a result), cast, or taken as an operand of a floating operation
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "interpreter.lm2")
s = io.open(path, "r", encoding="utf-8", newline="").read().replace("\r\n", "\n")


def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:160])
    s = s.replace(old, new)


# the receiver: a method of one input of the row's TYPE `from`, its result is of TYPE `to`
swap(r'''            none:
                arena :@KernelArena state\arena
                if: type != 0 && value\floating != 0
''', r'''            received:
                arena :@KernelArena state\arena
                if: type = 0 || value\type = 0 || value\type = type || value\state != Static\states\known
                    return: Interpreter\flows\next
                named :@ ConversionTable\arena_from_to_to_ref\receiver(arena value\type type)
                if: named = 0
                    return: Interpreter\flows\next
                # the cell names the method: its Structure, where interpreted code wrote it, or the address of its C function, where compiled code did
                receiver :@KernelLmx 0
                if: Arena\arena_address\held_record(arena (cast: (@byte) named)) != 0 && Records\value\type_of((cast: (@byte) named)) = Types\arena_to_ref_lmx\structure(arena)
                    receiver := (cast: (@KernelLmx) named)
                else:
                    receiver := NativeRows\arena_address_to_ref_lmx\coded(arena named)
                if: receiver = 0 || receiver\parent = 0
                    return: Interpreter\state_rule_to_int\refuse(state "the receiver of the conversion table's row is no method")
                if: Interpreter\state_to_int\widened(state) != 0
                    return: Interpreter\flows\memory
                from :size_t state\top
                Memory\destination_source_count\copy(state\values + from, value, sizeof(StaticValue))
                state\top := from + 1U
                present :@byte (cast: (@byte) Memory\count_size\allocate(2U 1U))
                if: present = 0
                    state\top := from
                    return: Interpreter\flows\memory
                present[0] := 1
                # a receiver that reaches its end leaves the result as it was: cleared, so what stands there after is its own
                state\result\state := Static\states\none
                flow :int Interpreter\state_group_method_from_count_to_int\entered(state receiver\parent receiver from 1U present)
                Memory\address\free(present)
                state\top := from
                if: flow = Interpreter\flows\returned
                    # a receiver that left by a bare `return:` answers no value: the place would take what was never computed
                    if: state\result\state != Static\states\known
                        return: Interpreter\state_rule_to_int\refuse(state "the receiver of the conversion table's row gives no value")
                    Memory\destination_source_count\copy(value state\result sizeof(StaticValue))
                    value\type := type
                    return: Interpreter\flows\next
                if: flow = Interpreter\flows\next || flow = Interpreter\flows\ended
                    return: Interpreter\state_rule_to_int\refuse(state "the receiver of the conversion table's row gives no value")
                return: flow
            none:
                arena :@KernelArena state\arena
                if: type != 0 && value\floating != 0
''')

# computed for a place: an argument, an initial value, a result
swap(r'''                return: Interpreter\state_slot_to_int\computed(state slot)
            # the conditional at slot for a place of TYPE type
''', r'''                computed_at :int Interpreter\state_slot_to_int\computed(state slot)
                if: computed_at != Interpreter\flows\next
                    return: computed_at
                return: Interpreter\state_type_value_to_int_route\received(state type state\answer)
            # the conditional at slot for a place of TYPE type
''')

# written into a place that there is
swap(r'''                    return: Interpreter\state_rule_to_int\refuse(state no_value_words)
                if: Interpreter\state_type_to_int\pointered(state type) != 0
                    # a pointer of the TYPE of the place, or a number as an address candidate''', r'''                    return: Interpreter\state_rule_to_int\refuse(state no_value_words)
                converted_by :int Interpreter\state_type_value_to_int_route\received(state type value)
                if: converted_by != Interpreter\flows\next
                    return: converted_by
                if: Interpreter\state_type_to_int\pointered(state type) != 0
                    # a pointer of the TYPE of the place, or a number as an address candidate''')

# cast
swap(r'''                answer :@StaticValue state\answer
                # `cast:` converts no `bigint`, `decimal` or `real`''', r'''                answer :@StaticValue state\answer
                by_row :int Interpreter\state_type_value_to_int_route\received(state kind answer)
                if: by_row != Interpreter\flows\next
                    return: by_row
                # `cast:` converts no `bigint`, `decimal` or `real`''')

# an operand of a floating operation
swap(r'''                Interpreter\state_value_type_to_int\converted(state left taken)
''', r'''                of_left :int Interpreter\state_type_value_to_int_route\received(state taken left)
                if: of_left != Interpreter\flows\next
                    return: of_left
                if: right != 0
                    of_right :int Interpreter\state_type_value_to_int_route\received(state taken right)
                    if: of_right != Interpreter\flows\next
                        return: of_right
                    ---
                Interpreter\state_value_type_to_int\converted(state left taken)
''')

io.open(path, "w", encoding="utf-8", newline="").write(s)

TEST = r'''# conversion_receiver.lm2 (coder, 29 December 2026; plan 74): a row of `sys.conversions` whose third cell names a method converts by that method where interpreted code
# converts: an initial value, an assignment, an argument, a result, a cast, an operand of a floating operation. The exit is the number of the places that did not call it
include: "<stddef.h>"
include: "<stdio.h>"
Old:
    x :int
    ---
    return: double
    run:
        return: 3.0
Later:
    ---
    n :int 7
    v :double n
ConversionReceiver:
    import: @layout
    text_expected:
        text :@char
        expected :ulonglong
        return: int
        gives:
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            refused :@P0Document 0
            graph :@KernelLmx L1Graph\arena_bytes_count_refusal\read(arena text Memory\text\measure(text) @refused)
            if: graph = 0
                Platform\text\line("the text is refused")
                return: 0
            cells :@@ (cast: (@@) graph\storage)
            group :@KernelLmx (cast: (@KernelLmx) cells[length(graph) - 1U])
            method :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) group\storage))[length(group) - 1U])
            graph\parent := Thread\item_to_ref_lmx\graph(Thread\ref_lmx\current())
            value :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(1U sizeof(StaticValue)))
            if: value = 0
                return: 0
            rule :@char 0
            flow :int Interpreter\arena_group_method_arguments_result_rule_to_int\run(arena group method 0 value @rule 0 0)
            right :int (cast: (int) (flow = Interpreter\flows\returned && value\state = Static\states\known && value\magnitude = expected))
            if: right = 0
                c.printf("flow %d magnitude %llu\n" flow value\magnitude)
                if: rule != 0
                    Platform\text\line(rule)
            Memory\address\free(value)
            return: right
    return: int
    run:
        # the control: before the row the same text is translated with no diagnostic
        first :@KernelLmx sys.translate(@Later)
        if: first = 0
            return: 101
        clean :@SysTranslateFields (cast: (@SysTranslateFields) first\storage)
        if: length(clean\errors) != 0U
            one :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) clean\errors\storage))[0])
            said :@SysDiagnosticFields (cast: (@SysDiagnosticFields) one\storage)
            if: said\rule != 0
                c.printf("control: %.*s\n" (cast: (int) length(said\rule)) (cast: (@char) said\rule\storage))
            return: 102
        n :size_t length(sys.conversions)
        sys.resize(sys.conversions, n + 3U)
        r :size_t n / 3U
        sys.conversions[r][0] := int
        sys.conversions[r][1] := double
        sys.conversions[r][2] := @Old\run
        wrong :int 0
        if: ConversionReceiver\text_expected\gives("P:\n    return: int\n    run:\n        n :int 7\n        v :double n\n        if: v = 3.0\n            return: 30\n        return: 70\n", (cast: (ulonglong) 30)) = 0
            c.printf("case 1\n")
            wrong := wrong + 1
        if: ConversionReceiver\text_expected\gives("P:\n    return: int\n    run:\n        n :int 7\n        v :double 0.0\n        v := n\n        if: v = 3.0\n            return: 30\n        return: 70\n", (cast: (ulonglong) 30)) = 0
            c.printf("case 2\n")
            wrong := wrong + 1
        if: ConversionReceiver\text_expected\gives("Check:\n    x :double\n    ---\n    return: int\n    run:\n        if: x = 3.0\n            return: 30\n        return: 70\nP:\n    return: int\n    run:\n        n :int 7\n        return: Check\\run(x := n)\n", (cast: (ulonglong) 30)) = 0
            c.printf("case 3\n")
            wrong := wrong + 1
        if: ConversionReceiver\text_expected\gives("Conv:\n    return: double\n    run:\n        n :int 7\n        return: n\nP:\n    return: int\n    run:\n        v :double Conv\\run()\n        if: v = 3.0\n            return: 30\n        return: 70\n", (cast: (ulonglong) 30)) = 0
            c.printf("case 4\n")
            wrong := wrong + 1
        if: ConversionReceiver\text_expected\gives("P:\n    return: int\n    run:\n        n :int 7\n        v :double (cast: (double) n)\n        if: v = 3.0\n            return: 30\n        return: 70\n", (cast: (ulonglong) 30)) = 0
            c.printf("case 5\n")
            wrong := wrong + 1
        if: ConversionReceiver\text_expected\gives("P:\n    return: int\n    run:\n        n :int 7\n        u :double 1.0\n        w :double u + n\n        if: w = 4.0\n            return: 30\n        return: 70\n", (cast: (ulonglong) 30)) = 0
            c.printf("case 6\n")
            wrong := wrong + 1
        # a text translated now takes the receiver into account: compiled code does not call it yet, so the translator says so
        translated :@KernelLmx sys.translate(@Later)
        if: translated = 0
            return: 100
        answer :@SysTranslateFields (cast: (@SysTranslateFields) translated\storage)
        if: length(answer\errors) = 0U
            c.printf("a text with a receiver was translated\n")
            wrong := wrong + 1
        return: wrong
'''
io.open(os.path.join(tree, "lmx-dev", "kernel-3", "tests", "conversion_receiver.lm2"), "w", encoding="utf-8", newline="").write(TEST)
table = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
if os.path.exists(table):
    rows = io.open(table, "r", encoding="utf-8", newline="").read()
    if "\nconversion_receiver\t" not in rows:
        io.open(table, "w", encoding="utf-8", newline="").write(rows.rstrip("\n") + "\nconversion_receiver\tconversion_receiver.lm2\tConversionReceiver\\run\t0\tplan 74: the receiver of a conversion row is called, the interpreter\n")
table_path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "conversion_table.lm2")
s = io.open(table_path, "r", encoding="utf-8", newline="").read().replace("\r\n", "\n")
swap(r'''        arithmetic_class:
            arena :@KernelArena
''', r'''        # THE RECEIVER of the pair, the one question of the interpreter, the builder and the translator: the third cell of the last row of the actor's table from `from` to
        # `to`, the method's Structure where interpreted code wrote it, the address of its C function where compiled code did; 0 where the built-in conversion stands. A
        # table that is still the one the kernel built holds no receiver: one comparison for a program that changes no conversion
        arena_from_to_to_ref:
            arena :@KernelArena
            @KernelLmx: from to
            return: @
            receiver:
                if: arena = 0 || from = 0 || to = 0 || from = to
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                if: roots\conversions_built = 0 || (roots\conversions)@ = (roots\conversions_built)@
                    return: 0
                candidate :long ConversionTable\row\find(arena from to)
                if: candidate < 0L
                    return: 0
                slots :@@ (cast: (@@) ((cast: (@KernelLmx) (roots\conversions)@))\storage)
                named :@ slots[(cast: (size_t) candidate) * 3U + 2U]
                if: named = (cast: (@) Types\arena_to_ref_lmx\absent_pointer(arena))
                    return: 0
                return: named
        ---
        arithmetic_class:
            arena :@KernelArena
''')
io.open(table_path, "w", encoding="utf-8", newline="").write(s)
walk_path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "walk.lm2")
s = io.open(walk_path, "r", encoding="utf-8", newline="").read().replace("\r\n", "\n")
# compiled code is not yet written to call a receiver: a text translated while the actor's table holds one for the pair is refused in words, never given C's conversion
swap(r'''            opening:
                arena :@KernelArena state\arena
                if: into = 0
                    return: 0
                if: Walk\state_into_value_text_to_int\c_taken(state into value text place_name place_number) != 0
                    return: -1
''', r'''            opening:
                arena :@KernelArena state\arena
                if: into = 0
                    return: 0
                # the table is that of the actor that translates, not that of the arena the text is built in
                actor :@KernelArena arena
                running :@KernelLmx Thread\ref_lmx\current()
                if: running != 0
                    mine :@KernelArena Thread\item_to_ref_KernelArena\arena(running)
                    if: mine != 0 && mine\root != 0
                        actor := mine
                roots :@KernelRootFields (cast: (@KernelRootFields) actor\root\storage)
                if: roots\conversions_built != 0 && (roots\conversions)@ != (roots\conversions_built)@
                    given :@WalkType Walk\state_to_ref_type\cell(state)
                    if: given = 0
                        return: 0
                    before_callee :@KernelLmx state\callee
                    before_wanted :@KernelLmx state\wanted
                    read :int Walk\state_slot_out_to_int\type(state value given)
                    state\top := state\top - 1U
                    state\callee := before_callee
                    state\wanted := before_wanted
                    if: read = 0 && given\type != 0 && ConversionTable\arena_from_to_to_ref\receiver(actor given\type into) != 0
                        state\wanted := place_name
                        Walk\state_rule_to_int\refuse(state "the receiver of the conversion table is not written in compiled code yet")
                        return: -1
                if: Walk\state_into_value_text_to_int\c_taken(state into value text place_name place_number) != 0
                    return: -1
''')
io.open(walk_path, "w", encoding="utf-8", newline="").write(s)
print("ok the receiver of a row is called in the interpreter; compiled code refuses it in words")

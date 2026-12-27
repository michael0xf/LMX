#!/usr/bin/env python3
# The interpreter's half of the conditional with `bigint`, `decimal`, `real` (opus, 27 December, 228; NUMBERS-LIBRARY-20261223.md, last section; the translator's half is
# condplace/). Where the conditional fills a place, an input or a result of such a TYPE, the taken branch is computed for it as if it stood alone, and the other is asked
# (its TYPE must go into the place too); where no position states a TYPE, the TYPE of two branches of which one is of a library TYPE is the table of pairs'. Stands over the
# joint tree of 227 (helper's `told`) and condplace.   python3 -B apply.py TREE   (interpreter.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


PLACED = "Interpreter\\state_type_slot_to_int_placed\\computed"

edit("interpreter.lm2", [
    # the value of a place of a library TYPE, a conditional among them
    ('''        state_slot_to_int:
            state :@InterpreterState
''', '''        # THE VALUE THAT A PLACE OF A LIBRARY TYPE TAKES (`bigint`, `decimal`, `real`): a conditional there computes its taken branch as if that stood alone, and asks the other;
        # anything else is computed as ever
        state_type_slot_to_int_placed:
            state :@InterpreterState
            type :@KernelLmx
            slot :@@
            return: int
            computed:
                arena :@KernelArena state\\arena
                if: type != 0 && Interpreter\\state_type_to_int_library\\is(state type) != 0
                    node :@@ slot
                    while: Printer\\arena_place\\field(arena node) = Printer\\field\\group && length((cast: (@KernelLmx) node@)) = 1U
                        node := (cast: (@@) ((cast: (@KernelLmx) node@))\\storage)
                    if: Printer\\arena_place\\field(arena node) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena node) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena node) "?:") != 0 && length((cast: (@KernelLmx) node@)) = 3U
                        return: Interpreter\\state_type_slot_to_int_placed\\branched(state type node)
                return: Interpreter\\state_slot_to_int\\computed(state slot)
            # the conditional at slot for a place of TYPE type
            branched:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)
                flow :int Interpreter\\state_slot_to_int\\computed(state cells)
                if: flow != Interpreter\\flows\\next
                    return: flow
                answer :@StaticValue state\\answer
                if: answer\\floating = 3
                    return: Interpreter\\state_rule_to_int\\refuse(state "no row for this sign and these TYPEs: decimal")
                truth :int 0
                if: answer\\floating != 0
                    truth := (cast: (int) (answer\\floated != (cast: (ldouble) 0)))
                else:
                    truth := (cast: (int) (answer\\magnitude != 0ULL))
                chosen :@@ cells + 1U
                other :@@ cells + 2U
                if: truth = 0
                    chosen := cells + 2U
                    other := cells + 1U
                # the branch not taken is asked too: what it alone would not put into the place refuses the conditional
                if: Printer\\arena_place\\field(arena other) = Printer\\field\\literal
                    flow := Interpreter\\state_slot_to_int\\computed(state other)
                    if: flow != Interpreter\\flows\\next
                        return: flow
                    if: Types\\arena_type_to_int\\bigint_cell(arena type) != 0 && state\\answer\\type = 0 && state\\answer\\floating != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the initial value to the declared TYPE")
                else:
                    of_other :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state other)
                    admitted :int (cast: (int) (of_other = 0 || of_other = type))
                    if: admitted = 0 && Types\\arena_type_to_int\\decimal_cell(arena type) != 0 && of_other = Types\\arena_to_ref_lmx\\integer(arena)
                        admitted := 1
                    if: admitted = 0 && Types\\arena_type_to_int\\bigint_cell(arena type) != 0 && Walk\\arena_type_to_int\\integral(arena of_other) != 0
                        admitted := 1
                    if: admitted = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the initial value to the declared TYPE")
                    ---
                return: Interpreter\\state_type_slot_to_int_placed\\computed(state type chosen)
        ---
        state_type_to_int_library:
            state :@InterpreterState
            type :@KernelLmx
            return: int
            # 1 where type is one that C does not have: `bigint`, `decimal`, `real`
            is:
                arena :@KernelArena state\\arena
                return: (cast: (int) (Types\\arena_type_to_int\\decimal_cell(arena type) != 0 || Types\\arena_type_to_int\\bigint_cell(arena type) != 0 || Types\\arena_type_to_int\\real_cell(arena type) != 0))
        ---
        state_slot_to_int:
            state :@InterpreterState
''', 1),
    # a conditional between a branch of a library TYPE and another: the table of pairs
    ('''                # two written numbers, of which one at least has a fraction: the value stays a written one, as open as it was, and the place that takes it gives it its TYPE
''', '''                # a branch of a library TYPE: the TYPE of both is the table of pairs' (a written number beside it is taken as it), no row: refused
                of_chosen_told :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state chosen)
                of_other_told :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state other)
                of_library :@KernelLmx 0
                if: of_other_told != 0 && Interpreter\\state_type_to_int_library\\is(state of_other_told) != 0
                    of_library := of_other_told
                if: of_chosen_told != 0 && Interpreter\\state_type_to_int_library\\is(state of_chosen_told) != 0
                    of_library := of_chosen_told
                if: of_library != 0
                    if: of_chosen_told != 0 && of_other_told != 0 && of_chosen_told != of_other_told && CommonTable\\arena_left_right_to_ref_lmx\\find(arena of_chosen_told of_other_told) = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "there is no common TYPE for these two")
                    flow := Interpreter\\state_slot_to_int\\computed(state chosen)
                    if: flow != Interpreter\\flows\\next
                        return: flow
                    return: InterpreterNumbers\\state_type_value_to_int\\placed(state of_library state\\answer)
                # two written numbers, of which one at least has a fraction: the value stays a written one, as open as it was, and the place that takes it gives it its TYPE
''', 1),
    # a written fraction beside a branch of a machine TYPE is a double, as the C that the translator writes reads it (C99 6.5.15; LMX_semantics :640, literal conversions)
    ('''                unchosen :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state other)
                if: unchosen = 0
''', '''                unchosen :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state other)
                if: unchosen = 0 && Printer\\arena_place\\field(arena other) = Printer\\field\\literal
                    of_written :int Interpreter\\state_slot_to_int\\computed(state other)
                    if: of_written != Interpreter\\flows\\next
                        return: of_written
                    if: state\\answer\\type = 0 && state\\answer\\floating != 0
                        unchosen := Literal\\arena_spelled\\system(arena "double")
                if: unchosen = 0
''', 1),
    ('''                    if: answer\\floating != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a written number with a fraction is decimal, which the interpreter does not hold yet")
                    taken := Static\\arena_negative_magnitude_to_ref_lmx\\holding(arena answer\\negative answer\\magnitude)
                common :@KernelLmx taken
''', '''                    if: answer\\floating != 0
                        if: Types\\item_to_ref_lmx\\numeric(unchosen) = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a written number with a fraction is decimal, which the interpreter does not hold yet")
                        taken := Literal\\arena_spelled\\system(arena "double")
                    else:
                        taken := Static\\arena_negative_magnitude_to_ref_lmx\\holding(arena answer\\negative answer\\magnitude)
                common :@KernelLmx taken
''', 1),
    # an actual: the input's TYPE is the place
    ('''                                    else:
                                        flow := Interpreter\\state_slot_to_int\\computed(state valued)
''', '''                                    else:
                                        flow := %s(state Interpreter\\state_group_position_to_ref_lmx\\input_type(state callee\\parent target) valued)
''' % PLACED, 1),
    # a declaration with a value
    ('''                            flow := Interpreter\\state_slot_to_int\\computed(state value_at)
''', '''                            flow := %s(state type value_at)
''' % PLACED, 1),
    ('''                                    flow := Interpreter\\state_slot_to_int\\computed(state valued)
                                if: flow = Interpreter\\flows\\next
                                    record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state kind state\\answer)''', '''                                    flow := %s(state kind valued)
                                if: flow = Interpreter\\flows\\next
                                    record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state kind state\\answer)''' % PLACED, 1),
    # an assignment `:=`
    ('''                flow :int Interpreter\\state_slot_to_int\\computed(state cells + 1U)
                if: flow != Interpreter\\flows\\next
                    return: flow
                if: Printer\\arena_name_word\\equals(arena word ":=") = 0
''', '''                assigned_to :@KernelLmx 0
                if: Printer\\arena_name_word\\equals(arena word ":=") != 0
                    assigned_to := of_record
                flow :int %s(state assigned_to cells + 1U)
                if: flow != Interpreter\\flows\\next
                    return: flow
                if: Printer\\arena_name_word\\equals(arena word ":=") = 0
''' % PLACED, 1),
    # a result
    ('''                    flow := Interpreter\\state_slot_to_int\\computed(state given_cells)
''', '''                    flow := %s(state type given_cells)
''' % PLACED, 1),
    # the input's TYPE at a position, as it is declared
    ('''            input_array:
''', '''            # the TYPE of the input at position of group as its head writes it; 0 where it writes none that is known here (an automatic `T`)
            input_type:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                seen :size_t 0U
                at :size_t 0U
                while: at < length(group)
                    if: Builder\\list_place_to_int\\cell(state\\list cells + at) = Builder\\cells\\declaration
                        if: Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena cells + at)) = 0
                            if: seen = position
                                declared :@KernelLmx 0
                                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared)
                                if: head != 0
                                    if: Interpreter\\state_group_label_marker_to_int\\is_type(state group head) != 0
                                        return: 0
                                    return: Interpreter\\state_word_to_ref_lmx\\typed(state head)
                                # an input with no value written, `v :decimal`: its record says the absence of that TYPE
                                of_record :@KernelLmx Records\\value\\type_of((cast: (@byte) (cells + at)@))
                                if: of_record = 0
                                    return: 0
                                written_as :@KernelTypeFields (cast: (@KernelTypeFields) of_record\\storage)
                                if: written_as\\family = Types\\arena_to_ref_lmx\\absent_size(arena)
                                    return: (cast: (@KernelLmx) (written_as\\target)@)
                                return: of_record
                            seen := seen + 1U
                        ---
                    at := at + 1U
                return: 0
            input_array:
''', 1),
])

# two lines of interpreter_check held the refusals of before. That test is built without the number package, so the programs go on to the declaration of a `decimal`
# and get the words of a build without the library; the values are checked in condp_interpreted
edit("../tests/interpreter_check.lm2", [
    ('(value = 3))" 0 "a conditional whose other branch has no TYPE that is told without evaluating it is not interpreted yet" "" 0 0)', '(value = 3))" 0 "the library of this method is not among the components of the build (packages: number): number.decimal" "" 0 0)', 1),
    ('(value = 3))" 0 "a written number with a fraction is decimal, which the interpreter does not hold yet" "" 0 0)', '(value = 3))" 0 "the library of this method is not among the components of the build (packages: number): number.decimal" "" 0 0)', 1),
])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: the interpreter takes a conditional at a library place as each branch alone")

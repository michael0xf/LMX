#!/usr/bin/env python3
# An Array declared from a value that is an Array (opus, 28 December): a name, a path and a method's `[]T` result were taken; `c ? x : y` of two Arrays was refused («An
# operator applied to a whole Array»). The branch taken is held once, and the declaration takes it as it takes a name: its elements and its length, the TYPE of the place stays.
#   python3 -B apply.py TREE   (walk.lm2, interpreter.lm2; over release 229 with the parts of 230)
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
        assert t.count(old) == count, (name, old[:80], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("walk.lm2", [
    ('''                        given_array :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state given_last)
                        named_text :int''', '''                        # `c ? x : y` of two Arrays: the branch taken is held once and stands for the value
                        chosen_held :int 0
                        chosen_at :@@ Walk\\state_conditional_to_ref_ref\\of(state given_last)
                        if: chosen_at != 0
                            chosen_said :int Walk\\state_slot_indent_text_to_int_chosen\\held(state given_last chosen_at kind text indent)
                            if: chosen_said > 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: chosen_said
                            if: chosen_said = 0
                                chosen_held := 1
                                source_cell := given_last
                        given_array :@KernelLmx 0
                        if: chosen_held = 0
                            given_array := Walk\\state_array_of_to_ref_lmx\\of(state given_last)
                        named_text :int''', 1),
    ('''                        if: given_array = 0 && named_text = 0
                            asked_held :int''', '''                        if: given_array = 0 && named_text = 0 && chosen_held = 0
                            asked_held :int''', 1),
    ('''        state_array_of_to_ref_lmx:
''', '''        state_slot_indent_text_to_int_chosen:
            state :@WalkState
            slot :@@
            chosen :@@
            kind :@KernelLmx
            text :@LowerText
            indent :size_t
            return: int
            # `c ? x : y` as the value of an Array of TYPE kind: written as `lm_vN` taking the branch of c, which the slot then stands for; -1 where a branch is no Array of one
            # element TYPE with the other
            held:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) ((cast: (@KernelLmx) chosen@))\\storage)
                first :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state cells + 1U)
                second :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state cells + 2U)
                if: first = 0 || second = 0
                    return: -1
                first_fields :@KernelTypeFields (cast: (@KernelTypeFields) first\\storage)
                second_fields :@KernelTypeFields (cast: (@KernelTypeFields) second\\storage)
                if: (cast: (@KernelLmx) (first_fields\\target)@) != (cast: (@KernelLmx) (second_fields\\target)@)
                    return: -1
                branch :size_t 1U
                while: branch < 3U
                    taken :@KernelLmx first
                    if: branch = 2U
                        taken := second
                    admitted :int Walk\\state_array_lengths_to_int\\admits(state kind taken 0 0)
                    if: admitted = 1
                        return: Walk\\state_rule_to_int\\refuse(state "an Array of a written shape takes exactly the count of its extents")
                    if: admitted = 3
                        return: Walk\\state_form_to_int\\note(state "an Array source of other written axes or of another element TYPE" 0)
                    branch := branch + 1U
                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_v") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " :@KernelLmx 0\\n") != 0
                    return: 2
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "if: ") != 0
                    return: 2
                condition_said :int Walk\\state_slot_text_to_int\\node(state cells text)
                if: condition_said != 0
                    return: condition_said
                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                    return: 2
                branch := 1U
                while: branch < 3U
                    if: branch = 2U && (LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "else:\\n") != 0)
                        return: 2
                    if: LowerOut\\text_count_to_int\\spaces(text indent + 4U) != 0 || LowerOut\\text_word_to_int\\add(text "lm_v") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " := ") != 0
                        return: 2
                    branch_said :int Walk\\state_slot_text_to_int\\node(state cells + branch text)
                    if: branch_said != 0
                        return: branch_said
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                    branch := branch + 1U
                if: Walk\\state_slot_serial_to_int\\hold(state slot serial) != 0
                    return: 2
                return: 0
        ---
        state_array_of_to_ref_lmx:
''', 1),
])
edit("interpreter.lm2", [
    ('''                if: Interpreter\\state_type_slot_to_int\\written(state type slot) != 0
                    built :int Interpreter\\state_type_slot_to_int\\listed(state type slot)
''', '''                # `c ? x : y` of Arrays: the condition, then the branch taken stands for the value
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena slot) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "?:") != 0 && length((cast: (@KernelLmx) slot@)) = 3U
                    branch_cells :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)
                    told :int Interpreter\\state_slot_to_int\\computed(state branch_cells)
                    if: told != Interpreter\\flows\\next
                        return: told
                    condition :@StaticValue state\\answer
                    if: condition\\floating = 3
                        return: Interpreter\\state_rule_to_int\\refuse(state "no row for this sign and these TYPEs: decimal")
                    held_true :int 0
                    if: condition\\floating != 0
                        held_true := (cast: (int) (condition\\floated != (cast: (ldouble) 0)))
                    else:
                        held_true := (cast: (int) (condition\\magnitude != 0ULL))
                    if: held_true != 0
                        return: Interpreter\\state_type_slot_object_to_int\\given(state type branch_cells + 1U object)
                    return: Interpreter\\state_type_slot_object_to_int\\given(state type branch_cells + 2U object)
                if: Interpreter\\state_type_slot_to_int\\written(state type slot) != 0
                    built :int Interpreter\\state_type_slot_to_int\\listed(state type slot)
''', 1),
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
print("applied: an Array declared from `?:` of Arrays")

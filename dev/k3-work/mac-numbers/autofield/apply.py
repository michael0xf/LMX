#!/usr/bin/env python3
# A call through a field that holds a method with an automatic TYPE input (opus and fable_pc, 28 December; WALK-NOTES section 79, (2)): «a field call is written by the method
# named in the field's declaration», so `T` is filled as at a direct call. Such a method has one function for each TYPE and no one machine address: the field keeps the
# method's node, and the call is the direct call of the declared method. A store into such a field would not be heard, so it is refused by words.
#   python3 -B apply.py TREE   (walk.lm2; over release 228, after autoarray/)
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
    # the call: typed as a call through the field, it is written as the direct one
    ('''                # the actuals were paths of their own (`Expression\\forms\\conditional`): the place of the last of them is no place of this call, which is no constant of the program
''', '''                # a field that holds a method with an automatic TYPE input: T is filled as at a direct call, and the call is the direct call of the method of the field's declaration
                if: generic != 0 && field_cell != 0
                    field_cell := 0
                    field_owner := 0
                    field_model := 0
                    bare_place := 0
                # the actuals were paths of their own (`Expression\\forms\\conditional`): the place of the last of them is no place of this call, which is no constant of the program
''', 1),
    # the store, as a statement
    ('''                            return: Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        each_named := each_named + 1U
''', '''                            return: Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        fielded :@KernelLmx Walk\\state_slot_to_ref_lmx_fielded\\automatic(state written + each_named)
                        if: fielded != 0
                            state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) fielded))
                            return: Walk\\state_rule_to_int\\refuse(state "a field that holds a method with an automatic TYPE input is not stored into")
                        each_named := each_named + 1U
''', 1),
    ('''        state_slot_const_written:
''', '''        state_slot_to_ref_lmx_fielded:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            # the method with an automatic TYPE input that the written target holds, where the target is a field of a method; 0 for every other target
            automatic:
                arena :@KernelArena state\\arena
                leaf :@@ Walk\\state_grouped_to_ref_ref\\left(state slot)
                if: Printer\\arena_place\\field(arena leaf) != Printer\\field\\frame
                    return: 0
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 0
                outcome :int Walk\\state_slot_out_to_int\\type(state leaf shown)
                state\\top := state\\top - 1U
                if: outcome != 0
                    return: 0
                field_at :@@ shown\\path_cell
                if: field_at = 0
                    return: 0
                value :@byte (cast: (@byte) field_at@)
                if: value = 0 || Records\\value\\type_of(value) != Types\\arena_to_ref_lmx\\pointer(arena)
                    return: 0
                held :@ ((cast: (@@) value))[0]
                if: held = 0 || Arena\\arena_address\\held_record(arena (cast: (@byte) held)) = 0 || Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                method :@KernelLmx (cast: (@KernelLmx) held)
                if: Walk\\state_slot_to_int\\callable(state (cast: (@@) @method)) = 0 || Walk\\state_auto_to_ref_lmx\\of_group(state Walk\\method_group_to_ref_lmx\\of(state method)) = 0
                    return: 0
                return: method
        ---
        state_slot_const_written:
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
print("applied: a field of a method with an automatic TYPE input is called as the method, and not stored into")

#!/usr/bin/env python3
# `a[i][j]` over computed axes (opus, 28 December): `a :[n][3]int`, then `a[1][2]` was refused «an index with an outside value (not a size) is not written yet». The TYPE of a
# computed Array writes no extent; its local description holds them, and the strides are read from it as the program runs, as for an Array held by a pointer (strides/).
#   python3 -B apply.py TREE   (walk.lm2; over release 228, after arrayq/ and strides/)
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
    ('''                        if: Walk\\state_name_to_int_pointed\\place(state base) = 0
''', '''                        if: Walk\\state_name_to_int_pointed\\place(state base) = 0 && Walk\\state_name_to_int_computed\\place(state base) = 0
''', 1),
    ('''                if: written = 0 && (base_name = 0 || Walk\\state_name_to_int_pointed\\place(state base_name) = 0)
''', '''                if: written = 0 && (base_name = 0 || (Walk\\state_name_to_int_pointed\\place(state base_name) = 0 && Walk\\state_name_to_int_computed\\place(state base_name) = 0))
''', 1),
    ('''        # the call that reads the extent of an axis of the Array name points to, as the program runs
''', '''        # 1 where name is a local whose declaration writes a computed extent, `[n]int`: its TYPE has no extents, its local description holds them
        state_name_to_int_computed:
            state :@WalkState
            name :@KernelLmx
            return: int
            place:
                arena :@KernelArena state\\arena
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := name
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                answer :int 0
                if: Walk\\state_into_to_int\\find(state @met) = 1 && met\\cell != 0 && Printer\\arena_place\\field(arena met\\cell) = Printer\\field\\declaration
                    declared :@KernelLmx 0
                    head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena met\\cell @declared)
                    if: head != 0
                        base :@KernelLmx Walk\\state_head_to_ref_lmx\\base(state head)
                        status :int 0
                        if: Builder\\arena_head_status_to_ref_lmx\\classify(arena head @status 0 0 base) = 0 && Walk\\state_computed_to_ref_lmx\\array(state head base) != 0
                            answer := 1
                state\\wanted := kept_wanted
                state\\found := kept_found
                return: answer
        ---
        # the call that reads the extent of an axis of the Array name points to, as the program runs
''', 1),
])
edit("interpreter.lm2", [
    ('''                    type := Interpreter\\state_word_to_ref_lmx\\typed(state head)
                    # two cells are the colon and the TYPE: a place with no value
''', '''                    type := Interpreter\\state_word_to_ref_lmx\\typed(state head)
                    # `[n][3]int`: the description of this place holds the extents, evaluated once here, as the compiled road makes it
                    sized_said :int Interpreter\\state_slot_type_to_int_sized\\computed(state slot @type)
                    if: sized_said != Interpreter\\flows\\next
                        return: sized_said
                    # two cells are the colon and the TYPE: a place with no value
''', 1),
    ('''        state_type_slot_name_count_to_int:
''', '''        state_slot_type_to_int_sized:
            state :@InterpreterState
            slot :@@
            type_out :@@KernelLmx
            return: int
            # where every axis of the declared TYPE is a square with one expression and one of them is no written number, the TYPE with the extents those give
            computed:
                arena :@KernelArena state\\arena
                type :@KernelLmx type_out@
                if: type = 0 || Interpreter\\state_type_to_ref_lmx\\element(state type) = 0 || Interpreter\\state_type_to_ref_lmx\\instanced(state type) != 0
                    return: Interpreter\\flows\\next
                axes_of :@KernelLmx Interpreter\\state_type_to_ref_lmx\\shape(state type)
                if: axes_of = 0 || length(axes_of) = 0U
                    return: Interpreter\\flows\\next
                open :int 0
                axis :size_t 0U
                while: axis < length(axes_of)
                    extent_record :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes_of axis))
                    if: extent_record = 0 || Records\\value\\type_of(extent_record) != Types\\arena_to_ref_lmx\\size(arena)
                        open := 1
                    axis := axis + 1U
                if: open = 0
                    return: Interpreter\\flows\\next
                found :@KernelLmx 0
                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena slot @found)
                if: head = 0
                    return: Interpreter\\flows\\next
                parts :@@ (cast: (@@) head\\storage)
                squares :size_t 0U
                at :size_t 0U
                while: at < length(head)
                    if: Builder\\arena_slot_to_size_t\\type_square(arena parts + at) != 0U
                        square :@KernelLmx (cast: (@KernelLmx) parts[at])
                        if: length(square) != 1U
                            return: Interpreter\\flows\\next
                        squares := squares + 1U
                    at := at + 1U
                if: squares != length(axes_of)
                    return: Interpreter\\flows\\next
                # the interpreter's own arena: it runs with no Thread too (tests/interpreter_check.lm2)
                extents :@KernelLmx Graph\\arena_parent_count\\create(arena 0 squares)
                if: extents = 0
                    return: Interpreter\\flows\\memory
                cells :@@ (cast: (@@) extents\\storage)
                axis := 0U
                at := 0U
                while: at < length(head)
                    if: Builder\\arena_slot_to_size_t\\type_square(arena parts + at) != 0U
                        written :@KernelLmx (cast: (@KernelLmx) parts[at])
                        flow :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) written\\storage))
                        if: flow != Interpreter\\flows\\next
                            return: flow
                        answer :@StaticValue state\\answer
                        if: answer\\floating != 0 || answer\\negative != 0 && answer\\magnitude != 0ULL
                            return: Interpreter\\state_failure_to_int\\raised(state (cast: (@char) 0))
                        extent_size :size_t (cast: (size_t) answer\\magnitude)
                        cells[axis] := (cast: (@) Records\\arena_description_source\\write(arena Types\\arena_to_ref_lmx\\size(arena) @extent_size))
                        if: cells[axis] = 0
                            return: Interpreter\\flows\\memory
                        axis := axis + 1U
                    at := at + 1U
                made :@KernelLmx Types\\arena_element_axes\\intern(arena Interpreter\\state_type_to_ref_lmx\\element(state type) extents)
                if: made = 0
                    return: Interpreter\\flows\\memory
                type_out@ := made
                return: Interpreter\\flows\\next
        ---
        state_type_slot_name_count_to_int:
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
print("applied: the strides of a computed Array are read from its description")

#!/usr/bin/env python3
# The strides of `m[i][j]` (opus, fable_pc, 27 December, 228): where the TYPE of the Array that is indexed writes an extent, it is used as before; where it does not and the name is a
# pointer place (`@[]T`, an input or a local), the extent is read as the program runs, from the target's own TYPE and length (LMX_semantics :2189 «the target's»), and where neither
# tells it the failure is `interpreter`. An Array held by its place keeps its own TYPE, so the same access is the diagnostic at translation. The interpreter derives a sole missing
# extent from the length as the translator already did for `[2][]T`. Over release 227, after arrayq/.   python3 -B apply.py TREE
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


edit("arrays.lm2", [(
    '''        query_source_to_ref_lmx:
''', '''        index_source_axis_to_size_t:
            source :@KernelLmx
            axis :size_t
            return: size_t
            # the extent of an axis of the Array that an index through a pointer designates, from its own TYPE, or the one its length fixes (LMX_semantics :2189; fable_pc,
            # 27 December: a pointer's strides are the target's, read as it runs); where neither tells it, the failure interpreter
            stride:
                if: source = 0
                    Thread\\raise_to_int\\failed("lmx: the failure interpreter: a dereference of a null pointer\\n", 1)
                    return: 0U
                size_t: rank := 0U, extent := 0U
                if: Arrays\\query_source_axis_to_int\\held((cast: (@) source) axis @rank @extent) != 0
                    Thread\\raise_to_int\\failed("lmx: the failure interpreter: an index needs an extent that neither the TYPE of the Array nor its length tells\\n", 1)
                    return: 0U
                return: extent
        ---
        query_source_to_ref_lmx:
''', 1)])

edit("layout.lm2", [(
    '''            quoted :@@''', '''            quoted :@@
            # the name of the Array that an index of three axes or more walks, while its offset is written (Walk state_axes_to_int linear)
            index_base :@KernelLmx''', 1)])

edit("walk.lm2", [
    # two axes: the inner extent
    ('''                    outside :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape 0U))
                    if: outside = 0 || Records\\value\\type_of(outside) != Types\\arena_to_ref_lmx\\size(arena) || (cast: (@size_t) outside)@ = 0U
                        return: Walk\\state_form_to_int\\note(state "square" "An index with an outside value (not a size) is not written yet.")
                    if: LowerOut\\text_char_to_int\\put(text '(') != 0 || ''', '''                    outside :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape 0U))
                    if: outside = 0 || Records\\value\\type_of(outside) != Types\\arena_to_ref_lmx\\size(arena) || (cast: (@size_t) outside)@ = 0U
                        if: Walk\\state_name_to_int_pointed\\place(state base) = 0
                            return: Walk\\state_form_to_int\\note(state "square" "An index of this Array needs an extent that its TYPE does not write, and its length cannot tell it: write the extent, or take the Array by a pointer (@[][]T), whose strides are the target's (LMX_semantics :2189).")
                        read_at_run :int Walk\\state_name_text_to_int_extent\\emitted(state base 1U text)
                        if: read_at_run != 0
                            return: read_at_run
                    else: if: LowerOut\\text_char_to_int\\put(text '(') != 0 || ''', 1),
    # three axes and more
    ('''                extent :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape rank - 1U))
                if: extent = 0 || Records\\value\\type_of(extent) != Types\\arena_to_ref_lmx\\size(arena)
                    return: Walk\\state_form_to_int\\note(state "square" "An axis list [i, j] needs the extent of each axis as a size; this extent is not one here.")
                if: LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                below :int Walk\\state_axes_to_int\\linear(state cells (rank - 1U) shape text)
                if: below != 0
                    return: below
                if: LowerOut\\text_word_to_int\\add(text ") * ") != 0 || LowerOut\\text_number_to_int\\write(text (cast: (@size_t) extent)@) != 0 || LowerOut\\text_word_to_int\\add(text "U + (") != 0
                    return: 2
''', '''                extent :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape rank - 1U))
                written :int (cast: (int) (extent != 0 && Records\\value\\type_of(extent) = Types\\arena_to_ref_lmx\\size(arena)))
                base_name :@KernelLmx state\\index_base
                if: written = 0 && (base_name = 0 || Walk\\state_name_to_int_pointed\\place(state base_name) = 0)
                    return: Walk\\state_form_to_int\\note(state "square" "An index of this Array needs an extent that its TYPE does not write: write the extent, or take the Array by a pointer (@[][][]T), whose strides are the target's (LMX_semantics :2189).")
                if: LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                below :int Walk\\state_axes_to_int\\linear(state cells (rank - 1U) shape text)
                if: below != 0
                    return: below
                if: LowerOut\\text_word_to_int\\add(text ") * ") != 0
                    return: 2
                if: written != 0
                    if: LowerOut\\text_number_to_int\\write(text (cast: (@size_t) extent)@) != 0 || LowerOut\\text_char_to_int\\put(text 'U') != 0
                        return: 2
                else:
                    read_at_run :int Walk\\state_name_text_to_int_extent\\emitted(state base_name (rank - 1U) text)
                    if: read_at_run != 0
                        return: read_at_run
                if: LowerOut\\text_word_to_int\\add(text " + (") != 0
                    return: 2
''', 1),
    ('''                    flat_outcome :int Walk\\state_axes_to_int\\linear(state slot (cast: (size_t) many) whole_shape text)
''', '''                    state\\index_base := deep_base
                    flat_outcome :int Walk\\state_axes_to_int\\linear(state slot (cast: (size_t) many) whole_shape text)
                    state\\index_base := 0
''', 1),
    # the two questions
    ('''        state_auto_call_to_int:
''', '''        # 1 where name is by its declaration a pointer place to an Array (`@[]T`), an input or a local: its TYPE is read as the Array's, its strides are the target's
        state_name_to_int_pointed:
            state :@WalkState
            name :@KernelLmx
            return: int
            place:
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := name
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                answer :int 0
                if: Walk\\state_into_to_int\\find(state @met) = 1 && met\\cell != 0
                    answer := (cast: (int) (Walk\\state_array_cell_to_int\\kind(state met\\cell) = 2))
                state\\wanted := kept_wanted
                state\\found := kept_found
                return: answer
        ---
        # the call that reads the extent of an axis of the Array name points to, as the program runs
        state_name_text_to_int_extent:
            state :@WalkState
            name :@KernelLmx
            axis :size_t
            text :@LowerText
            return: int
            emitted:
                library_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "index_source_axis_to_size_t")
                if: library_call = 0
                    return: Walk\\state_form_to_int\\note(state "square" "Reading an extent through a pointer needs an Array routine that is not in this kernel.")
                kept_callee :@KernelLmx state\\callee
                state\\callee := library_call
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text axis) != 0 || LowerOut\\text_word_to_int\\add(text "U)") != 0
                    return: 2
                state\\callee := kept_callee
                return: 0
        ---
        state_auto_call_to_int:
''', 1),
])

edit("interpreter.lm2", [(
    '''                    sized :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes each))
                    if: Records\\value\\type_of(sized) != Types\\arena_to_ref_lmx\\size(arena)
                        return: Interpreter\\state_rule_to_int\\refuse(state "an index of an Array whose inner extent is open is not interpreted yet")
                    inner := inner * ((cast: (@size_t) sized))@
''', '''                    sized :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes each))
                    if: Records\\value\\type_of(sized) != Types\\arena_to_ref_lmx\\size(arena)
                        # a sole extent that the TYPE leaves open is the one the length fixes, as the translator takes it
                        size_t: rank_told := 0U, told := 0U
                        if: Arrays\\query_source_axis_to_int\\held((cast: (@) record) each @rank_told @told) != 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "an index of an Array whose inner extent is open is not interpreted yet")
                        inner := inner * told
                    else:
                        inner := inner * ((cast: (@size_t) sized))@
''', 1), (
    '''                        sized_at :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes at))
                        extent := ((cast: (@size_t) sized_at))@
''', '''                        sized_at :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes at))
                        if: Records\\value\\type_of(sized_at) = Types\\arena_to_ref_lmx\\size(arena)
                            extent := ((cast: (@size_t) sized_at))@
                        else:
                            size_t: rank_held := 0U, derived := 0U
                            if: Arrays\\query_source_axis_to_int\\held((cast: (@) record) at @rank_held @derived) != 0
                                return: Interpreter\\state_rule_to_int\\refuse(state "an index of an Array whose inner extent is open is not interpreted yet")
                            extent := derived
''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: the strides of m[i][j] through a pointer")

#!/usr/bin/env python3
# `[](sizes)T` with a written list of sizes, and `[]([2 3])T` (opus, 28 December; ARRAY_STORAGE.en.md :70-73, :173: the sizes are taken once for each activation of the frame and
# stand in its local description; the same type as `[2][2][3][3]T`). The count of axes is that of the written list: of `sizes`' declaration, or of the square itself. A count of
# axes that only the running program knows is not written (opus: words).
#   python3 -B apply.py TREE   (walk.lm2, interpreter.lm2, arrays.lm2; after compindex/)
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


edit("arrays.lm2", [
    ('''        duplicate_fields_owner_to_ref_lmx:
''', '''        # one size of the Array `sizes` for the axis of a `[](sizes)T`: its count must still be the count of the axes, and a size is a nonnegative integer
        sizes_source_axis_count_to_size_t:
            source :@KernelLmx
            axis :size_t
            count :size_t
            return: size_t
            read:
                if: source = 0 || length(source) != count
                    Thread\\raise_to_int\\failed("lmx: the failure interpreter: [](sizes) takes the count of axes that the written list of sizes has\\n", 1)
                    return: 0U
                kind :@KernelTypeFields (cast: (@KernelTypeFields) ((cast: (@KernelLmx) Records\\value\\type_of((cast: (@byte) source))))\\storage)
                width :size_t Types\\item\\bytes((cast: (@KernelLmx) (kind\\target)@))
                size :longlong -1LL
                if: width = sizeof(int)
                    size := ((cast: (@int) source\\storage))[axis]
                if: width = sizeof(longlong)
                    size := ((cast: (@longlong) source\\storage))[axis]
                if: size < 0LL
                    Thread\\raise_to_int\\failed("lmx: the failure interpreter: [](sizes) takes sizes that are nonnegative integers\\n", 1)
                    return: 0U
                return: (cast: (size_t) size)
        ---
        duplicate_fields_owner_to_ref_lmx:
''', 1),
])

edit("walk.lm2", [
    # the computed TYPE: the rank is the count of the written sizes
    ('''                squares :size_t 0U
                slots :@@ (cast: (@@) head\\storage)
                at :size_t 0U
                while: at < length(head)
                    if: Builder\\arena_slot_to_size_t\\type_square(arena slots + at) != 0U
                        squares := squares + 1U
                    at := at + 1U
                if: squares = 0U
                    return: 0
                computed :@byte''', '''                sized_in :@@ Walk\\state_head_to_ref_ref_sizes\\of(state head)
                if: sized_in != 0
                    ranked :size_t Walk\\state_slot_to_size_t_sizes\\counted(state sized_in)
                    if: ranked = 0U
                        return: 0
                    base_cells :@@ (cast: (@@) head\\storage)
                    of_element :@KernelLmx Builder\\arena_word\\base(arena Names\\arena_slot\\lookup(arena base_cells + 2U))
                    if: of_element = 0
                        return: 0
                    return: Builder\\arena_element_count_to_ref_lmx\\array(arena of_element ranked 0)
                squares :size_t 0U
                slots :@@ (cast: (@@) head\\storage)
                at :size_t 0U
                while: at < length(head)
                    if: Builder\\arena_slot_to_size_t\\type_square(arena slots + at) != 0U
                        squares := squares + 1U
                    at := at + 1U
                if: squares = 0U
                    return: 0
                computed :@byte''', 1),
    ('''        state_view_to_ref_lmx:
''', '''        # the content of the bracket of a head `[](x)T`: the cell of `x`; 0 for every other head
        state_head_to_ref_ref_sizes:
            state :@WalkState
            head :@KernelLmx
            return: @@
            of:
                arena :@KernelArena state\\arena
                if: head = 0 || Records\\value\\type_of((cast: (@byte) head)) != Types\\arena_to_ref_lmx\\structure(arena) || length(head) != 3U
                    return: 0
                slots :@@ (cast: (@@) head\\storage)
                if: Builder\\arena_slot_to_size_t\\type_square(arena slots) = 0U || length((cast: (@KernelLmx) slots@)) != 0U
                    return: 0
                if: Printer\\arena_place\\field(arena slots + 1U) != Printer\\field\\group || length((cast: (@KernelLmx) slots[1])) != 1U
                    return: 0
                return: (cast: (@@) ((cast: (@KernelLmx) slots[1]))\\storage)
        ---
        # the count of the sizes that `[](x)T` names: of the written square `[2 3]`, or of the written list of the Array `x`; 0 where neither tells it
        state_slot_to_size_t_sizes:
            state :@WalkState
            slot :@@
            return: size_t
            counted:
                arena :@KernelArena state\\arena
                list :@@ slot
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\atom
                    named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    list := 0
                    # the declaration of the Array of sizes among the statements of the method, else among those of its group: its written list
                    body :@KernelLmx state\\method
                    pass :int 0
                    while: list = 0 && pass < 2
                        if: body != 0 && named != 0
                            cells_of :@@ (cast: (@@) body\\storage)
                            look :size_t 0U
                            while: list = 0 && look < length(body)
                                if: Printer\\arena_place\\field(arena cells_of + look) = Printer\\field\\declaration
                                    called :@KernelLmx 0
                                    Builder\\arena_place_declared_to_ref_lmx\\head(arena cells_of + look @called)
                                    declaration :@KernelLmx (cast: (@KernelLmx) cells_of[look])
                                    if: called = named && length(declaration) = 3U
                                        list := (cast: (@@) declaration\\storage) + 2U
                                # a written list the builder has made into the record of an Array: its length is the count
                                if: Printer\\arena_place\\field(arena cells_of + look) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells_of + look) = named && WalkText\\arena_slot_array_to_int\\array(arena cells_of + look) != 0
                                    return: length((cast: (@KernelLmx) cells_of[look]))
                                look := look + 1U
                        body := state\\group
                        pass := pass + 1
                if: list = 0 || Printer\\arena_place\\field(arena list) != Printer\\field\\square
                    return: 0U
                written :@KernelLmx (cast: (@KernelLmx) list@)
                cells :@@ (cast: (@@) written\\storage)
                many :size_t 0U
                at :size_t 0U
                while: at < length(written)
                    if: Printer\\arena_place\\field(arena cells + at) != Printer\\field\\string_mark && Printer\\arena_place\\field(arena cells + at) != Printer\\field\\comment
                        many := many + 1U
                    at := at + 1U
                return: many
        ---
        state_view_to_ref_lmx:
''', 1),
    ('''                    if: head != 0 && Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\structure(arena)
                        head_slots :@@ (cast: (@@) head\\storage)
                        squares :size_t 0U
''', '''                    # `[](x)T` takes its sizes as the declaration runs: no constant table holds it
                    if: head != 0 && Walk\\state_head_to_ref_ref_sizes\\of(state head) != 0
                        return: -1
                    if: head != 0 && Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\structure(arena)
                        head_slots :@@ (cast: (@@) head\\storage)
                        squares :size_t 0U
''', 1),
    # each extent of the declaration
    ('''                        extent_cell :@@ 0
                        if: extent_kind = Types\\arena_to_ref_lmx\\absent_size(arena)
                            extent_name :@KernelLmx 0
''', '''                        extent_cell :@@ 0
                        # `[](x)T`: the size of this axis is written in the square, or read from the Array x as the program runs
                        sizes_cell :@@ 0
                        if: extent_kind = Types\\arena_to_ref_lmx\\absent_size(arena)
                            sizes_name :@KernelLmx 0
                            sizes_head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena slot @sizes_name)
                            sizes_cell := Walk\\state_head_to_ref_ref_sizes\\of(state sizes_head)
                        if: sizes_cell != 0 && Printer\\arena_place\\field(arena sizes_cell) = Printer\\field\\square
                            literal_sizes :@KernelLmx (cast: (@KernelLmx) sizes_cell@)
                            literal_cells :@@ (cast: (@@) literal_sizes\\storage)
                            literal_at :size_t 0U
                            literal_seen :size_t 0U
                            while: extent_cell = 0 && literal_at < length(literal_sizes)
                                if: Printer\\arena_place\\field(arena literal_cells + literal_at) != Printer\\field\\string_mark && Printer\\arena_place\\field(arena literal_cells + literal_at) != Printer\\field\\comment
                                    if: literal_seen = axis
                                        extent_cell := literal_cells + literal_at
                                    literal_seen := literal_seen + 1U
                                literal_at := literal_at + 1U
                        if: sizes_cell != 0 && Printer\\arena_place\\field(arena sizes_cell) = Printer\\field\\atom
                            computed_extent := 1
                            reading :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "sizes_source_axis_count_to_size_t" "read")
                            if: reading = 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: Walk\\state_form_to_int\\note(state "array_extent" "[](sizes) needs an Array routine that this tree has not.")
                            state\\callee := known_call
                            if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: 2
                            state\\callee := reading
                            if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text Names\\arena_slot\\lookup(arena sizes_cell)) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text axis) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0 || LowerOut\\text_number_to_int\\write(text length(shape)) != 0 || LowerOut\\text_word_to_int\\add(text "U)),\\n") != 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: 2
                            state\\callee := 0
                            axis := axis + 1U
                            continue
                        if: sizes_cell = 0 && extent_kind = Types\\arena_to_ref_lmx\\absent_size(arena)
                            extent_name :@KernelLmx 0
''', 1),
])

edit("interpreter.lm2", [
    ('''                arena :@KernelArena state\\arena
                type :@KernelLmx type_out@
                if: type = 0 || Interpreter\\state_type_to_ref_lmx\\element(state type) = 0''', '''                arena :@KernelArena state\\arena
                type :@KernelLmx type_out@
                # `[](x)T`: no TYPE by the head alone; its axes are the sizes of x, or of the written square, taken once here
                sized_found :@KernelLmx 0
                sized_head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena slot @sized_found)
                asking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: asking = 0
                    return: Interpreter\\flows\\memory
                sized_cell :@@ Walk\\state_head_to_ref_ref_sizes\\of(asking sized_head)
                if: sized_cell != 0
                    head_slots :@@ (cast: (@@) sized_head\\storage)
                    of_element :@KernelLmx Builder\\arena_word\\base(arena Names\\arena_slot\\lookup(arena head_slots + 2U))
                    if: of_element = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                    from_array :@KernelLmx 0
                    literal_list :@KernelLmx 0
                    ranked :size_t 0U
                    if: Printer\\arena_place\\field(arena sized_cell) = Printer\\field\\square
                        literal_list := (cast: (@KernelLmx) sized_cell@)
                        ranked := Walk\\state_slot_to_size_t_sizes\\counted(asking sized_cell)
                    else:
                        from_array := (cast: (@KernelLmx) Interpreter\\state_slot_to_ref_byte\\arrayed(state sized_cell))
                        if: from_array != 0
                            ranked := length(from_array)
                    if: ranked = 0U
                        return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                    of_axes :@KernelLmx Graph\\arena_parent_count\\create(arena 0 ranked)
                    if: of_axes = 0
                        return: Interpreter\\flows\\memory
                    into :@@ (cast: (@@) of_axes\\storage)
                    one_at :size_t 0U
                    seen_at :size_t 0U
                    while: seen_at < ranked
                        size_here :size_t 0U
                        if: from_array != 0
                            size_here := Arrays\\sizes_source_axis_count_to_size_t\\read(from_array seen_at ranked)
                        else:
                            literal_cells :@@ (cast: (@@) literal_list\\storage)
                            while: one_at < length(literal_list) && (Printer\\arena_place\\field(arena literal_cells + one_at) = Printer\\field\\string_mark || Printer\\arena_place\\field(arena literal_cells + one_at) = Printer\\field\\comment)
                                one_at := one_at + 1U
                            said :int Interpreter\\state_slot_to_int\\computed(state literal_cells + one_at)
                            if: said != Interpreter\\flows\\next
                                return: said
                            answered :@StaticValue state\\answer
                            size_here := (cast: (size_t) answered\\magnitude)
                            one_at := one_at + 1U
                        into[seen_at] := (cast: (@) Records\\arena_description_source\\write(arena Types\\arena_to_ref_lmx\\size(arena) @size_here))
                        if: into[seen_at] = 0
                            return: Interpreter\\flows\\memory
                        seen_at := seen_at + 1U
                    of_sized :@KernelLmx Types\\arena_element_axes\\intern(arena of_element of_axes)
                    if: of_sized = 0
                        return: Interpreter\\flows\\memory
                    type_out@ := of_sized
                    return: Interpreter\\flows\\next
                if: type = 0 || Interpreter\\state_type_to_ref_lmx\\element(state type) = 0''', 1),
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
print("applied: [](sizes) with a written list of sizes, and []([2 3])")

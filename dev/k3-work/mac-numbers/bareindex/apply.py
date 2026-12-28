#!/usr/bin/env python3
# `source[i]` through a bare `@`, where the Array's element TYPE is known only as the program runs (fable_pc, 27 December: an index is one operation on the Array descriptor, the kernel
# owes it on both roads; opus, mac-opus, 28 December: the library's arrayRead and arrayWrite are written over it). The TYPE is that of the place the value goes to, as for a step by name.
#   python3 -B apply.py TREE   (names.lm2, walk.lm2, interpreter.lm2; over release 229 or 230)
import pathlib, re, shutil, sys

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


edit("names.lm2", [
    ('''        slot_bytes_count_spelled_place_kept_to_ref:
''', '''        # `p[i] := v` of a number through a bare `@`: into the element of an Array of numbers, in its TYPE, by the table; a Structure's entry takes no number
        entry_index_bytes_count_spelled_value_to_int:
            source :@KernelLmx
            index :longlong
            spelled :@char
            value :@
            named :@char
            return: int
            written:
                if: source = 0
                    Platform\\text\\abort("a dereference of a null pointer\\n")
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                from :@KernelLmx Types\\arena_spelled_description\\get(arena spelled)
                of_source :@KernelLmx Records\\value\\type_of((cast: (@byte) source))
                element :@KernelLmx 0
                if: of_source != 0
                    shape :@KernelTypeFields (cast: (@KernelTypeFields) of_source\\storage)
                    if: shape\\family = Types\\arena_to_ref_lmx\\characters(arena) && (shape\\target)@ != 0
                        element := (cast: (@KernelLmx) (shape\\target)@)
                if: element = 0 || ConversionTable\\arithmetic_class\\of(arena element) < 0
                    c.fputs("a number is not written through a pointer into what is no Array of numbers: " c.stderr)
                    c.fputs(named c.stderr)
                    Platform\\text\\abort("\\n")
                if: index < 0LL || (cast: (ulonglong) index) >= (cast: (ulonglong) length(source))
                    c.fputs("an index beyond the length of the Array that the pointer holds: " c.stderr)
                    c.fputs(named c.stderr)
                    Platform\\text\\abort("\\n")
                at :@ (cast: (@) ((cast: (@byte) source\\storage) + (cast: (size_t) index) * Types\\item\\bytes(element)))
                if: from = element
                    c.memcpy(at value Types\\item\\bytes(element))
                    return: 0
                if: from != 0 && ConversionTable\\admits\\allowed(arena from element) != 0
                    if: Names\\arena_from_value_into_place\\converted(arena from value element at) = 0
                        return: 0
                Platform\\text\\abort("the conversion table has no route from the TYPE of the value to the TYPE of the element\\n")
                return: 1
        ---
        # `p[i] := 0` through a bare `@`: a written 0 is the null address where the entry holds an address, and the number 0 where p holds an Array of numbers
        entry_index_bytes_count_zero_to_int:
            source :@KernelLmx
            index :longlong
            named :@char
            return: int
            written:
                if: source = 0
                    Platform\\text\\abort("a dereference of a null pointer\\n")
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                of_source :@KernelLmx Records\\value\\type_of((cast: (@byte) source))
                element :@KernelLmx 0
                if: of_source != 0
                    shape :@KernelTypeFields (cast: (@KernelTypeFields) of_source\\storage)
                    if: shape\\family = Types\\arena_to_ref_lmx\\characters(arena) && (shape\\target)@ != 0
                        element := (cast: (@KernelLmx) (shape\\target)@)
                if: element != 0 && ConversionTable\\arithmetic_class\\of(arena element) >= 0
                    if: index < 0LL || (cast: (ulonglong) index) >= (cast: (ulonglong) length(source))
                        c.fputs("an index beyond the length of the Array that the pointer holds: " c.stderr)
                        c.fputs(named c.stderr)
                        Platform\\text\\abort("\\n")
                    c.memset(((cast: (@byte) source\\storage) + (cast: (size_t) index) * Types\\item\\bytes(element)) 0 Types\\item\\bytes(element))
                    return: 0
                (Records\\owner_entry_to_ref_ref\\entry(source index))@ := 0
                return: 0
        ---
        # an element of what a bare `@` holds, in the TYPE `spelled` that its place states: the address of the element, or of the converted value in `place`
        entry_index_bytes_count_spelled_place_to_ref:
            source :@KernelLmx
            index :longlong
            spelled :@char
            place :@
            named :@char
            return: @
            typed:
                if: source = 0
                    Platform\\text\\abort("a dereference of a null pointer\\n")
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                into :@KernelLmx Types\\arena_spelled_description\\get(arena spelled)
                of_source :@KernelLmx Records\\value\\type_of((cast: (@byte) source))
                at :@ 0
                from :@KernelLmx 0
                if: of_source != 0
                    shape :@KernelTypeFields (cast: (@KernelTypeFields) of_source\\storage)
                    if: shape\\family = Types\\arena_to_ref_lmx\\characters(arena) && (shape\\target)@ != 0
                        element :@KernelLmx (cast: (@KernelLmx) (shape\\target)@)
                        if: ConversionTable\\arithmetic_class\\of(arena element) >= 0
                            if: index < 0LL || (cast: (ulonglong) index) >= (cast: (ulonglong) length(source))
                                c.fputs("an index beyond the length of the Array that the pointer holds: " c.stderr)
                                c.fputs(named c.stderr)
                                Platform\\text\\abort("\\n")
                            from := element
                            at := (cast: (@) ((cast: (@byte) source\\storage) + (cast: (size_t) index) * Types\\item\\bytes(element)))
                if: from = 0
                    # an entry of a Structure, or of an Array of addresses, is an address (plan item 37): no number is read out of it
                    Platform\\text\\abort("the conversion table has no route from an entry of a Structure to a number: an index of it gives the address of the entry\\n")
                if: from = into
                    return: at
                if: from != 0 && into != 0 && ConversionTable\\admits\\allowed(arena from into) != 0
                    if: Names\\arena_from_value_into_place\\converted(arena from at into place) = 0
                        return: place
                Platform\\text\\abort("the conversion table has no route from the TYPE of the element to the TYPE of its place\\n")
                return: 0
        ---
        slot_bytes_count_spelled_place_kept_to_ref:
''', 1),
])

# the walk may call only the library groups it lists: the reader takes the next number of that list
walk_text = (K / "walk.lm2").read_bytes().decode("utf-8")
head = walk_text.index("        size_t_to_ref_char_group:")
tail = walk_text.index("return: 0", head)
line_start = walk_text.rfind("\n", 0, tail) + 1
last = max(int(n) for n in re.findall(r"if: at = (\d+)U", walk_text[head:tail]))
ends = "\r\n" if "\r\n" in walk_text else "\n"
entry = "                if: at = %dU" % (last + 1) + ends + '                    return: "Names\\\\entry_index_bytes_count_spelled_place_to_ref"' + ends
entry += "                if: at = %dU" % (last + 2) + ends + '                    return: "Names\\\\entry_index_bytes_count_spelled_value_to_int"' + ends
entry += "                if: at = %dU" % (last + 3) + ends + '                    return: "Names\\\\entry_index_bytes_count_zero_to_int"' + ends
(K / "walk.lm2").write_bytes((walk_text[:line_start] + entry + walk_text[line_start:]).encode("utf-8"))

edit("walk.lm2", [
    # where the element's TYPE is found as the program runs: `p[i]` of a bare `@`, of no Structure named
    ('''            # 1 where the node is `p[i]` and what is known when the program is translated, the Structure of p and a written i, says that the entry is no Structure or that there is none
            scalar:
''', '''            # 1 where the node is `p[i]` of a bare `@`, of no Structure named
            bare:
                arena :@KernelArena state\\arena
                if: Walk\\state_slot_to_int_entry\\indexed(state slot) = 0
                    return: 0
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                answer :int 0
                state\\wanted := Names\\arena_bytes_count\\intern(arena (cast: (@char) label\\storage) length(label) - 1U)
                state\\found := 0
                if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1
                    answer := (cast: (int) (state\\found = Types\\arena_to_ref_lmx\\pointer(arena)))
                state\\wanted := kept_wanted
                state\\found := kept_found
                return: answer
            # 1 where the node is `p[i]` and what is known when the program is translated, the Structure of p and a written i, says that the entry is no Structure or that there is none
            scalar:
''', 1),
    # the writer: an entry whose place states an arithmetic TYPE is read as that TYPE
    ('''                kept_to :@KernelLmx state\\callee
                if: LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                state\\callee := entered
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@KernelLmx) ") != 0
                    return: 2
''', '''                kept_to :@KernelLmx state\\callee
                if: LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                # `source[i]` through a bare `@` in a place that states a number: the element is read in its own TYPE and given as that of the place
                stated_as :@KernelLmx Walk\\state_holder_to_ref_lmx_stated\\type(state holder)
                stated_word :@KernelLmx 0
                stated_place :size_t 0U
                if: stated_as != 0 && ConversionTable\\arithmetic_class\\of(arena stated_as) >= 0 && Walk\\state_slot_to_int_entry\\bare(state slot) != 0
                    stated_word := Types\\arena_type_to_ref_lmx\\system_name(arena stated_as)
                if: stated_word != 0
                    entered := Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "entry_index_bytes_count_spelled_place_to_ref" "typed")
                    if: entered = 0
                        return: Walk\\state_form_to_int\\note(state "an element through a bare pointer without the kernel's reader" 0)
                    if: state\\heads = 0
                        state\\heads := LowerOut\\to_ref_text\\new()
                    if: state\\heads = 0
                        return: 2
                    state\\stated_serial := state\\stated_serial + 1U
                    stated_place := state\\stated_serial
                    if: LowerOut\\text_word_to_int\\add(state\\heads "    lm_stated") != 0 || LowerOut\\text_number_to_int\\write(state\\heads stated_place) != 0 || LowerOut\\text_word_to_int\\add(state\\heads " :") != 0 || LowerOut\\text_lmx_to_int\\add(state\\heads stated_word) != 0 || LowerOut\\text_word_to_int\\add(state\\heads " 0\\n") != 0
                        return: 2
                    if: LowerOut\\text_word_to_int\\add(text "(cast: (@") != 0 || LowerOut\\text_lmx_to_int\\add(text stated_word) != 0 || LowerOut\\text_word_to_int\\add(text ") ") != 0
                        return: 2
                state\\callee := entered
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@KernelLmx) ") != 0
                    return: 2
''', 1),
    ('''                index :int Walk\\state_slot_text_to_int\\node(state (cast: (@@) holder\\storage) text)
                if: index != 0
                    return: index
                if: LowerOut\\text_word_to_int\\add(text ")))") != 0
                    return: 2
                return: 0
''', '''                index :int Walk\\state_slot_text_to_int\\node(state (cast: (@@) holder\\storage) text)
                if: index != 0
                    return: index
                if: stated_word != 0
                    if: LowerOut\\text_word_to_int\\add(text "), \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text stated_word) != 0 || LowerOut\\text_word_to_int\\add(text "\\", (cast: (@) @lm_stated") != 0 || LowerOut\\text_number_to_int\\write(text stated_place) != 0 || LowerOut\\text_word_to_int\\add(text "), \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text Names\\arena_bytes_count\\intern(arena (cast: (@char) label\\storage) length(label) - 1U)) != 0 || LowerOut\\text_word_to_int\\add(text "\\")))") != 0
                        return: 2
                    return: 0
                if: LowerOut\\text_word_to_int\\add(text ")))") != 0
                    return: 2
                return: 0
''', 1),
    # a store of a number into an element through a bare pointer
    ('''        state_holder_to_int_entry:
''', '''        # `p[i] := v` where p is a bare `@` and v a number: 0 written; -1 where the statement is no such store
        state_place_value_indent_text_to_int_element:
            state :@WalkState
            place :@@
            value :@@
            indent :size_t
            text :@LowerText
            return: int
            stored:
                arena :@KernelArena state\\arena
                if: state\\flat = 0 || Walk\\state_slot_to_int_entry\\indexed(state place) = 0
                    return: -1
                holder :@KernelLmx (cast: (@KernelLmx) place@)
                label :@KernelLmx Names\\arena_slot\\lookup(arena place)
                base :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) label\\storage) length(label) - 1U)
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                kept_callee :@KernelLmx state\\callee
                state\\wanted := base
                state\\found := 0
                seen :int Walk\\state_to_int\\find(state)
                held :@KernelLmx state\\found
                state\\wanted := kept_wanted
                state\\found := kept_found
                if: seen != 1 || held != Types\\arena_to_ref_lmx\\pointer(arena)
                    return: -1
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: -1
                outcome :int Walk\\state_slot_out_to_int\\type(state value shown)
                given :@KernelLmx shown\\type
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                state\\found := kept_found
                if: outcome != 0 || given = 0 || ConversionTable\\arithmetic_class\\of(arena given) < 0
                    return: -1
                word :@KernelLmx Types\\arena_type_to_ref_lmx\\system_name(arena given)
                if: word = 0
                    return: -1
                nought :int Walk\\state_slot_to_int\\written_zero(state value)
                writer :@KernelLmx 0
                if: nought != 0
                    writer := Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "entry_index_bytes_count_zero_to_int" "written")
                else:
                    writer := Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "entry_index_bytes_count_spelled_value_to_int" "written")
                if: writer = 0
                    return: Walk\\state_form_to_int\\note(state "a store into an element through a bare pointer without the kernel's writer" 0)
                state\\stated_serial := state\\stated_serial + 1U
                serial :size_t state\\stated_serial
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_element") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " :") != 0 || LowerOut\\text_lmx_to_int\\add(text word) != 0 || LowerOut\\text_word_to_int\\add(text " 0\\n") != 0
                    return: 2
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_element") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " := ") != 0
                    return: 2
                said :int Walk\\state_slot_text_to_int\\node(state value text)
                if: said != 0
                    return: said
                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0 || LowerOut\\text_count_to_int\\spaces(text indent) != 0
                    return: 2
                kept_to :@KernelLmx state\\callee
                state\\callee := writer
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@KernelLmx) ") != 0
                    return: 2
                state\\callee := kept_to
                state\\wanted := base
                state\\found := 0
                Walk\\state_to_int\\find(state)
                based :int Walk\\state_slot_text_to_int\\named(state place text)
                if: based != 0
                    return: based
                if: LowerOut\\text_word_to_int\\add(text "), (cast: (longlong) ") != 0
                    return: 2
                index :int Walk\\state_slot_text_to_int\\node(state (cast: (@@) holder\\storage) text)
                if: index != 0
                    return: index
                if: nought = 0
                    if: LowerOut\\text_word_to_int\\add(text "), \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text word) != 0 || LowerOut\\text_word_to_int\\add(text "\\", (cast: (@) @lm_element") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0
                        return: 2
                    if: LowerOut\\text_word_to_int\\add(text "), \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text base) != 0 || LowerOut\\text_word_to_int\\add(text "\\")\\n") != 0
                        return: 2
                else:
                    if: LowerOut\\text_word_to_int\\add(text "), \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text base) != 0 || LowerOut\\text_word_to_int\\add(text "\\")\\n") != 0
                        return: 2
                state\\wanted := kept_wanted
                state\\found := kept_found
                return: 0
        ---
        state_holder_to_int_entry:
''', 1),
    ('''                        if: place_outcome = 0 && Walk\\state_place_value_to_int_entry\\numbered(state inner inner + 1U) != 0
''', '''                        if: place_outcome = 0
                            stored_element :int Walk\\state_place_value_indent_text_to_int_element\\stored(state inner inner + 1U indent text)
                            if: stored_element >= 0
                                return: stored_element
                        if: place_outcome = 0 && Walk\\state_place_value_to_int_entry\\numbered(state inner inner + 1U) != 0
''', 1),
    # the same beside an operand of a comparison
    ('''                if: kind = Operations\\kinds\\assignment
                    return: 0
                sides :int found()
''', '''                if: kind = Operations\\kinds\\assignment
                    return: 0
                # `source[i] != 6`: an element through a bare pointer takes the TYPE of the operand beside it
                both :@@ (cast: (@@) holder\\storage)
                side :size_t 0U
                while: side < 2U && length(holder) = 2U
                    mine :@WalkType left
                    other :@WalkType right
                    if: side = 1U
                        mine := right
                        other := left
                    if: mine\\type = Types\\arena_to_ref_lmx\\pointer(state\\arena) && other\\type != 0 && ConversionTable\\arithmetic_class\\of(state\\arena other\\type) >= 0 && Walk\\state_slot_to_int_entry\\bare(state both + side) != 0
                        if: Walk\\state_holder_type_to_int_stated\\kept(state (cast: (@KernelLmx) both[side]) other\\type) = 0
                            return: 3
                        mine\\type := other\\type
                        return: 1
                    side := side + 1U
                sides :int found()
''', 1),
    # the route into a place
    ('''                if: Walk\\state_slot_to_int_entry\\value(state value) != 0 && Walk\\state_holder_type_to_int_stated\\taken(state (cast: (@KernelLmx) value@) into) != 0
                    return: 1
''', '''                if: Walk\\state_slot_to_int_entry\\value(state value) != 0 && Walk\\state_holder_type_to_int_stated\\taken(state (cast: (@KernelLmx) value@) into) != 0
                    return: 1
                # `x :int source[i]`: the place states the TYPE of the element found while the program runs
                if: into != 0 && Walk\\state_slot_to_int_entry\\bare(state value) != 0 && ConversionTable\\arithmetic_class\\of(state\\arena into) >= 0
                    if: Walk\\state_holder_type_to_int_stated\\kept(state (cast: (@KernelLmx) value@) into) != 0
                        return: 1
''', 1),
    # the TYPE of the node `p[i]` itself: that of its place where the place states a number
    ('''                if: celled != 0
                    out\\type := Types\\arena_to_ref_lmx\\pointer(arena)
''', '''                if: celled != 0
                    out\\type := 0
                    if: seen = 1 && held = Types\\arena_to_ref_lmx\\pointer(arena)
                        out\\type := Walk\\state_holder_to_ref_lmx_stated\\type(state holder)
                    if: out\\type = 0 || ConversionTable\\arithmetic_class\\of(arena out\\type) < 0
                        out\\type := Types\\arena_to_ref_lmx\\pointer(arena)
''', 1),
    # the same under arithmetic; an element is written by a square, so it is asked before what is no frame is refused
    ('''                name :@KernelLmx Names\\arena_slot\\lookup(arena node)
                if: field != Printer\\field\\frame || name = 0
                    return: -1
                holder :@KernelLmx (cast: (@KernelLmx) node@)
                found :int Walk\\state_slot_to_int_entry\\value(state node)
''', '''                name :@KernelLmx Names\\arena_slot\\lookup(arena node)
                if: Walk\\state_slot_to_int_entry\\bare(state node) != 0
                    if: type != 0
                        if: ConversionTable\\arithmetic_class\\of(arena type) < 0 || Walk\\state_holder_type_to_int_stated\\kept(state (cast: (@KernelLmx) node@) type) = 0
                            return: -1
                    return: 1
                if: field != Printer\\field\\frame || name = 0
                    return: -1
                holder :@KernelLmx (cast: (@KernelLmx) node@)
                found :int Walk\\state_slot_to_int_entry\\value(state node)
''', 1),
])
edit("interpreter.lm2", [
    ('''                if: kind = 0 && more = 0U && (Records\\value\\type_of(record) = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || Interpreter\\state_type_to_int_entry\\aimed(state Records\\value\\type_of(record)) != 0)
''', '''                # the Array a bare `@` holds: from here its elements are indexed as those of an Array held by name, in the TYPE it holds them
                if: kind = 0 && more = 0U && Records\\value\\type_of(record) = Types\\arena_to_ref_lmx\\pointer(arena)
                    held_array :@byte (cast: (@byte) ((cast: (@@) record))[0])
                    if: held_array != 0 && Arena\\arena_address\\held_value(arena held_array) != 0 && Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(held_array)) != 0
                        read_now :int Interpreter\\state_from_found_to_int\\needed(state state\\frame found)
                        if: read_now != Interpreter\\flows\\next
                            return: read_now
                        record := held_array
                        kind := Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(record))
                if: kind = 0 && more = 0U && (Records\\value\\type_of(record) = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || Interpreter\\state_type_to_int_entry\\aimed(state Records\\value\\type_of(record)) != 0)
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
print("applied: an element through a bare pointer in the TYPE its place states")

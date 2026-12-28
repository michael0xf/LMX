#!/usr/bin/env python3
# `source[i]` through a bare `@`, where the Array's element TYPE is known only as the program runs (fable_pc, 27 December: an index is one operation on the Array descriptor, the kernel
# owes it on both roads; opus, mac-opus, 28 December: the library's arrayRead and arrayWrite are written over it). The TYPE is that of the place the value goes to, as for a step by name.
#   python3 -B apply.py TREE   (names.lm2, walk.lm2; over release 229)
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
''', '''        # an element of what a bare `@` holds, in the TYPE `spelled` that its place states: the address of the element, or of the converted value in `place`
        entry_index_bytes_count_spelled_place_to_ref:
            source :@KernelLmx
            index :longlong
            spelled :@char
            place :@
            return: @
            typed:
                if: source = 0
                    Platform\\text\\abort("a dereference of a null pointer")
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
                                Platform\\text\\abort("an index beyond the length of the Array that the pointer holds")
                            from := element
                            at := (cast: (@) ((cast: (@byte) source\\storage) + (cast: (size_t) index) * Types\\item\\bytes(element)))
                if: from = 0
                    # a Structure, or an Array of addresses: the entry holds the address of the value's record
                    cell :@@ Records\\owner_entry_to_ref_ref\\entry(source index)
                    at := cell@
                    if: at = 0
                        Platform\\text\\abort("a dereference of a null pointer")
                    from := Records\\value\\type_of((cast: (@byte) at))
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
(K / "walk.lm2").write_bytes((walk_text[:line_start] + entry + walk_text[line_start:]).encode("utf-8"))

edit("walk.lm2", [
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
                if: stated_as != 0 && ConversionTable\\arithmetic_class\\of(arena stated_as) >= 0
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
                    if: LowerOut\\text_word_to_int\\add(text "), \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text stated_word) != 0 || LowerOut\\text_word_to_int\\add(text "\\", (cast: (@) @lm_stated") != 0 || LowerOut\\text_number_to_int\\write(text stated_place) != 0 || LowerOut\\text_word_to_int\\add(text "))))") != 0
                        return: 2
                    return: 0
                if: LowerOut\\text_word_to_int\\add(text ")))") != 0
                    return: 2
                return: 0
''', 1),
    # the route into a place
    ('''                if: Walk\\state_slot_to_int_entry\\value(state value) != 0 && Walk\\state_holder_type_to_int_stated\\taken(state (cast: (@KernelLmx) value@) into) != 0
                    return: 1
''', '''                if: Walk\\state_slot_to_int_entry\\value(state value) != 0 && Walk\\state_holder_type_to_int_stated\\taken(state (cast: (@KernelLmx) value@) into) != 0
                    return: 1
                # `x :int source[i]`: the place states the TYPE of the element found while the program runs
                if: into != 0 && Walk\\state_slot_to_int_entry\\indexed(state value) != 0 && ConversionTable\\arithmetic_class\\of(state\\arena into) >= 0
                    if: Walk\\state_holder_type_to_int_stated\\kept(state (cast: (@KernelLmx) value@) into) != 0
                        return: 1
''', 1),
    # the same under arithmetic
    ('''                found :int Walk\\state_slot_to_int_entry\\value(state node)
                if: found = 0 && Printer\\arena_name_word\\equals(arena name "\\\\") != 0
''', '''                if: type != 0 && Walk\\state_slot_to_int_entry\\indexed(state node) != 0 && ConversionTable\\arithmetic_class\\of(arena type) >= 0
                    if: Walk\\state_holder_type_to_int_stated\\kept(state holder type) = 0
                        return: -1
                    return: 1
                found :int Walk\\state_slot_to_int_entry\\value(state node)
                if: found = 0 && Printer\\arena_name_word\\equals(arena name "\\\\") != 0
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

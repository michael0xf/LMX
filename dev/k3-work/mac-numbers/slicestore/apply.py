#!/usr/bin/env python3
# `a[s:e] := [7 8]`, `a[s:e] .: [9]`, `a[s:e] := b[s:e]`: a written list or another slice as the source of a store into a slice (opus, 28 December; TERNARY_AND_SLICES section 4).
# The source is made a new Array first, so a source that overlaps the places is read as it was. The translator refused both; the interpreter wrote a list as garbage, with no word
# (release 230 too: `a[0:2] := [7 8]` left 200 200).
#   python3 -B apply.py TREE   (walk.lm2, interpreter.lm2; over 231, whose slicelist refuses the list by the interpreter, with slicefixed, sliceflat and slicerow laid)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:100], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


walk = (K / "walk.lm2").read_bytes().decode("utf-8").replace("\r\n", "\n")
head = walk.index('                value_kind :int Printer\\arena_place\\field(arena value)\n')
tail = walk.index('                source :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state value)\n', head)
refused = walk[head:tail]
made = r'''                value_kind :int Printer\arena_place\field(arena value)
                # a written list (its square bears `[`), a slice (`b[1:3]`) or a row (`b[i][:]`) is first made an Array of its own
                made_of :int 0
                if: value_kind = Printer\field\square || value_kind = Printer\field\frame
                    of_value :@KernelLmx Names\arena_slot\lookup(arena value)
                    if: value_kind = Printer\field\square && (of_value = 0 || length(of_value) < 2U)
                        made_of := 1
                    if: of_value != 0 && length(of_value) > 1U && ((cast: (@char) of_value\storage))[length(of_value) - 1U] = '['
                        if: Walk\state_holder_from_to_int_marks\counted(state (cast: (@KernelLmx) value@) 0U) != 0
                            made_of := 1
                    if: Walk\state_slot_to_int_chain_value\sliced(state value) != 0
                        made_of := 1
                temporary :@KernelLmx 0
                if: made_of != 0
                    open_type :@KernelLmx Builder\arena_element_count_to_ref_lmx\array(arena element 1U 0)
                    name_text :@LowerText LowerOut\to_ref_text\new()
                    if: open_type = 0 || name_text = 0
                        return: 2
                    state\array_serial := state\array_serial + 1U
                    if: LowerOut\text_word_to_int\add(name_text "lm_v") != 0 || LowerOut\text_number_to_int\write(name_text state\array_serial) != 0
                        LowerOut\text_to_int\release(name_text)
                        return: 2
                    temporary := Names\arena_bytes_count\intern(arena name_text\bytes name_text\used)
                    LowerOut\text_to_int\release(name_text)
                    if: temporary = 0
                        return: 2
                    state\array_kind := open_type
                    state\array_name := temporary
                    state\array_square := value
                    filled :int Walk\state_slot_indent_text_to_int\array_local(state value indent text)
                    if: filled != 0
                        return: filled
'''
assert "A written list as the source of a store into a slice is not written yet." in refused and "A slice as the source of a store into a slice is not written yet." in refused, refused[:200]
edit("walk.lm2", [
    (refused, made),
    (r'''                source :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state value)
                listed :int 0
                if: source != 0''', r'''                source :@KernelLmx 0
                if: made_of = 0
                    source := Walk\state_array_of_to_ref_lmx\of(state value)
                listed :int made_of
                if: source != 0'''),
    (r'''                value_said :int Walk\state_slot_text_to_int\node(state value text)
                if: value_said != 0
                    return: value_said
                if: LowerOut\text_char_to_int\put(text '\n') != 0
                    return: 2
                storing :@KernelLmx''', r'''                if: temporary != 0
                    if: LowerOut\text_name_to_int\add(text temporary) != 0
                        return: 2
                else:
                    # the value that fills is a scalar: an operation over whole Arrays is refused by the words of every expression, never written as C over their addresses
                    if: listed = 0
                        shown :@WalkType Walk\state_to_ref_type\cell(state)
                        if: shown = 0
                            return: 2
                        kept_callee :@KernelLmx state\callee
                        kept_wanted :@KernelLmx state\wanted
                        typed :int Walk\state_slot_out_to_int\type(state value shown)
                        state\top := state\top - 1U
                        state\callee := kept_callee
                        state\wanted := kept_wanted
                        if: typed != 0
                            return: typed
                    value_said :int Walk\state_slot_text_to_int\node(state value text)
                    if: value_said != 0
                        return: value_said
                if: LowerOut\text_char_to_int\put(text '\n') != 0
                    return: 2
                storing :@KernelLmx'''),
])
edit("interpreter.lm2", [
    (r'''                # a written list as the source (`:=` and `.:`) is not written here yet: it is refused in the translator's words, never written as the address of the list
                if: Printer\arena_place\field(arena value) = Printer\field\square
                    list_word :@KernelLmx Names\arena_slot\lookup(arena value)
                    if: list_word = 0 || length(list_word) < 2U
                        return: Interpreter\state_rule_to_int\refuse(state "A written list as the source of a store into a slice is not written yet.")
''', r'''                # a written list: each element is had and converted to the element TYPE before the first write
                if: Printer\arena_place\field(arena value) = Printer\field\square
                    list_word :@KernelLmx Names\arena_slot\lookup(arena value)
                    if: list_word = 0 || length(list_word) < 2U
                        return: Interpreter\state_value_record_element_from_count_step_to_int_listed\stored(state value broadcast record element from count step)
'''),
    (r'''        state_destination_source_to_int:
''', r'''        # a written list as the source of a store into a slice: every element is had and converted to the element TYPE before the first write
        state_value_record_element_from_count_step_to_int_listed:
            state :@InterpreterState
            value :@@
            broadcast :int
            record :@KernelLmx
            element :@KernelLmx
            from :longlong
            count :size_t
            step :longlong
            return: int
            stored:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) value@)
                cells :@@ (cast: (@@) holder\storage)
                given_count :size_t 0U
                at_cell :size_t 0U
                while: at_cell < length(holder)
                    kind_of :int Printer\arena_place\field(arena cells + at_cell)
                    if: kind_of != Printer\field\comment && kind_of != Printer\field\string_mark
                        given_count := given_count + 1U
                    at_cell := at_cell + 1U
                if: given_count != count && (broadcast = 0 || given_count != 1U)
                    return: Interpreter\state_rule_to_int\refuse(state "the Array does not take that shape: its written extents and the source's differ")
                width :size_t Types\item\bytes(Arrays\arena_description\stored(arena Records\value\type_of((cast: (@byte) record))))
                held :@byte (cast: (@byte) Memory\count_size\allocate(given_count * width + 1U 1U))
                staged :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(1U sizeof(StaticValue)))
                if: held = 0 || staged = 0
                    return: Interpreter\flows\memory
                flow :int Interpreter\flows\next
                made :size_t 0U
                at_cell := 0U
                while: at_cell < length(holder) && flow = Interpreter\flows\next
                    kind_now :int Printer\arena_place\field(arena cells + at_cell)
                    if: kind_now != Printer\field\comment && kind_now != Printer\field\string_mark
                        flow := Interpreter\state_slot_to_int\computed(state cells + at_cell)
                        if: flow = Interpreter\flows\next && state\answer\state = Static\states\none
                            flow := Interpreter\state_rule_to_int\refuse(state "a call that gives no value is used as a value")
                        if: flow = Interpreter\flows\next
                            Memory\destination_source_count\copy((cast: (@byte) staged) (cast: (@byte) state\answer) sizeof(StaticValue))
                            flow := Interpreter\state_type_record_value_to_int\stored(state element held + made * width staged)
                            made := made + 1U
                    at_cell := at_cell + 1U
                if: flow = Interpreter\flows\next
                    base :@byte (cast: (@byte) record\storage)
                    at :longlong from
                    k :size_t 0U
                    while: k < count
                        one :size_t k
                        if: given_count = 1U
                            one := 0U
                        Memory\destination_source_count\copy(base + (cast: (size_t) at) * width, held + one * width, width)
                        k := k + 1U
                        if: k < count
                            at := at + step
                Memory\address\free(held)
                Memory\address\free(staged)
                return: flow
        ---
        state_destination_source_to_int:
'''),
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
print("applied: a written list or a slice as the source of a store into a slice")

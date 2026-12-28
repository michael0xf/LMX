#!/usr/bin/env python3
# `sys.descriptor(a)` of an Array value (opus, 28 December; LMX_semantics «get-descriptor»): a Structure of the three addresses of the header's fields, `parent` (`@@lmx`),
# `length` (`@size_t`), `storage` (`@@`), in that order: the live fields, no copy, so `(d\length)@ := n` changes the Array. Its Model is `LmxDescriptor`, so a place that
# takes the value has the fields by their names. The system TYPE branch (`sys.descriptor(type(a))`) stays as it was.
#   python3 -B apply.py TREE   (arrays.lm2, walk.lm2, interpreter.lm2; over release 228)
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
''', '''        # `sys.descriptor(S)` of an Array value: a new Structure whose three cells hold the addresses of S's own header fields, named as they are
        value_header_to_ref_lmx:
            value :@KernelLmx
            return: @LmxDescriptor
            made:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: arena = 0 || value = 0
                    Platform\\text\\abort("lmx: sys.descriptor of nothing\\n")
                made :@KernelLmx Graph\\arena_parent_count\\create(arena 0 3U)
                if: made = 0
                    Platform\\no_local_memory\\end()
                cells :@@ (cast: (@@) made\\storage)
                above :@KernelLmx Builder\\arena_type_count\\pointers(arena Types\\arena_to_ref_lmx\\lmx_pointer(arena) 1U 0)
                counted :@KernelLmx Builder\\arena_type_count\\pointers(arena Types\\arena_to_ref_lmx\\size(arena) 1U 0)
                stored :@KernelLmx Builder\\arena_type_count\\pointers(arena Types\\arena_to_ref_lmx\\pointer(arena) 1U 0)
                if: above = 0 || counted = 0 || stored = 0
                    Platform\\no_local_memory\\end()
                parent_at :@ (cast: (@) @(value\\parent))
                length_at :@ (cast: (@) @(value\\length))
                storage_at :@ (cast: (@) @(value\\storage))
                cells[0] := Records\\arena_description_source\\write(arena above @parent_at)
                cells[1] := Records\\arena_description_source\\write(arena counted @length_at)
                cells[2] := Records\\arena_description_source\\write(arena stored @storage_at)
                if: cells[0] = 0 || cells[1] = 0 || cells[2] = 0
                    Platform\\no_local_memory\\end()
                if: Names\\arena_slot_bytes_count\\bind(arena @cells[0] "parent" 6U) != 0 || Names\\arena_slot_bytes_count\\bind(arena @cells[1] "length" 6U) != 0 || Names\\arena_slot_bytes_count\\bind(arena @cells[2] "storage" 7U) != 0
                    Platform\\no_local_memory\\end()
                return: (cast: (@LmxDescriptor) made)
        ---
        duplicate_fields_owner_to_ref_lmx:
''', 1),
])
p = K / "arrays.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
model = ends.join(["", "# the Model of what `sys.descriptor` gives for an Array value: the addresses of the header's fields", "LmxDescriptor:",
                   "    parent :@@KernelLmx 0", "    length :@size_t 0", "    storage :@@ 0", ""])
p.write_bytes((t + model).encode("utf-8"))

edit("walk.lm2", [
    # the TYPE
    ('''                    if: given\\type != Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        return: Walk\\state_form_to_int\\note(state "the sys operations are not written in this slice" 0)
                    out\\sort := Operations\\sorts\\value
                    out\\type := given\\type
                    return: 0
''', '''                    # an Array value: the three addresses of its header
                    if: given\\type != 0 && Walk\\arena_type_to_int\\array(arena given\\type) != 0 && Walk\\arena_type_to_int\\pointer(arena given\\type) = 0
                        heading :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "value_header_to_ref_lmx" "made")
                        if: heading = 0
                            return: Walk\\state_form_to_int\\note(state "the sys operations are not written in this slice" 0)
                        out\\sort := Operations\\sorts\\value
                        out\\type := Walk\\state_group_to_ref_lmx\\result(state Walk\\method_group_to_ref_lmx\\of(state heading))
                        return: 0
                    if: given\\type != Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        return: Walk\\state_form_to_int\\note(state "the sys operations are not written in this slice" 0)
                    out\\sort := Operations\\sorts\\value
                    out\\type := given\\type
                    return: 0
''', 1),
    # a bare `d :@ sys.descriptor(a)`: the Model of the written value, as of `@X`, `copy` and `merge`
    ('''                if: Walk\\lmx_text_to_int\\among(word "copy merge") != 0
                    return: Walk\\state_written_value_to_ref_lmx\\of(state holder cells depth + 1U)
                return: 0
''', '''                if: Walk\\lmx_text_to_int\\among(word "copy merge") != 0
                    return: Walk\\state_written_value_to_ref_lmx\\of(state holder cells depth + 1U)
                if: Walk\\lmx_text_to_int\\among(word "sys.descriptor") != 0 && length(node) = 1U && Walk\\state_array_of_to_ref_lmx\\of(state cells) != 0
                    heading :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "value_header_to_ref_lmx" "made")
                    if: heading != 0
                        return: Walk\\state_group_to_ref_lmx\\result(state Walk\\method_group_to_ref_lmx\\of(state heading))
                return: 0
''', 1),
    # the call
    ('''                        change_call := Walk\\state_text_text_to_ref_lmx\\library(state "Records" "described_to_ref_lmx")
''', '''                        change_call := Walk\\state_text_text_to_ref_lmx\\library(state "Records" "described_to_ref_lmx")
                        if: length(holder) = 1U
                            of_value :@WalkType Walk\\state_to_ref_type\\cell(state)
                            if: of_value = 0
                                return: 1
                            seen_value :int Walk\\state_slot_out_to_int\\type(state operands of_value)
                            state\\top := state\\top - 1U
                            if: seen_value = 0 && of_value\\type != 0 && Walk\\arena_type_to_int\\array(arena of_value\\type) != 0 && Walk\\arena_type_to_int\\pointer(arena of_value\\type) = 0
                                change_call := Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "value_header_to_ref_lmx" "made")
''', 1),
])

edit("interpreter.lm2", [
    ('''                if: Printer\\arena_name_word\\equals(arena word "sys.descriptor") != 0 && length(holder) = 1U
''', '''                if: Printer\\arena_name_word\\equals(arena word "sys.descriptor") != 0 && length(holder) = 1U
                    headed_of :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state (cast: (@@) holder\\storage))
                    if: headed_of != 0
                        heading_made :@KernelLmx (cast: (@KernelLmx) Arrays\\value_header_to_ref_lmx\\made((cast: (@KernelLmx) headed_of)))
                        given_header :@StaticValue state\\answer
                        given_header\\state := Static\\states\\known
                        given_header\\negative := 0
                        given_header\\floating := 0
                        given_header\\exponent := 0
                        given_header\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                        given_header\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) heading_made))
                        return: Interpreter\\flows\\next
''', 1),
])
# two rows of the table recorded the refusal that this writes: they take the books' answers now
table_path = tree / "tools/lmx_dev/acceptance_cases.tsv"
if table_path.exists():
    was = table_path.read_bytes()
    for name, answer in ((b"f04_k2_s2113_04a", b"3"), (b"f04_k2_s2207_01a", b"2")):
        lines = was.split(b"\n")
        for i, line in enumerate(lines):
            cells = line.split(b"\t")
            if cells[0] == name and cells[3].startswith(b"refused:15 the sys operations are not written"):
                cells[3] = answer
                lines[i] = b"\t".join(cells)
        was = b"\n".join(lines)
    table_path.write_bytes(was)
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: sys.descriptor of an Array value")

#!/usr/bin/env python3
# `b :[3]int a[0:3]`: a slice given to an Array of one written extent (opus, 28 December, the first of the four slice forms). Refused «A slice given to an Array of a written
# extent is not written yet»; the count of the slice is known as the program runs, so it is compared there, before the elements are copied (`Arrays\\source_count_to_int_computed`).
# Drafts: docs/spec/patterns/LMX_Fn_Receivers/SEQUENCES_IMPLEMENTATION.md and src/sequences_selection.lmx do not write this form; the book: html/LMX_semantics.ru.md:2522.
#   python3 -B apply.py TREE   (walk.lm2, arrays.lm2; over release 230)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
made = 'state_slice_count_text_to_int\\written(state slice_serial count text)'
assert t.count(made) == 1, t.count(made)
t = t.replace(made, 'state_slice_count_text_to_int\\written(state counted_slice count text)')
for old, new in (('''                if: sliced != 0 && (count != 0U || unknown = 0U)
''', '''                # a slice given to an Array of a written extent: the count of the slice is known as the program runs, and it is compared before the elements are copied
                counted_slice :size_t slice_serial
                if: sliced != 0 && unknown = 0U && count != 0U
                    counted_slice := 0U
                if: sliced != 0 && (count != 0U || unknown = 0U) && (unknown != 0U || count = 0U || length(shape) != 1U)
'''), ('''                if: sliced != 0
                    copying :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_destination_source_width_flags_bounds_to_int" "copied")
''', '''                if: sliced != 0 && unknown = 0U && count != 0U
                    fixed_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "source_count_to_int_written" "checked")
                    if: fixed_call = 0 || LowerOut\\text_count_to_int\\spaces(text indent) != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: Walk\\state_form_to_int\\note(state "array_library_array" "A slice into an Array of a written extent needs an Array routine that this tree has not.")
                    state\\callee := fixed_call
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_word_to_int\\add(text "lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text slice_serial) != 0 || LowerOut\\text_word_to_int\\add(text "n)\\n") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    state\\callee := 0
                if: sliced != 0
                    copying :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_destination_source_width_flags_bounds_to_int" "copied")
''')):
    assert t.count(old) == 1, (old[:80], t.count(old))
    t = t.replace(old, new)
q = tree / "lmx-dev/kernel-3/kernel/arrays.lm2"
u = q.read_bytes().decode("utf-8")
u_ends = "\\r\\n" if "\\r\\n" in u else "\\n"
u = u.replace("\\r\\n", "\\n")
anchor = '''        source_count_to_int_computed:
'''
assert u.count(anchor) == 1, u.count(anchor)
q.write_bytes(u.replace(anchor, '''        # a slice given to an Array of a written extent: the same words as the translation gives for a written list
        source_count_to_int_written:
            source :@KernelLmx
            count :size_t
            return: int
            checked:
                if: source = 0 || length(source) != count
                    Thread\\raise_to_int\\failed("lmx: the failure interpreter: the Array does not take that shape: its written extents and the source's differ\\n", 1)
                return: 0
        ---
''' + anchor).replace("\\n", u_ends).encode("utf-8"))
p.write_bytes(t.replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a slice into an Array of one written extent")

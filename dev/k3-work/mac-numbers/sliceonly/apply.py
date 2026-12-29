#!/usr/bin/env python3
# `c[0:2] := (a[0:2] * b[2:4])`: an operation of slices (and open Arrays) alone stored into a slice (opus, 28 December, for 232). No operand writes a length, so the
# operation is computed in place in the copy that the first slice operand is read into (every element from the same index alone), and that copy is stored: the source
# is read before the first write, so `q[1:3] := q[0:2] + 1` reads the old elements. A comparison into a slice of bool and open Arrays alone stay refused by words.
# Over sliceoperand and openoperand.
#   python3 -B apply.py TREE   (walk.lm2, layout.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def read(name):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    return t.replace("\r\n", "\n"), "\r\n" if "\r\n" in t else "\n"


def write(name, t, ends):
    (K / name).write_bytes(t.replace("\n", ends).encode("utf-8"))


def swap(t, old, new, times=1):
    assert t.count(old) == times, (old[:110], t.count(old))
    return t.replace(old, new)


def under(head, block):
    """the block one level deeper, under the line head"""
    return head + "".join(("    " + line if line.strip() else line) + "\n" for line in block.rstrip("\n").split("\n"))


def between(t, start, stop):
    assert t.count(start) == 1 and t.count(stop) == 1, (start[:90], t.count(start), stop[:90], t.count(stop))
    return t.index(start), t.index(stop)


lay, ends = read("layout.lm2")
lay = swap(lay, r'''            operand_raw :int
''', r'''            operand_raw :int
            # the temporary that an operation of computed length was written into: the copy of its first slice operand
            operand_target :@KernelLmx
''')
write("layout.lm2", lay, ends)

walk, ends = read("walk.lm2")

# the store: no written operand: the operation goes into the copy of its first slice
first, last = between(walk, '                    shaped :@KernelLmx Walk\\state_operand_to_ref_lmx\\shaped(state computed_value)\n', '                source :@KernelLmx 0\n                if: made_of = 0 && operated = 0\n')
written_shape = walk[first:last]
head = written_shape.split("\n")[0] + "\n"
body = written_shape[len(head):]
refusal = body.split("\n")[0] + "\n" + body.split("\n")[1] + "\n"
assert "shaped = 0" in refusal and "computed length" in refusal, refusal
body = body[len(refusal):]
walk = walk[:first] + head + r'''                    if: shaped = 0
                        computed_kind := Builder\arena_element_count_to_ref_lmx\array(arena element 1U 0)
                        in_copy := 1
                        if: computed_kind = 0
                            return: 2
''' + under("                    else:\n", body) + walk[last:]
walk = swap(walk, r'''                if: operated != 0
                    shaped :@KernelLmx Walk\state_operand_to_ref_lmx\shaped(state computed_value)
''', r'''                in_copy :int 0
                if: operated != 0
                    shaped :@KernelLmx Walk\state_operand_to_ref_lmx\shaped(state computed_value)
''')
first, last = between(walk, '                else:\n                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_name_to_int\\add(text temporary) != 0 || LowerOut\\text_word_to_int\\add(text " :[")', '                storing :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_destination_flags_bounds_from_count_to_int" "stored")\n')
block = walk[first + len("                else:\n"):last]
walk = walk[:first] + r'''                else:
                    if: in_copy != 0
                        state\operand_raw := 2
                        state\operand_target := 0
                        copied_raw :int Walk\state_mapped_text_to_int\written(state computed_value 0 computed_kind text indent 0)
                        state\operand_raw := 0
                        if: copied_raw != 0
                            return: copied_raw
                        temporary := state\operand_target
''' + under("                    else:\n", block) + walk[last:]
first, last = between(walk, '                if: listed = 2\n', '                if: listed = 1\n')
block = walk[first + len("                if: listed = 2\n"):last]
walk = walk[:first] + r'''                if: listed = 2
                    if: in_copy != 0
                        if: LowerOut\text_word_to_int\add(text ", (cast: (@byte) ") != 0 || LowerOut\text_name_to_int\add(text temporary) != 0 || LowerOut\text_word_to_int\add(text "\\storage), ") != 0
                            return: 2
                        if: LowerOut\text_name_to_int\add(text temporary) != 0 || LowerOut\text_word_to_int\add(text "\\length") != 0
                            return: 2
''' + under("                    else:\n", block) + walk[last:]

# the writer: a comparison of computed lengths into a slice is refused; the count is that of the copy
walk = swap(walk, r'''                checked :int Walk\state_mapped_checked_to_int\checked(state slot kind operand_element)
                if: checked != 0
                    return: checked
''', r'''                if: state\operand_raw = 2 && operand_element != element
                    return: Walk\state_form_to_int\note(state "array_form" "A comparison of Arrays of a computed length stored into a slice is not written yet.")
                checked :int Walk\state_mapped_checked_to_int\checked(state slot kind operand_element)
                if: checked != 0
                    return: checked
''')
walk = swap(walk, r'''                if: count = 0U
                    return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                if: state\operand_count != 0U
''', r'''                if: count = 0U && state\operand_raw != 2
                    return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                if: state\operand_count != 0U
''')
walk = swap(walk, r'''                    if: anchor = 0
                        shaped_said :int''', r'''                    if: anchor = 0 && state\operand_raw != 2
                        shaped_said :int''')
walk = swap(walk, r'''                            return: shaped_said
''', r'''                            return: shaped_said
                if: state\operand_raw = 2
                    target_at :size_t 0U
                    while: target_at < state\operand_count && state\operand_target = 0
                        state\operand_target := (cast: (@KernelLmx) state\operand_table[target_at * 3U + 1U])
                        target_at := target_at + 1U
                    if: state\operand_target = 0
                        return: Walk\state_form_to_int\note(state "array_form" "An operation over Arrays of a computed length alone stored into a slice is not written yet.")
                    name := state\operand_target
''')
walk = swap(walk, r'''                if: Walk\state_text_number_text_to_int\line(text indent "lm_mi" serial " :size_t 0U\n") != 0 || LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "while: lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " < ") != 0 || LowerOut\text_number_to_int\write(text count) != 0 || LowerOut\text_word_to_int\add(text "U\n") != 0
                    return: 2
''', r'''                if: Walk\state_text_number_text_to_int\line(text indent "lm_mi" serial " :size_t 0U\n") != 0 || LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "while: lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " < ") != 0
                    return: 2
                if: state\operand_raw = 2
                    if: LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\\length\n") != 0
                        return: 2
                else:
                    if: LowerOut\text_number_to_int\write(text count) != 0 || LowerOut\text_word_to_int\add(text "U\n") != 0
                        return: 2
''')
walk = swap(walk, r'''                if: state\operand_raw != 0
                    if: LowerOut\text_count_to_int\spaces(text indent + 4U) != 0''', r'''                if: state\operand_raw = 1
                    if: LowerOut\text_count_to_int\spaces(text indent + 4U) != 0''')
write("walk.lm2", walk, ends)

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: an operation of slices alone stored into a slice")

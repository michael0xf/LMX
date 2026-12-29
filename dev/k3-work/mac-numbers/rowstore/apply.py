"""A row or a column of an Array of two axes written by the translator: `m[i][a:b] := v`, `m[i][:] := v`, `m[a:b][j] := v`, and `.:` (233;
opus, 29 December). The interpreter wrote them; the translator refused («A square suffix `[..]` on a path step» / «A name that is not
declared here : :»). ARRAY_STORAGE :522: «In a chain containing slices, a scalar removes its axis, a slice retains its selected extent».

The writer of a store into a slice of one axis (walk.lm2) takes the chain too: the bounds and the value as before, the scalar index in a
line of its own, and a routine of the Array library that finds the first element and the stride and writes (arrays.lm2). The count of the
source is asked, an index outside the Array is the implicit failure `interpreter`, and a column index is held to the row length (the
routine of reading a row does not ask that yet).

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over 232K)
"""

import pathlib
import shutil
import sys

root = pathlib.Path(sys.argv[1])
kernel = root / "lmx-dev" / "kernel-3" / "kernel"


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


class File:
    def __init__(self, name):
        self.path = kernel / name
        self.text = self.path.read_text()

    def swap(self, old, new, within=None):
        """the one `old` of the file, or of the part that starts at `within`"""
        at = 0
        if within is not None:
            assert self.text.count(within) == 1, (self.text.count(within), within)
            at = self.text.index(within)
        head, tail = self.text[:at], self.text[at:]
        if within is None:
            assert tail.count(old) == 1, (tail.count(old), old)
        else:
            assert old in tail, old
        self.text = head + tail.replace(old, new, 1)

    def save(self):
        self.path.write_text(self.text)


walk = File("walk.lm2")
SLICED = "        state_slot_indent_text_to_int_sliced:\n"


def w(old, new):
    walk.swap(old, new, within=SLICED)


# 1. the target: `name[..]` as before, or the chain of a row or a column
w(lines(16,
    "if: indexing = 0 || length(indexing) < 2U || ((cast: (@char) indexing\\storage))[length(indexing) - 1U] != '['",
    "    return: -1",
    "parts :@KernelLmx (cast: (@KernelLmx) target@)",
    "part_cells :@@ (cast: (@@) parts\\storage)",
    "@@: start := 0, stop := 0, step := 0",
    "separators :int 0",
    "crowded :int 0",
    "at :size_t 0U"),
  lines(16,
    "if: indexing = 0 || length(indexing) < 2U",
    "    return: -1",
    "# `m[i][a:b]` and `m[a:b][j]`, a row and a column of an Array of two axes: the reader makes one Frame `var[]`, the square of `m[` and the cells of the second suffix",
    "chain_rowed :int -1",
    "chain_scalar :@@ 0",
    "based :@KernelLmx indexing",
    "parts :@KernelLmx (cast: (@KernelLmx) target@)",
    "part_from :size_t 0U",
    "if: Walk\\state_slot_to_int_chain_value\\sliced(state target) != 0",
    "    outer :@@ (cast: (@@) parts\\storage)",
    "    first_square :@KernelLmx (cast: (@KernelLmx) outer[0])",
    "    first_marks :int Walk\\state_holder_from_to_int_marks\\counted(state first_square 0U)",
    "    later_marks :int Walk\\state_holder_from_to_int_marks\\counted(state parts 1U)",
    "    based := Names\\arena_slot\\lookup(arena outer)",
    "    if: first_marks = 0 && later_marks != 0 && length(first_square) = 1U",
    "        chain_rowed := 1",
    "        chain_scalar := (cast: (@@) first_square\\storage)",
    "        part_from := 1U",
    "    if: first_marks != 0 && later_marks = 0 && length(parts) = 2U",
    "        chain_rowed := 0",
    "        chain_scalar := outer + 1U",
    "        parts := first_square",
    "    if: chain_rowed < 0",
    '        return: Walk\\state_form_to_int\\note(state "slice_value" "A store into a slice of two axes is written for a row and a column only.")',
    "if: based = 0 || length(based) < 2U || ((cast: (@char) based\\storage))[length(based) - 1U] != '['",
    "    return: -1",
    "part_cells :@@ (cast: (@@) parts\\storage)",
    "@@: start := 0, stop := 0, step := 0",
    "separators :int 0",
    "crowded :int 0",
    "at :size_t part_from"))
w(lines(16, "name :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) indexing\\storage) length(indexing) - 1U)"),
  lines(16, "name :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) based\\storage) length(based) - 1U)"))
# 2. the TYPE: one axis, or two with the length of a row written
w(lines(16,
    "if: length((cast: (@KernelLmx) (fields\\axes)@)) != 1U",
    "    return: -1"),
  lines(16,
    "chain_inner :size_t 0U",
    "if: chain_rowed < 0",
    "    if: length((cast: (@KernelLmx) (fields\\axes)@)) != 1U",
    "        return: -1",
    "else:",
    "    if: length((cast: (@KernelLmx) (fields\\axes)@)) != 2U",
    '        return: Walk\\state_form_to_int\\note(state "slice_value" "A row or a column is written for an Array of two axes only.")',
    "    second_axis :@byte (cast: (@byte) Records\\owner_index_to_ref\\read((cast: (@KernelLmx) (fields\\axes)@) 1U))",
    "    if: second_axis = 0 || Records\\value\\type_of(second_axis) != Types\\arena_to_ref_lmx\\size(arena)",
    '        return: Walk\\state_form_to_int\\note(state "slice_value" "A row or a column of an Array whose row length is not written is not written yet.")',
    "    chain_inner := ((cast: (@size_t) second_axis))@"))
# 3. the scalar index, in a line of its own before the value
w(lines(16,
    "if: step != 0",
    "    step_said :int Walk\\state_serial_indent_text_to_int_step\\asked(state serial indent text)",
    "    if: step_said != 0",
    "        return: step_said"),
  lines(16,
    "if: step != 0",
    "    step_said :int Walk\\state_serial_indent_text_to_int_step\\asked(state serial indent text)",
    "    if: step_said != 0",
    "        return: step_said",
    "if: chain_rowed >= 0",
    '    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "i :longlong ") != 0',
    "        return: 2",
    "    index_said :int Walk\\state_slot_text_to_int\\node(state chain_scalar text)",
    "    if: index_said != 0",
    "        return: index_said",
    "    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0",
    "        return: 2"))
# 4. the routine that writes
w(lines(16, 'storing :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_destination_flags_bounds_from_count_to_int" "stored")'),
  lines(16,
    'store_group :@char "slice_destination_flags_bounds_from_count_to_int"',
    "if: chain_rowed >= 0",
    '    store_group := "chain_destination_inner_rowed_scalar_bounds_source_to_int"',
    'storing :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" store_group "stored")'))
w(lines(16,
    'if: named_said != 0 || LowerOut\\text_char_to_int\\put(text \'(\') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0',
    "    return: 2"),
  lines(16,
    'if: named_said != 0 || LowerOut\\text_char_to_int\\put(text \'(\') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0',
    "    return: 2",
    "if: chain_rowed >= 0",
    '    if: LowerOut\\text_number_to_int\\write(text chain_inner) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0 || LowerOut\\text_number_to_int\\write(text (cast: (size_t) chain_rowed)) != 0',
    "        return: 2",
    '    if: LowerOut\\text_word_to_int\\add(text ", lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "i, ") != 0',
    "        return: 2"))
walk.save()

arrays = File("arrays.lm2")
routine = lines(8,
    "# the store into a row (rowed) or a column of an Array of two axes: `inner` is the length of a row; the source stands whole before the first write",
    "chain_destination_inner_rowed_scalar_bounds_source_to_int:",
    "    destination :@KernelLmx",
    "    inner :size_t",
    "    rowed :int",
    "    scalar :longlong",
    "    flags :int",
    "    start :longlong",
    "    stop :longlong",
    "    step :longlong",
    "    from :@byte",
    "    given :size_t",
    "    width :size_t",
    "    spread :int",
    "    return: int",
    "    stored:",
    "        total :longlong (cast: (longlong) length(destination))",
    "        limit :longlong (cast: (longlong) inner)",
    "        if: rowed != 0 && inner != 0U",
    "            limit := total / (cast: (longlong) inner)",
    "        if: scalar < 0LL || scalar >= limit",
    '            Thread\\raise_to_int\\failed("lmx: the failure interpreter: an index outside the Array\\n", 1)',
    "        offset :longlong Arrays\\chain_source_inner_scalar_flags_bounds_to_longlong\\offset(destination inner rowed scalar flags start stop step)",
    "        taken :size_t (cast: (size_t) Arrays\\chain_source_inner_scalar_flags_bounds_to_longlong\\count(destination inner rowed scalar flags start stop step))",
    "        if: given != taken && (spread = 0 || given != 1U)",
    '            Thread\\raise_to_int\\failed("lmx: the failure interpreter: a slice and its source do not have the same count of elements\\n", 1)',
    "        stride :longlong step",
    "        if: rowed = 0",
    "            stride := step * (cast: (longlong) inner)",
    "        held :@byte (cast: (@byte) Memory\\count_size\\allocate(given * width + 1U 1U))",
    "        if: held = 0",
    "            Platform\\no_local_memory\\end()",
    "        Memory\\destination_source_count\\copy(held from given * width)",
    "        into :@byte (cast: (@byte) destination\\storage)",
    "        done :size_t 0U",
    "        while: done < taken",
    "            one :size_t done",
    "            if: given = 1U",
    "                one := 0U",
    "            at :longlong offset + (cast: (longlong) done) * stride",
    "            if: at < 0LL || at >= total",
    '                Thread\\raise_to_int\\failed("lmx: the failure interpreter: an index outside the Array\\n", 1)',
    "            Memory\\destination_source_count\\copy(into + (cast: (size_t) at) * width, held + one * width, width)",
    "            done := done + 1U",
    "        Memory\\address\\free(held)",
    "        return: 0") + "        ---\n"
arrays.swap("        # `sys.descriptor(S)` of an Array value:", routine + "        # `sys.descriptor(S)` of an Array value:")
arrays.save()
print("a row and a column of an Array of two axes are written by the translator")

here = pathlib.Path(__file__).resolve().parent
if (here / "ACCEPTANCE-ROWS.tsv").exists() and (root / "lmx-dev/kernel-3/tests").is_dir():
    shutil.copytree(here / "tests", root / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = root / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)

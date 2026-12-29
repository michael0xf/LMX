"""A written list of LINKS by rows, `[[@A @B @C] [@D @E @F]]` or `[@A @B @C; @D @E @F]`, for an Array of several axes (233; opus and coder,
29 December).

The translator collected the cells of the square as they stand, so for rows an "element" was a whole row: the layout check of an element
(coder's, «takes a target of its Model's own layout») refused matching rows, also where the right answer is another refusal (`[][]`, then
`v[0][1]`: an extent the TYPE does not write). Now, for an Array whose elements are links, the rows are opened before anything reads the
cells: the elements are the leaves, row by row; each row is held to the written extent of its axis, and the rows of an open axis to one
length.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over 232N)
"""

import pathlib
import shutil
import sys

root = pathlib.Path(sys.argv[1])
walk = root / "lmx-dev" / "kernel-3" / "kernel" / "walk.lm2"
text = walk.read_text()


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


def swap(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


REFUSED = [
    "LowerOut\\text_to_int\\release(element_text)",
    "Memory\\address\\free(element_cells)",
    'return: Walk\\state_rule_to_int\\refuse(state "the Array does not take that shape: its written extents and the source\'s differ")',
]


def refused(indent):
    return ["    " * indent + r for r in REFUSED]


ROW = "(Printer\\arena_place\\field(arena flat_cell) = Printer\\field\\square || Printer\\arena_place\\field(arena flat_cell) = Printer\\field\\group)"
ITEM = "Printer\\arena_place\\field(arena flat_inside + flat_at) != Printer\\field\\string_mark && Printer\\arena_place\\field(arena flat_inside + flat_at) != Printer\\field\\comment"

swap(lines(24, "square_at := square_at + 1U") + lines(20, "listed := 1"),
     lines(24, "square_at := square_at + 1U") + lines(20, "listed := 1") + lines(20,
         "# the rows of an Array of LINKS of several axes are opened: what is read below is the leaves, row by row",
         "flat_axis :size_t 0U",
         "flat_more :int (cast: (int) (element = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || Walk\\arena_type_to_int\\pointer(arena element) != 0))",
         "while: flat_more != 0 && shape != 0 && flat_axis + 1U < length(shape) && elements != 0U",
         "    flat_cell :@@ (cast: (@@) element_cells[0U])",
         "    flat_more := (cast: (int) " + ROW + ")",
         "    if: flat_more != 0",
         "        flat_here :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape flat_axis))",
         "        flat_below :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape flat_axis + 1U))",
         "        if: flat_here != 0 && Records\\value\\type_of(flat_here) = Types\\arena_to_ref_lmx\\size(arena) && ((cast: (@size_t) flat_here))@ != elements && flat_axis = 0U",
         *refused(3),
         "        size_t: flat_width := 0U, flat_leaves := 0U, flat_row := 0U",
         "        while: flat_row < elements",
         "            flat_cell := (cast: (@@) element_cells[flat_row])",
         "            flat_row_is :int (cast: (int) " + ROW + ")",
         "            if: flat_row_is = 0",
         *refused(4),
         "            flat_holder :@KernelLmx (cast: (@KernelLmx) flat_cell@)",
         "            flat_inside :@@ (cast: (@@) flat_holder\\storage)",
         "            size_t: flat_in := 0U, flat_at := 0U",
         "            while: flat_at < length(flat_holder)",
         "                if: " + ITEM,
         "                    flat_in := flat_in + 1U",
         "                flat_at := flat_at + 1U",
         "            if: flat_row = 0U",
         "                flat_width := flat_in",
         "            if: flat_in != flat_width",
         *refused(4),
         "            flat_leaves := flat_leaves + flat_in",
         "            flat_row := flat_row + 1U",
         "        if: flat_below != 0 && Records\\value\\type_of(flat_below) = Types\\arena_to_ref_lmx\\size(arena) && ((cast: (@size_t) flat_below))@ != flat_width",
         *refused(3),
         "        flat_into :@@ (cast: (@@) Memory\\count_size\\allocate(flat_leaves + 1U sizeof(@)))",
         "        if: flat_into = 0",
         "            LowerOut\\text_to_int\\release(element_text)",
         "            return: 2",
         "        flat_put :size_t 0U",
         "        flat_row := 0U",
         "        while: flat_row < elements",
         "            flat_cell := (cast: (@@) element_cells[flat_row])",
         "            flat_holder := (cast: (@KernelLmx) flat_cell@)",
         "            flat_inside := (cast: (@@) flat_holder\\storage)",
         "            flat_at := 0U",
         "            while: flat_at < length(flat_holder)",
         "                if: " + ITEM,
         "                    flat_into[flat_put] := (cast: (@) (flat_inside + flat_at))",
         "                    flat_put := flat_put + 1U",
         "                flat_at := flat_at + 1U",
         "            flat_row := flat_row + 1U",
         "        Memory\\address\\free(element_cells)",
         "        element_cells := flat_into",
         "        elements := flat_leaves",
         "        rows_listed := 0",
         "        flat_axis := flat_axis + 1U"))
walk.write_text(text)
print("the rows of a written list of links are opened")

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

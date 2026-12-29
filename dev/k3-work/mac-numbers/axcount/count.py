"""COUNTING ONLY, not a part of any release (opus, 29 December; the author: «у списка нет типа, у массива есть»).

The translator writes one line to the file named by LMX_AXES_LOG where a TYPED Array (never a written list) is given to a place whose Array
has another number of axes: a declaration, an assignment, an input, a result, a field, a pointer to an Array. Nothing is refused.

    AXES|<kind>|<axes of the place>|<axes of the source>|<folder of the translation>|<method>|<the statement>

kind: open1 where the place has one axis with no written count (`[]int` from `[2][3]int`; fable_pc settles it), else axes.

    python3 count.py <folder lmx-dev/kernel-3/kernel of a base tree>
"""

import pathlib
import sys

walk = pathlib.Path(sys.argv[1]) / "walk.lm2"
text = walk.read_text()


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


anchor = lines(12, "admits:") + lines(16,
    "arena :@KernelArena state\\arena",
    "if: receiver = 0 || source = 0 || Walk\\arena_type_to_int\\array(arena receiver) = 0 || Walk\\arena_type_to_int\\array(arena source) = 0",
    "    return: 0")
assert text.count(anchor) == 1, text.count(anchor)
added = lines(16,
    "# COUNTING ONLY: a typed Array given to a place of another number of axes",
    'logged :@char c.getenv("LMX_AXES_LOG")',
    "if: logged != 0",
    "    held_to :@KernelTypeFields (cast: (@KernelTypeFields) receiver\\storage)",
    "    held_from :@KernelTypeFields (cast: (@KernelTypeFields) source\\storage)",
    "    axes_to :@KernelLmx (cast: (@KernelLmx) (held_to\\axes)@)",
    "    axes_from :@KernelLmx (cast: (@KernelLmx) (held_from\\axes)@)",
    "    if: axes_to != 0 && axes_from != 0 && length(axes_to) != length(axes_from)",
    '        word :@char "axes"',
    "        if: length(axes_to) = 1U",
    "            only :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes_to 0U))",
    "            if: only = 0 || Records\\value\\type_of(only) != Types\\arena_to_ref_lmx\\size(arena)",
    '                word := "open1"',
    '        sink :@c.FILE c.fopen(logged "a")',
    "        if: sink != 0",
    '            here :@char c.getenv("PWD")',
    '            c.fprintf(sink "AXES|%s|%lu|%lu|%s|" word (cast: (ulong) length(axes_to)) (cast: (ulong) length(axes_from)) here)',
    "            if: state\\method != 0",
    "                who :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) state\\method))",
    "                if: who != 0",
    '                    c.fprintf(sink "%.*s" (cast: (int) length(who)) (cast: (@char) who\\storage))',
    "            c.fputc('|' sink)",
    "            if: state\\statement_cell != 0",
    "                one :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)",
    "                if: one != 0",
    "                    of_one :@@ (cast: (@@) one\\storage)",
    "                    of_one[0] := state\\statement_cell[0]",
    "                    shown :@KernelLmx Writer\\arena_structure\\text(arena one)",
    "                    if: shown != 0",
    "                        chars :@char (cast: (@char) shown\\storage)",
    "                        at :size_t 0U",
    "                        while: at < length(shown) && at < 200U",
    "                            if: chars[at] = '\\n'",
    "                                c.fputc('~' sink)",
    "                            else:",
    "                                c.fputc((cast: (int) chars[at]) sink)",
    "                            at := at + 1U",
    "            c.fputc('\\n' sink)",
    "            c.fclose(sink)")
walk.write_text(text.replace(anchor, anchor + added))
print("the counting line of the axes is in")

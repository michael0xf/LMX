"""COUNTING ONLY, not a part of any release (opus, 29 December; fable_pc's ruling, WALK-NOTES 103).

The translator writes one line to the file named by LMX_ARRPTR_LOG wherever an Array place takes a value whose TYPE is a pointer to an Array:
    ARRPTR|<kind>|<folder of the translation>|<method>|<the statement>
kind: assign (a whole Array place), slice (a store into a slice), group (a place of a group assignment), actual (an Array input by value),
return (an Array result), init (an Array declared from a value). The literal 0 is not counted: it fills. Nothing is refused and no other byte of the output changes.

    python3 count.py <folder lmx-dev/kernel-3/kernel of a base232 tree>
"""

import pathlib
import sys

walk = pathlib.Path(sys.argv[1]) / "walk.lm2"
text = walk.read_text()


def after(anchor, added):
    global text
    assert text.count(anchor) == 1, (text.count(anchor), anchor)
    text = text.replace(anchor, anchor + added)


def before(anchor, added):
    global text
    assert text.count(anchor) == 1, (text.count(anchor), anchor)
    text = text.replace(anchor, added + anchor)


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


def call(indent, value, kind):
    return lines(indent, 'if: Walk\\state_pointer_count_to_int\\counted(state %s "%s") != 0' % (value, kind), "    return: -1")


before(
    "        state_array_text_to_int:\n",
    lines(8,
        "# COUNTING ONLY: one line of LMX_ARRPTR_LOG where an Array place takes a pointer to an Array",
        "state_pointer_count_to_int:",
        "    state :@WalkState",
        "    value :@@",
        "    kind :@char",
        "    return: int",
        "    counted:",
        "        arena :@KernelArena state\\arena",
        '        path :@char c.getenv("LMX_ARRPTR_LOG")',
        "        if: path = 0",
        "            return: 0",
        "        word :@KernelLmx Names\\arena_slot\\lookup(arena value)",
        '        if: Printer\\arena_place\\field(arena value) = Printer\\field\\literal || (word != 0 && Printer\\arena_name_word\\equals(arena word "0") != 0)',
        "            return: 0",
        "        if: Walk\\state_pointer_value_to_int\\written(state value) = 0",
        "            return: 0",
        '        sink :@c.FILE c.fopen(path "a")',
        "        if: sink = 0",
        "            return: 0",
        '        here :@char c.getenv("PWD")',
        '        c.fprintf(sink "ARRPTR|%s|%s|" kind here)',
        "        if: state\\method != 0",
        "            who :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) state\\method))",
        "            if: who != 0",
        '                c.fprintf(sink "%.*s" (cast: (int) length(who)) (cast: (@char) who\\storage))',
        "        c.fputc('|' sink)",
        "        if: state\\statement_cell != 0",
        "            one :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)",
        "            if: one != 0",
        "                held :@@ (cast: (@@) one\\storage)",
        "                held[0] := state\\statement_cell[0]",
        "                shown :@KernelLmx Writer\\arena_structure\\text(arena one)",
        "                if: shown != 0",
        "                    chars :@char (cast: (@char) shown\\storage)",
        "                    at :size_t 0U",
        "                    while: at < length(shown) && at < 200U",
        "                        if: chars[at] = '\\n'",
        "                            c.fputc('~' sink)",
        "                        else:",
        "                            c.fputc((cast: (int) chars[at]) sink)",
        "                        at := at + 1U",
        "        c.fputc('\\n' sink)",
        "        c.fclose(sink)",
        "        return: 0",
    ) + "    ---\n".replace("    ", " " * 8, 1),
)

# 1. a whole Array place
after(
    "                of_place :int Walk\\state_array_name_to_int\\declared(state cell)\n",
    lines(16, 'if: of_place = 1 && Walk\\state_pointer_count_to_int\\counted(state right "assign") != 0', "    return: -1"),
)
# 2. a store into a slice
before(
    "                source :@KernelLmx 0\n                if: made_of = 0 && operated = 0\n",
    call(16, "value", "slice"),
)
# 3. a place of a group assignment
before(
    '                    duplicate :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "duplicate_source_to_ref_lmx")\n'
    "                    if: duplicate = 0\n"
    '                        return: Walk\\state_form_to_int\\note(state "group_place_type"',
    call(20, "value", "group"),
)
# 4. an Array input by value
after(
    "                            given_slot :@@ (cast: (@@) values[at])\n",
    call(28, "given_slot", "actual"),
)
# 5. an Array result
before(
    "                            LowerOut\\text_count_to_int\\spaces(text indent)\n"
    '                            if: LowerOut\\text_word_to_int\\add(text "return: ") != 0\n'
    "                                return: 2\n"
    "                            if: returned_name != 0\n",
    call(28, "inner", "return"),
)
# 6. a declaration of an Array from a value
before(
    "                        given_array :@KernelLmx 0\n                        if: chosen_held = 0\n",
    call(24, "given_last", "init"),
)
walk.write_text(text)
print("counting lines are in")

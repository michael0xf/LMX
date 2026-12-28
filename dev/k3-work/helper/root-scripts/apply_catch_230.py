#!/usr/bin/env python3
# apply_catch_230.py KERNEL_DIR (helper, 28 December 2026; opus, item 230: "the value of a root that ends in catch:, on both roads; the compiled road first").
# The compiled road (kernel/walk.lm2) writes the root's exit value only from the root's last cell. A catch: that is the last cell of the root (or of the
# root's --- block) gives no value (gives_none lists it), so the exit fell to the root's fallback return: 0. The rule (LMX_semantics 17.1, line 3643):
# the value of the last statement the root executed. With nothing thrown that is the statement before the catch: (E1-E3: a catch is no value, the cell
# before it is the body's last value, and a --- group whose last cell is catch: hands its flag to its body, as an if: does). With a throw caught by a handler
# that the root runs, the handler's last statement is that value (E4, E5: the container's flag goes into each handler body at its entry).
# walk.lm2 changes, and one field is added to WalkState in layout.lm2 (ret_value_at: the place where a return's value starts, written by expression, read by
# the rooted statement, which passes it to the question asked: the held form of 10.3.2, no text is read back). Every anchor must occur exactly once in the file; otherwise
# nothing is written and the script exits 2. A second run exits 2 (the marker is there). Method roads are unchanged: the marks are gated by `here` and by
# the root's flag (here = 0 in a method's body).
import pathlib
import sys

MARK = "a trailing catch: gives no value"

EDITS = [
    (
        "named_if and the cut",
        r"""                named_if :int (cast: (int) (Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner + at) "if") != 0 || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner + at) "else") != 0))
                block_flag :int 0
""",
        r"""                named_if :int (cast: (int) (Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner + at) "if") != 0 || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner + at) "else") != 0 || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner + at) "catch") != 0))
                # a trailing catch: gives no value, and the cell before it is the body's last that gives one (helper, 28 December; opus, 230): the count is cut to
                # the cell before each catch at the end, so the rules below see the last value of the body (the catch itself is an if-like cell: it hands the flag on)
                while: count > at + 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner + count - 1U) "catch") != 0
                    count := count - 1U
                block_flag :int 0
""",
    ),
    (
        "block flag of the catch",
        r"""                if: here != 0 && named_if != 0 && (at + 1U = count || (at + 2U = count && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner + at + 1U) "else") != 0))
                    block_flag := 1
""",
        r"""                if: here != 0 && named_if != 0 && (at + 1U = count || (at + 2U = count && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner + at + 1U) "else") != 0))
                    block_flag := 1
                # a group whose last cell is catch: hands the flag to its own body, as an if: does (cells reads the flag at its entry) (helper, 28 December; opus, 230)
                if: here != 0 && at + 1U = count && Printer\arena_place\field(arena inner + at) = Printer\field\group
                    group_held :@KernelLmx (cast: (@KernelLmx) (inner + at)@)
                    if: length(group_held) > 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena (cast: (@@) group_held\storage) + (length(group_held) - 1U)) "catch") != 0
                        block_flag := 1
""",
    ),
    (
        "handler flag at entry of caught",
        r"""                kept_index :size_t state\index
                last :size_t 0U
""",
        r"""                kept_index :size_t state\index
                # the flag of the container (1 where it is the last cell of a flagged body): each handler body takes it at its entry (helper, 28 December; opus, 230)
                handler_flag :int state\ret_block
                last :size_t 0U
""",
    ),
    (
        "handler flag set before the handler's cells",
        r"""                        if: outcome = 0
                            outcome := Walk\state_slot_indent_text_to_int\cells(state bodies + i indent + 4U text)
""",
        r"""                        if: outcome = 0
                            state\ret_block := handler_flag
                            outcome := Walk\state_slot_indent_text_to_int\cells(state bodies + i indent + 4U text)
""",
    ),
    (
        "a return's value is held from where it starts (the writer of the return word says where)",
        r"""                    if: LowerOut\text_word_to_int\add(text "return: ") != 0
                        return: 2
                state\form := 0
""",
        r"""                    if: LowerOut\text_word_to_int\add(text "return: ") != 0
                        return: 2
                    # where the value of this return starts: the writer of the return word says it, and a call that fails is held from there (10.3.2)
                    state\ret_value_at := text\used
                state\form := 0
""",
    ),
    (
        "the rooted statement resets the place and asks with it",
        r"""                    rooted_value :int Walk\state_slot_indent_text_to_int\expression(state slot indent text)
""",
        r"""                    state\ret_value_at := 0
                    rooted_value :int Walk\state_slot_indent_text_to_int\expression(state slot indent text)
                    rooted_value_at :size_t state\ret_value_at
""",
    ),
    (
        "the rooted statement passes its value's place to the question",
        r"""return: Walk\state_from_value_type_indent_text_to_int\asked(state rooted_from 0U 0 indent text)
""",
        r"""return: Walk\state_from_value_type_indent_text_to_int\asked(state rooted_from rooted_value_at 0 indent text)
""",
    ),
]

# the field of WalkState that carries the place from expression to the rooted statement (layout.lm2, after call_at)
LAYOUT_EDITS = [
    (
        "the place of a return's value in WalkState",
        r"""            call_at :size_t
""",
        r"""            call_at :size_t
            # where the value of a return that expression wrote starts (0 where none): set by expression, read by the rooted statement (helper, 28 December; opus, 230)
            ret_value_at :size_t
""",
    ),
]


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("usage: apply_catch_230.py KERNEL_DIR\n")
        return 2
    walk_path = pathlib.Path(sys.argv[1]) / "walk.lm2"
    layout_path = pathlib.Path(sys.argv[1]) / "layout.lm2"
    text = walk_path.read_text(encoding="utf-8")
    layout = layout_path.read_text(encoding="utf-8")
    if MARK in text:
        sys.stderr.write("already applied: the marker of the catch rule is in walk.lm2; nothing written\n")
        return 2
    for label, old, new in EDITS:
        found = text.count(old)
        if found != 1:
            sys.stderr.write(f"walk.lm2: anchor {label!r} found {found} times, expected 1; nothing written\n")
            return 2
        text = text.replace(old, new, 1)
    for label, old, new in LAYOUT_EDITS:
        found = layout.count(old)
        if found != 1:
            sys.stderr.write(f"layout.lm2: anchor {label!r} found {found} times, expected 1; nothing written\n")
            return 2
        layout = layout.replace(old, new, 1)
    walk_path.write_text(text, encoding="utf-8", newline="\n")
    layout_path.write_text(layout, encoding="utf-8", newline="\n")
    print(f"applied: walk.lm2 ({len(EDITS)} edits) and layout.lm2 ({len(LAYOUT_EDITS)} edit: the field ret_value_at of WalkState)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

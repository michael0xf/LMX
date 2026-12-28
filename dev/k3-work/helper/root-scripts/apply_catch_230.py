#!/usr/bin/env python3
# apply_catch_230.py KERNEL_DIR (helper, 28 December 2026; opus, item 230: "the value of a root that ends in catch:, on both roads; the compiled road first").
# The compiled road (kernel/walk.lm2) writes the root's exit value only from the root's last cell. A catch: that is the last cell of the root (or of the
# root's --- block) gives no value (gives_none lists it), so the exit fell to the root's fallback return: 0. The rule (LMX_semantics 17.1, line 3643):
# the value of the last statement the root executed. With nothing thrown that is the statement before the catch: (E1-E3: a catch is no value, the cell
# before it is the body's last value, and a --- group whose last cell is catch: hands its flag to its body, as an if: does). With a throw caught by a handler
# that the root runs, the handler's last statement is that value (E4, E5: the container's flag goes into each handler body at its entry).
# Only walk.lm2 changes; no state is added (ret_word, ret_block and block_flag already exist). Every anchor must occur exactly once in the file; otherwise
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
]


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("usage: apply_catch_230.py KERNEL_DIR\n")
        return 2
    path = pathlib.Path(sys.argv[1]) / "walk.lm2"
    text = path.read_text(encoding="utf-8")
    if MARK in text:
        sys.stderr.write("already applied: the marker of the catch rule is in walk.lm2; nothing written\n")
        return 2
    for label, old, new in EDITS:
        found = text.count(old)
        if found != 1:
            sys.stderr.write(f"walk.lm2: anchor {label!r} found {found} times, expected 1; nothing written\n")
            return 2
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("applied: walk.lm2 (4 edits: the cut of count and catch as an if-like cell; the flag of a catch group; the handler flag at entry and before the handler's cells)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

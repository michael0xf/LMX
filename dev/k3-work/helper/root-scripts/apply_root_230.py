#!/usr/bin/env python3
# apply_root_230.py KERNEL_DIR (helper, 28 December 2026; opus, item 230, his rule and his order of the same day).
# The rule (LMX_semantics 17.1): the exit value of a root is that of the last statement EXECUTED in the root's frame, whatever block it stands in.
# So every statement that runs in the root's frame marks itself (no `code = state\running_method` test: an `if:` body and a `---` block run in the
# same frame); a statement gives none where the rule says so (declarations, assignments, while:, for:, each:, until:, and an if: that was not taken);
# an `else:` that is passed over marks nothing; a root's own `return: value` gives its value (the TYPE-less group of the root); no field is added.
# Only interpreter.lm2 changes (and the comment of root_statement in layout.lm2). Every anchor must occur exactly once in its file; otherwise
# nothing is written and the script exits 2. A second run exits 2 (the marker of the rule is already there).
import pathlib
import sys

MARK = "every statement that runs in the frame of the root marks itself"

INTERP_EDITS = [
    (
        "return",
        r"""                # a value where the group describes no result: the translator refuses the source, and no result is obtained (:949, :1265)
""",
        r"""                # the root's own `return: value` gives the file's exit value (LMX_semantics 17.1; docs/DECISIONS.md#root-exit-value): R0 declares no TYPE, so the
                # value is that of an expression of the root, and the root ends as a normal end (flows\returned); a method keeps the refusal below
                if: state\frame\type = 0 && state\frame\rooted != 0
                    rooted_flow :int Interpreter\state_slot_to_int\computed(state (cast: (@@) holder\storage))
                    if: rooted_flow != Interpreter\flows\next
                        return: rooted_flow
                    Memory\destination_source_count\copy(state\result state\answer sizeof(StaticValue))
                    return: Interpreter\flows\returned
                # a value where the group describes no result: the translator refuses the source, and no result is obtained (:949, :1265)
""",
    ),
    (
        "mark",
        r"""                    # the root's own statement (LMX_semantics 17.1; docs/DECISIONS.md#root-exit-value): before it runs, the exit value is none, and its cell is the mark
                    # that the statement form asks before it copies a call's answer; a block or an actual inside it is another cell and never has the mark
                    if: state\frame != 0 && state\frame\rooted != 0 && code = state\running_method
""",
        r"""                    # every statement that runs in the frame of the root marks itself, in whatever block it stands: the exit value is the value of the last statement
                    # the root executed (LMX_semantics 17.1); the actions of `finally:` run after the result is retained and do not take its place (LMX_semantics :1806).
                    # Before the statement runs, the exit value is none, and its cell is the mark that the statement form asks before it copies an answer.
                    # An `else:` that is passed over (its `if:` was taken) is not run, so it marks nothing
                    if: state\frame != 0 && state\frame\rooted != 0 && (what != Builder\cells\word_else || taken = 0)
""",
    ),
    (
        "clear",
        r"""                    # after the root's own statement that is not a call or a path (an `if:`, a `while:`, a declaration, a store), the exit value is none again,
                    # whatever a nested call wrote into state\result; the mark goes
                    if: state\frame != 0 && state\frame\rooted != 0 && code = state\running_method
                        # what gives no value: a declaration, `if:`, `while:`, `return:`, and an assignment (`:=`, `+=` and the rest; `x++` and `++x` give their value)
                        gives_none :int (cast: (int) (what = Builder\cells\declaration || what = Builder\cells\word_if || what = Builder\cells\word_while || what = Builder\cells\word_return))
                        assign_word :@KernelLmx Names\arena_slot\lookup(state\arena cells + at)
""",
        r"""                    # after a statement of the root's frame that gives no value, the exit value is none again, whatever it or a nested call wrote into state\result
                    # (LMX_semantics 17.1); the mark goes
                    if: state\frame != 0 && state\frame\rooted != 0
                        # what gives no value: a declaration, `while:`, `return:`, an `if:` that was not taken (one that was gives the value of its last statement run),
                        # `for:` and `each:` (below), and an assignment (`:=`, `+=` and the rest; `x++` and `++x` give their value)
                        gives_none :int (cast: (int) (what = Builder\cells\declaration || what = Builder\cells\word_while || what = Builder\cells\word_return || (what = Builder\cells\word_if && taken = 0)))
                        assign_word :@KernelLmx Names\arena_slot\lookup(state\arena cells + at)
                        if: Printer\arena_place\field(state\arena cells + at) = Printer\field\frame && assign_word != 0 && (Printer\arena_name_word\equals(state\arena assign_word "for") != 0 || Printer\arena_name_word\equals(state\arena assign_word "each") != 0)
                            gives_none := 1
""",
    ),
    (
        "until",
        r"""                        if: closed = 0 && met = 0
                            at := 0U
                            taken := -1
                            continue
                        at := at + 1U
                        continue
""",
        r"""                        if: closed = 0 && met = 0
                            at := 0U
                            taken := -1
                            continue
                        # `until:` gives none at the root, whatever its body ran last (LMX_semantics 17.1)
                        if: state\frame != 0 && state\frame\rooted != 0
                            Memory\destination_value_count\fill(state\result 0 sizeof(StaticValue))
                        at := at + 1U
                        continue
""",
    ),
]

LAYOUT_EDITS = [
    (
        "comment",
        r"""            # the cell of the root's own statement that runs now (helper, 27 December; the mark that the statement form asks before it copies a call's answer as
            # the root's exit value); 0 when no root statement runs; set by the statements loop only
            root_statement :@@
""",
        r"""            # the cell of the statement of the root's frame that runs now (LMX_semantics 17.1; docs/DECISIONS.md#root-exit-value): the statements loop sets it for every
            # statement run in that frame, in whatever block it stands, and the statement form copies a call's or an expression's answer into the result when the cell
            # is this one; 0 when no root statement runs; set by the statements loop only
            root_statement :@@
""",
    ),
]


def apply(text, edits, name):
    for label, old, new in edits:
        found = text.count(old)
        if found != 1:
            sys.stderr.write(f"{name}: anchor {label!r} found {found} times, expected 1; nothing written\n")
            sys.exit(2)
        text = text.replace(old, new, 1)
    return text


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("usage: apply_root_230.py KERNEL_DIR\n")
        return 2
    kernel = pathlib.Path(sys.argv[1])
    interp_path = kernel / "interpreter.lm2"
    layout_path = kernel / "layout.lm2"
    interp = interp_path.read_text(encoding="utf-8")
    layout = layout_path.read_text(encoding="utf-8")
    if MARK in interp:
        sys.stderr.write("already applied: the marker of the rule is in interpreter.lm2; nothing written\n")
        return 2
    new_interp = apply(interp, INTERP_EDITS, "interpreter.lm2")
    new_layout = apply(layout, LAYOUT_EDITS, "layout.lm2")
    interp_path.write_text(new_interp, encoding="utf-8", newline="\n")
    layout_path.write_text(new_layout, encoding="utf-8", newline="\n")
    print("applied: interpreter.lm2 (4 edits), layout.lm2 (1 comment)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

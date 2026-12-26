#!/usr/bin/env python3
"""Refuse a named Array given without `@` to an input `@[]T`, in the interpreter (kernel/interpreter.lm2), over kernel 218 (v4).

The translator refuses this call by its route table, in the call's binder (walk.lm2): «the conversion table has no route from the
TYPE of the actual to the TYPE of the input». The interpreter gives the input the caller's own elements instead: the silent fault
of book 0229, 01a (OPERATORS-218 row 52: translator 11, interpreter 99). The three insertions:

1. state_bare_array_to_int\\flagged (new function before the C stack comment): 1 where the actual is a bare name whose place in the
   caller's frame is declared as an Array (the test of the actual's node and of the record of its place; `@name` is a group, a
   pointer name is declared as a pointer, a value is no name).
2. state_callee_actuals_labels_to_int, `handed`: after an actual is copied into state\\values, the flagged actual gets exponent := 1
   (exponent is read only for numbers; an Array value never reads it). The mark only travels to the binder.
3. computed_source (declaration slots, a second path): an actual marked 1 given to a pointer input `@[]T` (behind(kind)) is refused
   with the translator's sentence; the mark is cleared after the check. Input TYPE: typed(head), which works here at run time.
4. filled, the record path (where an input is a record, which is the case of the call in book 0229, 01a: the debug line FILLED field=4
   shows the slot is a record): before the input is written from its actual, the same check with the record's TYPE (type); the mark is cleared.

    python3 -B apply_interpreter.py <kernel-3 folder>     (once, to a copy: kernel/interpreter.lm2 is changed in place)

Each anchor must occur exactly once; nothing is written when one does not, or when the patch is there already. The sentence is the
translator's; the translator also prints the input's name after it, the interpreter does not.
"""
import sys
from pathlib import Path

MARK = "state_bare_array_to_int:"

HELPER_ANCHOR = "        # THE END OF THE C STACK (:1437"
HELPER = r"""        # a named actual that is a bare name of an Array place (declared as an Array in the caller's frame), marked so that the binder of a pointer input
        # `@[]T` refuses it as the translator does. 1 for such an actual; 0 for every other one (`@name` is a group, a pointer name is declared as a pointer)
        state_bare_array_to_int:
            state :@InterpreterState
            actual :@@
            return: int
            flagged:
                arena :@KernelArena state\arena
                kind :int Printer\arena_place\field(arena actual)
                if: kind != Printer\field\atom && kind != Printer\field\frame
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(arena actual)
                if: name = 0
                    return: 0
                found :@@ Interpreter\state_name_to_ref_ref\visible(state name)
                if: found = 0
                    return: 0
                declared_type :@KernelLmx Records\value\type_of((cast: (@byte) found@))
                if: declared_type = 0
                    return: 0
                return: (cast: (int) (Interpreter\state_type_to_ref_lmx\element(state declared_type) != 0))
        ---
"""

MARK_ANCHOR = ("                            if: flow = Interpreter\\flows\\next\n"
               "                                Memory\\destination_source_count\\copy(state\\values + from + target, state\\answer, sizeof(StaticValue))\n"
               "                                present[target] := 1\n")
RECORD_ANCHOR = "                record :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state type answer)\n"
RECORD_TEXT = ("                # a named Array given without `@` to a pointer input `@[]T` is refused, as the translator refuses it (the same sentence); it is not shared\n"
               "                if: position < count && answer\\exponent = 1 && Interpreter\\state_type_to_ref_lmx\\behind(state type) != 0\n"
               "                    return: Interpreter\\state_rule_to_int\\refuse(state \"the conversion table has no route from the TYPE of the actual to the TYPE of the input\")\n"
               "                if: position < count\n"
               "                    answer\\exponent := 0\n")

MARK_TEXT = ("                            if: flow = Interpreter\\flows\\next\n"
             "                                Memory\\destination_source_count\\copy(state\\values + from + target, state\\answer, sizeof(StaticValue))\n"
             "                                # a named Array given without `@` is marked for the binder of a pointer input `@[]T` (exponent is read for numbers only)\n"
             "                                if: Interpreter\\state_bare_array_to_int\\flagged(state valued) != 0\n"
             "                                    (state\\values + from + target)\\exponent := 1\n"
             "                                present[target] := 1\n")

REFUSE_ANCHOR = "                made :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state kind given)\n"
REFUSE_TEXT = ("                # a named Array given without `@` to a pointer input `@[]T` is refused, as the translator refuses it (the same sentence); it is not shared\n"
               "                if: position < count && given\\exponent = 1 && Interpreter\\state_type_to_ref_lmx\\behind(state kind) != 0\n"
               "                    return: Interpreter\\state_rule_to_int\\refuse(state \"the conversion table has no route from the TYPE of the actual to the TYPE of the input\")\n"
               "                if: position < count\n"
               "                    given\\exponent := 0\n")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1]) / "kernel" / "interpreter.lm2"
    text = path.read_text(encoding="utf-8")
    if MARK in text:
        sys.exit(f"already applied: {MARK} is in {path}")
    anchors = {"helper": HELPER_ANCHOR, "mark": MARK_ANCHOR, "refuse": REFUSE_ANCHOR, "record": RECORD_ANCHOR}
    for name, anchor in anchors.items():
        found = text.count(anchor)
        if found != 1:
            sys.exit(f"anchor {name} found {found} times, expected once")
    text = text.replace(HELPER_ANCHOR, HELPER + HELPER_ANCHOR, 1)
    text = text.replace(MARK_ANCHOR, MARK_TEXT, 1)
    text = text.replace(REFUSE_ANCHOR, REFUSE_TEXT + REFUSE_ANCHOR, 1)
    text = text.replace(RECORD_ANCHOR, RECORD_TEXT + RECORD_ANCHOR, 1)
    path.write_text(text, encoding="utf-8")
    print(f"applied: helper, mark in handed, refusal in computed_source and in the record path of filled, in {path}")


if __name__ == "__main__":
    main()

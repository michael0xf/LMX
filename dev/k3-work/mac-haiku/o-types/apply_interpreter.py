#!/usr/bin/env python3
"""Refuse a named Array given without `@` to an input `@[]T`, in the interpreter (kernel/interpreter.lm2), over kernel 218.

The translator refuses this call by its route table, in the call's binder (walk.lm2): «the conversion table has no route from the
TYPE of the actual to the TYPE of the input». The interpreter gives the input the caller's own elements instead: the silent fault
of book 0229, 01a (OPERATORS-218 row 52: translator 11, interpreter 99). This patch puts the same sentence where the actuals of a call
are bound (state_callee_actuals_labels_to_int, the loop `handed`), for an actual that is a name declared as an Array place.

A name declared as a pointer (`reference :@[]int @source`) is passed as the pointer it is: the translator accepts it (99), and so
does the interpreter. The check reads the declared TYPE of the name's place in the caller's frame, because the evaluated value of a
name holds the same Array for both (an earlier version that looked at the evaluated value refused that pointer too; that is the
reason for this one).

    python3 -B apply_interpreter.py <kernel-3 folder>     (applied once, to a copy: kernel/interpreter.lm2 is changed in place)

Both anchors must occur exactly once; nothing is written when one does not, or when the patch is there already. The sentence is the
translator's; the translator also prints the input's name after it, the interpreter does not.
"""
import sys
from pathlib import Path

MARK = "state_bare_array_to_int:"

HELPER_ANCHOR = "        # THE END OF THE C STACK (:1437"
HELPER = r"""        # a named actual that is an Array place, given without `@`, to an input `@[]T` of the callee: the input would share the caller's elements (the silent
        # fault of book 0229, 01a). The translator refuses the same call by its route table (walk.lm2, the call's binder) with the same sentence. 1 where the input
        # at position is a pointer to an Array and the actual is a name whose place is declared as an Array; 0 otherwise (a pointer name is passed as it is)
        state_bare_array_to_int:
            state :@InterpreterState
            group :@KernelLmx
            position :size_t
            actual :@@
            return: int
            refused:
                arena :@KernelArena state\arena
                # a bare name is an atom, or a frame's place (a local); an address-of `@name` is a group, and is passed as it is
                kind :int Printer\arena_place\field(arena actual)
                if: kind != Printer\field\atom && kind != Printer\field\frame
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(arena actual)
                if: name = 0
                    return: 0
                input_type :@KernelLmx 0
                cells :@@ (cast: (@@) group\storage)
                seen :size_t 0U
                at :size_t 0U
                while: at < length(group)
                    if: Builder\list_place_to_int\cell(state\list cells + at) = Builder\cells\declaration
                        if: Interpreter\state_group_label_marker_to_int\is_type(state group Names\arena_slot\lookup(arena cells + at)) = 0
                            if: seen = position
                                # the record of the input's declaration: its TYPE as the record holds it (`@[]T` is a pointer record here). The word of the
                                # declaration is not read: at run time the walk's state is not there to type it (state_word_to_ref_lmx\typed gives 0)
                                input_type := Records\value\type_of((cast: (@byte) (cells + at)@))
                                at := length(group)
                            seen := seen + 1U
                        ---
                    at := at + 1U
                if: input_type = 0 || Interpreter\state_type_to_ref_lmx\behind(state input_type) = 0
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

CALL_ANCHOR = "                    if: flow = Interpreter\\flows\\next\n                        if: Interpreter\\state_to_int\\widened(state) != 0\n"
CALL = r"""                    # a named Array given without `@` to a pointer input `@[]T` is refused, as the translator refuses it (the same sentence); it is not shared
                    if: flow = Interpreter\flows\next && Interpreter\state_bare_array_to_int\refused(state callee\parent target valued) != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the actual to the TYPE of the input")
"""


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1]) / "kernel" / "interpreter.lm2"
    text = path.read_text(encoding="utf-8")
    if MARK in text:
        sys.exit(f"already applied: {MARK} is in {path}")
    for anchor in (HELPER_ANCHOR, CALL_ANCHOR):
        found = text.count(anchor)
        if found != 1:
            sys.exit(f"anchor found {found} times, expected once: {anchor.strip()[:80]}")
    text = text.replace(HELPER_ANCHOR, HELPER + HELPER_ANCHOR, 1)
    text = text.replace(CALL_ANCHOR, CALL + CALL_ANCHOR, 1)
    path.write_text(text, encoding="utf-8")
    print(f"applied: helper and call check in {path}")


if __name__ == "__main__":
    main()

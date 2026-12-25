#!/usr/bin/env python3
# dev/k3-work/mac-haiku/ring-208/apply.py (mac-haiku, 25 December 2026): the change of sys.changeParent on kernel 208 (167b64bda).
#
# The same change as dev/k3-work/mac-haiku/ring/ring-d68226d63.patch, written by exact text onto the sources of 208: each anchor must
# occur once in its file, else nothing is written. Variant B of Opus: the method Records\change_parent beside place_source_bytes_to_ref
# (records.lm2), and the writer branch of walk.lm2 writes `sys.changeParent(S, P)` as a call of that method through library and named_path.
# l1_emit_expr.lm2:1077 is not touched. The new words of the refusal are the interpreter's own (interpreter.lm2 refuses the same change).
#
#   python3 apply.py <the kernel-3 folder>        # the folder that holds kernel/records.lm2 and kernel/walk.lm2
#
# A second run refuses: the method is there already. Opus's count of 3,586,902 change_parent stores is not checked here.

import pathlib
import sys

REC_ANCHOR = r'''        place_source_bytes_to_ref:
            @: place source
            bytes :size_t
            return: @
            taken:
                Memory\destination_source_count\copy(place source bytes)
                return: place
        ---
'''

METHOD = r'''        # sys.changeParent(item, parent) of the program (LMX_semantics 13.6; interpreter.lm2 refuses the same change): the walk up from parent by the header parent
        # meets item where item would become its own ancestor, and then the program stops with the interpreter's words and exit 16, writing nothing; any other change
        # stores parent in the header of item alone (0 stores at once: the walk does not start)
        item_owner_to_int:
            item :@KernelLmx
            owner :@KernelLmx
            return: int
            change:
                ancestor :@KernelLmx owner
                while: ancestor != 0
                    if: ancestor = item
                        c.fprintf(c.stderr "a change of the parent that would make a Structure its own ancestor\n")
                        c.exit(16)
                    ancestor := ancestor\parent
                item\parent := owner
                return: 0
'''

WALK_ANCHOR = r'''                # the operator of the language `sys.alignof(T)` is written as L1 spells it, `sys\alignof(T)` (L1 section 17, the table of the operators of the machine)
                if: Walk\lmx_system_to_int\is(name) != 0
                    if: LowerOut\text_word_to_int\add(text "sys\\") != 0 || LowerOut\text_bytes_count_to_int\add(text (cast: (@char) name\storage) + 4U length(name) - 4U) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
'''

WALK_NEW = r'''                # the operator of the language `sys.alignof(T)` is written as L1 spells it, `sys\alignof(T)` (L1 section 17, the table of the operators of the machine);
                # `sys.changeParent(S, P)` is written as the call of the kernel's method Records\change_parent (records.lm2), which walks up from P and stops by words where it would make a ring
                if: Walk\lmx_system_to_int\is(name) != 0
                    change_call :@KernelLmx 0
                    if: Walk\lmx_text_to_int\among(name "sys.changeParent") != 0
                        change_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "item_owner_to_int")
                        if: change_call = 0
                            return: Walk\state_form_to_int\note(state "sys.changeParent")
                        kept_callee :@KernelLmx state\callee
                        state\callee := change_call
                        named :int Walk\state_slot_text_to_int\named_path(state 0 text)
                        state\callee := kept_callee
                        if: named != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                            return: 2
                    if: change_call = 0 && (LowerOut\text_word_to_int\add(text "sys\\") != 0 || LowerOut\text_bytes_count_to_int\add(text (cast: (@char) name\storage) + 4U length(name) - 4U) != 0 || LowerOut\text_char_to_int\put(text '(') != 0)
                        return: 2
'''


def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        sys.exit(f"apply.py: the anchor of {label} occurs {count} times, not once; nothing is written")
    return text.replace(old, new)


def read(path):
    return path.open(encoding="utf-8", newline="").read()


def write(path, text):
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: apply.py <kernel-3 folder>")
    kernel = pathlib.Path(sys.argv[1]) / "kernel"
    records_path = kernel / "records.lm2"
    walk_path = kernel / "walk.lm2"
    records = read(records_path)
    walk = read(walk_path)
    if "        item_owner_to_int:\n" in records:
        sys.exit("apply.py: the method change_parent is in records.lm2 already; the change is applied")
    # the method comes after the separator that follows place_source_bytes_to_ref, and a separator comes after it
    records = replace_once(records, REC_ANCHOR, REC_ANCHOR + METHOD + "        ---\n", "records.lm2")
    walk = replace_once(walk, WALK_ANCHOR, WALK_NEW, "walk.lm2")
    write(records_path, records)
    write(walk_path, walk)
    print(f"applied: {records_path} (+{METHOD.count(chr(10)) + 1} lines), {walk_path}")


if __name__ == "__main__":
    main()

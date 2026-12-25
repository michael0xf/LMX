#!/usr/bin/env python3
# dev/k3-work/mac-haiku/move-field/apply_move_field.py (mac-haiku, 25 December 2026): the parts of moveField that apply_move_field_212.py uses:
# the group Records\move_field_to_int (records.lm2), the call and the method moved_field (interpreter.lm2), the anchors, and the functions that
# read and write a file as it is (newline=''), so a Windows checkout keeps its line endings; an anchor matches the file's own line ending.
# The walk of kernel 211 that this file once applied (a branch in advance) is superseded: this file refuses to run on its own.
#   python3 apply_move_field_212.py <the kernel-3 folder>

import pathlib
import sys

REC_ANCHOR = r'''                item\parent := owner
                return: 0
        ---
'''

REC_GROUP = r'''        # moveField(item, parent, index) of the program (LMX_semantics 13.6; the interpreter's moved_field does the same): every check comes before the first write,
        # so a refusal leaves the graph as it was: a null item or parent is a dereference of a null pointer; a move into item itself or into one of its descendants
        # (the walk up from parent by the header parent meets item); an index past the length of parent; an item held twice in its former parent (the former slot is
        # found before the store). Then the store into parent[index] replaces what stood there (its own parent header stays), the header parent of item becomes
        # parent, and the former slot becomes 0; onto its own slot nothing changes
        move_field_to_int:
            item :@KernelLmx
            parent :@KernelLmx
            index :size_t
            return: int
            change:
                ancestor :@KernelLmx parent
                former :@KernelLmx 0
                fcells :@@ 0
                at :size_t 0U
                found :int 0
                slot :size_t 0U
                if: item = 0 || parent = 0
                    c.fprintf(c.stderr "a dereference of a null pointer\n")
                    c.exit(16)
                former := item\parent
                while: ancestor != 0
                    if: ancestor = item
                        c.fprintf(c.stderr "a move of a field into itself or into a descendant\n")
                        c.exit(16)
                    ancestor := ancestor\parent
                if: index >= length(parent)
                    c.fprintf(c.stderr "a move of a field past the length of its new parent\n")
                    c.exit(16)
                if: former != 0
                    fcells := (cast: (@@) former\storage)
                    while: at < length(former)
                        if: (cast: (@KernelLmx) fcells[at]) = item
                            found := found + 1
                            slot := at
                        at := at + 1U
                if: found > 1
                    c.fprintf(c.stderr "a move of a field held twice in its former parent\n")
                    c.exit(16)
                if: former = parent && found = 1 && slot = index
                    return: 0
                pcells :@@ (cast: (@@) parent\storage)
                pcells[index] := (cast: (@) item)
                item\parent := parent
                if: former != 0 && found = 1
                    fcells[slot] := 0
                return: 0
        ---
'''

WALK_ANCHOR = r'''                if: Walk\lmx_system_to_int\is(name) != 0
                    change_call :@KernelLmx 0
'''

CALL_ANCHOR = r'''                if: Printer\arena_name_word\equals(arena word "sys.changeParent") != 0 && length(holder) = 2U
                    return: Interpreter\state_slot_to_int\moved_under(state slot)
'''

CALL_BRANCH = r'''                # `moveField(@Struct, @Parent, index)`: the Structure goes into Parent[index] (LMX_semantics 13.6); the checks come before any write.
                # A name the program declares itself (a Structure or a method) is its own: not taken here
                if: Printer\arena_name_word\equals(arena word "moveField") != 0 && Interpreter\state_name_to_ref_lmx\modeled(state word) = 0
                    if: length(holder) != 3U
                        return: Interpreter\state_rule_to_int\refuse(state "moveField takes three arguments: the Structure, its new Parent and the index")
                    return: Interpreter\state_slot_to_int\moved_field(state slot)
'''

METHOD_ANCHOR = r'''            # `parent(p)`: the Structure that the one p points to stands in'''

METHOD = r'''            # `moveField(@Struct, @Parent, index)` (LMX_semantics 13.6; the compiled Records\move_field_to_int does the same): the checks come before any write (a null
            # Structure or Parent, a move into the Structure itself or a descendant, an index past the length of Parent or below 0, a fractional index, a Structure held
            # twice in its former parent); then Parent[index] takes the Structure, its header parent becomes Parent, and the former slot becomes 0; onto its own slot
            # nothing changes
            moved_field:
                cells :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
                first :int Interpreter\state_slot_to_int\pointed(state cells)
                if: first != Interpreter\flows\next
                    return: first
                moved :@KernelLmx (cast: (@KernelLmx) state\target)
                if: moved = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                second :int Interpreter\state_slot_to_int\pointed(state cells + 1U)
                if: second != Interpreter\flows\next
                    return: second
                proposed :@KernelLmx (cast: (@KernelLmx) state\target)
                if: proposed = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                third :int Interpreter\state_slot_to_int\computed(state cells + 2U)
                if: third != Interpreter\flows\next
                    return: third
                answer :@StaticValue state\answer
                if: answer\floating != 0
                    return: Interpreter\state_rule_to_int\refuse(state "a move of a field to a fractional index is not interpreted yet")
                if: answer\negative != 0 && answer\magnitude != 0ULL
                    return: Interpreter\state_rule_to_int\refuse(state "a move of a field past the length of its new parent")
                index :size_t (cast: (size_t) answer\magnitude)
                ancestor :@KernelLmx proposed
                while: ancestor != 0
                    if: ancestor = moved
                        return: Interpreter\state_rule_to_int\refuse(state "a move of a field into itself or into a descendant")
                    ancestor := ancestor\parent
                if: index >= length(proposed)
                    return: Interpreter\state_rule_to_int\refuse(state "a move of a field past the length of its new parent")
                former :@KernelLmx moved\parent
                fcells :@@ 0
                at :size_t 0U
                found :int 0
                old_slot :size_t 0U
                if: former != 0
                    fcells := (cast: (@@) former\storage)
                    while: at < length(former)
                        if: (cast: (@KernelLmx) fcells[at]) = moved
                            found := found + 1
                            old_slot := at
                        at := at + 1U
                if: found > 1
                    return: Interpreter\state_rule_to_int\refuse(state "a move of a field held twice in its former parent")
                if: former != proposed || found != 1 || old_slot != index
                    pcells :@@ (cast: (@@) proposed\storage)
                    pcells[index] := (cast: (@) moved)
                    moved\parent := proposed
                    if: former != 0 && found = 1
                        fcells[old_slot] := 0
                Interpreter\state_heads_to_int\aged(state)
                Memory\destination_value_count\fill(state\answer 0 sizeof(StaticValue))
                return: Interpreter\flows\next
'''


def eol_of(text):
    # the line ending the file holds on disk: CRLF where the file has them (a Windows checkout), LF otherwise
    return "\r\n" if "\r\n" in text else "\n"


def adapt(piece, eol):
    return piece if eol == "\n" else piece.replace("\n", eol)


def replace_exact(text, old, new, label):
    eol = eol_of(text)
    old, new = adapt(old, eol), adapt(new, eol)
    count = text.count(old)
    if count != 1:
        sys.exit(f"apply_move_field.py: the anchor of {label} occurs {count} times, not once; nothing is written")
    return text.replace(old, new, 1)


def replace_once(text, old, new, label, after=False):
    eol = eol_of(text)
    old, new = adapt(old, eol), adapt(new, eol)
    count = text.count(old)
    if count != 1:
        sys.exit(f"apply_move_field.py: the anchor of {label} occurs {count} times, not once; nothing is written")
    return text.replace(old, old + new if after else new + old, 1)


def read(path):
    return path.open(encoding="utf-8", newline="").read()


def write(path, text):
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    sys.exit("apply_move_field.py: the walk of kernel 211 that this file applied (a branch in advance) is superseded; "
             "apply moveField on kernel 212 with apply_move_field_212.py <kernel-3 folder>")


if __name__ == "__main__":
    main()

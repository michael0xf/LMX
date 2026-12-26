#!/usr/bin/env python3
"""i386, 224, the index of an Array (opus's case 7 of interpreter_books: «the offset of two coordinates does not wrap»).

Base: the kernel of 18faae8e54 with parts two and A (224a). The index of every axis is narrowed to size_t at the offset computation
(old lines 4504 and 4506); the only check before it is for one axis, and the check on the whole offset comes after the narrowing. On i386 an
index of 2^63 becomes 0 and a[row][0] is read (19 for 42); the sound answer is an operation failure, which the program catches (42).
Fix: the check on the 64-bit value before the narrowing; an index above the size_t range is outside any Array, the same failure as the
neighbouring check. On x86-64 nothing changes for a valid program (no index there exceeds the size_t range).

Usage: python3 -B apply_224c_index7.py KERNEL_DIR  (the kernel/ folder of a copy; the old text must occur once; a second run refuses)
"""
import sys
from pathlib import Path

FILE = "interpreter.lm2"
# the guard: the new text ends with the old anchor's second line, so the anchor alone would match again after the change
MARK = "the index is compared on its 64-bit value before it is narrowed to size_t"
OLD = (
    "                        return: Interpreter\\state_failure_to_int\\raised(state)\n"
    "                    # «Index computation must not wrap an invalid mathematical result into a valid element» (LMX_semantics :2156)\n"
)
NEW = (
    "                        return: Interpreter\\state_failure_to_int\\raised(state)\n"
    "                    # the index is compared on its 64-bit value before it is narrowed to size_t: an index above the size_t range is outside any Array (on i386 2^63 must not become 0)\n"
    "                    if: answer\\magnitude > (cast: (ulonglong) (cast: (size_t) -1))\n"
    "                        return: Interpreter\\state_failure_to_int\\raised(state)\n"
    "                    # «Index computation must not wrap an invalid mathematical result into a valid element» (LMX_semantics :2156)\n"
)


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    path = Path(sys.argv[1]) / FILE
    text = path.read_text(encoding="utf-8")
    if MARK in text:
        print(f"REFUSED I7: the marker line is already in {FILE}; nothing written", file=sys.stderr)
        sys.exit(2)
    count = text.count(OLD)
    if count != 1:
        print(f"REFUSED I7: the old text occurs {count} times in {FILE}; nothing written", file=sys.stderr)
        sys.exit(2)
    path.write_text(text.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"applied I7 to {FILE} (+{NEW.count(chr(10)) - OLD.count(chr(10))} lines)")


if __name__ == "__main__":
    main()

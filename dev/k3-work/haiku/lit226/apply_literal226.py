"""Mend of the literal for 226 (haiku, 26 December 2026; the order of Opus: one place, not one per name).

Before the mend a quoted text written at a pointer to an LMX value (the operand of sys.fromLmx and the other sys operators,
LMX_semantics :3038) was passed raw: the C wants a KernelLmx pointer, TinyCC warns "assignment from incompatible pointer type"
and the program falls. The Array block of the actuals loop (kernel/walk.lm2, call routine) routes a written literal through
state_slot_literal_to_int only when the formal is an Array; a pointer to an LMX value is not. The mend makes the literal a local
Array of char, as a named text is (formal TYPE = lmx_pointer, from kernel/types.lm2), by one inserted block before that Array check.

Run: python3 -I -B apply_literal226.py TREE   (TREE holds lmx-dev/kernel-3/kernel/walk.lm2; a second run changes nothing).
The file keeps its own line endings (walk.lm2 is CRLF in git); the bytes outside the block are not touched.
"""
import sys
from pathlib import Path

ANCHOR_A = b"                        state\\auto_type := array_auto_type"
ANCHOR_B = (b"                        if: wanted_array != 0 && Walk\\arena_type_to_int\\array(arena wanted_array) != 0"
            b" && Walk\\arena_type_to_int\\pointer(arena wanted_array) = 0")
MEND = [
    "                        # a quoted text given at a pointer to an LMX value (the operand of sys.fromLmx and the other sys operators, LMX_semantics :3038)",
    "                        # is an Array of char: the literal is made a local Array as a named text is (state_slot_literal_to_int). Mend of 26 December 2026 (haiku)",
    "                        mend_slot :@@ (cast: (@@) values[at])",
    "                        if: wanted_array != 0 && wanted_array = Types\\arena_to_ref_lmx\\lmx_pointer(arena) && (Printer\\arena_place\\field(arena mend_slot) = Printer\\field\\literal || Printer\\arena_place\\field(arena mend_slot) = Printer\\field\\record)",
    "                            wanted_array := Types\\arena_to_ref_lmx\\characters(arena)",
]


def main(tree):
    path = Path(tree) / "lmx-dev" / "kernel-3" / "kernel" / "walk.lm2"
    data = path.read_bytes()
    first = MEND[0].encode("ascii")
    if first in data:
        print("already applied; nothing changed")
        return 0
    for eol in (b"\r\n", b"\n"):
        pair = ANCHOR_A + eol + ANCHOR_B + eol
        count = data.count(pair)
        if count == 1:
            block = b"".join(line.encode("ascii") + eol for line in MEND)
            data = data.replace(pair, ANCHOR_A + eol + block + ANCHOR_B + eol, 1)
            path.write_bytes(data)
            print("applied 1 of 1 blocks; line ending", "CRLF" if eol == b"\r\n" else "LF")
            return 0
    print("anchor not found exactly once; nothing changed")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

#!/usr/bin/env python3
"""i386, 224, part A (opus: «one writer of a number for all»): the signed and the unsigned 64-bit digits are written by the 64-bit writer
of part two (LowerOut\\text_decimal_to_int), not through a size_t. On i386 a size_t holds 32 bits: the cast of a 64-bit value to size_t
before the writer lost the high word (2^40 became 0). Base: the kernel of part two (0eb1237d17).

  A01 graph_tool.lm2  the signed digits of a negative value: (zero - value) as ulonglong
  A02 graph_tool.lm2  the signed digits of a non-negative value: ulonglong
  A03 graph_tool.lm2  the unsigned digits of an 8-byte address (ulonglong): ulonglong

The 1-, 2- and 4-byte cases (lines 319, 323, 327) are not 64-bit values and fit a 32-bit size_t: unchanged, named. The floating sizes
(graph_tool 939 and graph_put real4/real8/real16) are part B: a real of 12 bytes needs a method of its own.
Usage: python3 -B apply_224a.py KERNEL_DIR (the kernel/ folder of a copy of part two; each old text once).
"""
import sys
from pathlib import Path

EDITS = [
    ("A01", "graph_tool.lm2",
     "return: LowerOut\\text_number_to_int\\write(text (cast: (size_t) (cast: (ulonglong) (zero - value))))",
     "return: LowerOut\\text_decimal_to_int\\write(text (cast: (ulonglong) (zero - value)))"),
    ("A02", "graph_tool.lm2",
     "return: LowerOut\\text_number_to_int\\write(text (cast: (size_t) (cast: (ulonglong) value)))",
     "return: LowerOut\\text_decimal_to_int\\write(text (cast: (ulonglong) value))"),
    ("A03", "graph_tool.lm2",
     "return: LowerOut\\text_number_to_int\\write(text (cast: (size_t) (cast: (@ulonglong) address)@))",
     "return: LowerOut\\text_decimal_to_int\\write(text (cast: (ulonglong) (cast: (@ulonglong) address)@))"),
]


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    kernel = Path(sys.argv[1])
    texts = {}
    for row, name, old, new in EDITS:
        if name not in texts:
            texts[name] = (kernel / name).read_text(encoding="utf-8")
        count = texts[name].count(old)
        if count != 1:
            print(f"REFUSED {row} {name}: the old text occurs {count} times; nothing written", file=sys.stderr)
            sys.exit(2)
        texts[name] = texts[name].replace(old, new, 1)
        print(f"applied {row} to {name}")
    for name, text in texts.items():
        (kernel / name).write_text(text, encoding="utf-8")
    print(f"done: {len(EDITS)} edits over {len(texts)} file")


if __name__ == "__main__":
    main()

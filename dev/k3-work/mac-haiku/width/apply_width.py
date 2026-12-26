#!/usr/bin/env python3
"""The word of the NeedTable bit sets is a 64-bit TYPE: `ulonglong`, not `size_t` (which is 32 bits on i386).

Kernel 221 is 18faae8e54 on main (its kernel folder is byte for byte the base of 222). The table keeps `masks` and `closure` as
words of bits: the word count is `count / 64U + 1U`, and a place is bit `place % 64U` of word `place / 64U`. With `size_t` words a
shift by 32..63 is undefined on i386 (see astra-1's machines/width.md). The rule: one TYPE of 64 bits for the word everywhere it
is declared, allocated, cast, shifted, or or-ed as a whole word. The count of bits (64) and the layout do not change.

Edits (each old text must occur exactly once in its file; nothing is written when one does not):
  E01 layout.lm2  NeedTable: masks and closure are words of ulonglong
  E02 walk.lm2    the read of a bit of closure: the one of the shift is ulonglong
  E03 walk.lm2    allocation of masks: sizeof(ulonglong) per word (the growth of the table)
  E04 walk.lm2    the pointer of masks is a pointer to ulonglong
  E05 walk.lm2    allocation of closure: sizeof(ulonglong) per word
  E06 walk.lm2    the pointer of closure is a pointer to ulonglong
  E07 walk.lm2    the bit set in masks by a place (the first writer of the walk of names)
  E08 walk.lm2    the bit set in masks by a place (the writer of every place of a method)
  E09 walk.lm2    `gathered`, the word of the closure gathering (or-ed with masks, stored as closure): ulonglong words

Not changed, named (see README.md): own_mask (already ulonglong), absent_mask and wanted_bits (walk.lm2; the same class, left
for the owner's decision because absent_mask is printed through a size_t writer), the sign rows in the platforms count (int, a handful),
the pointer hashes, and the small flag sets (uses, bits 1/2/4).

Usage: python3 -B dev/k3-work/mac-haiku/width/apply_width.py KERNEL_DIR   (the kernel/ folder of a copy of 18faae8e54; the
rows are installed in the tests folder beside it, kernel-3/tests).
"""
import sys
from pathlib import Path

EDITS = [
    ("E01", "layout.lm2",
     "masks :@size_t, closure :@size_t",
     "masks :@ulonglong, closure :@ulonglong"),
    ("E02", "walk.lm2",
     "& (cast: (size_t) 1U)))",
     "& (cast: (ulonglong) 1)))"),
    ("E03", "walk.lm2",
     "masks :@ Walk\\address_size_to_ref\\wider((cast: (@) table\\masks) old * words * sizeof(size_t) room * words * sizeof(size_t))",
     "masks :@ Walk\\address_size_to_ref\\wider((cast: (@) table\\masks) old * words * sizeof(ulonglong) room * words * sizeof(ulonglong))"),
    ("E04", "walk.lm2",
     "table\\masks := (cast: (@size_t) masks)",
     "table\\masks := (cast: (@ulonglong) masks)"),
    ("E05", "walk.lm2",
     "closure :@ Walk\\address_size_to_ref\\wider((cast: (@) table\\closure) old * words * sizeof(size_t) room * words * sizeof(size_t))",
     "closure :@ Walk\\address_size_to_ref\\wider((cast: (@) table\\closure) old * words * sizeof(ulonglong) room * words * sizeof(ulonglong))"),
    ("E06", "walk.lm2",
     "table\\closure := (cast: (@size_t) closure)",
     "table\\closure := (cast: (@ulonglong) closure)"),
    ("E07", "walk.lm2",
     "((cast: (size_t) 1U) << (place_at % 64U))",
     "((cast: (ulonglong) 1) << (place_at % 64U))"),
    ("E08", "walk.lm2",
     "((cast: (size_t) 1U) << (every % 64U))",
     "((cast: (ulonglong) 1) << (every % 64U))"),
    ("E09", "walk.lm2",
     "gathered :@size_t (cast: (@size_t) Memory\\count_size\\allocate(words sizeof(size_t)))",
     "gathered :@ulonglong (cast: (@ulonglong) Memory\\count_size\\allocate(words sizeof(ulonglong)))"),
]

ROWS = [
    ("rows/wide_33.lm2", "width_wide_33.lm2"),
]


def main():
    if len(sys.argv) != 2:
        print("usage: apply_width.py KERNEL_DIR (the kernel/ folder of a copy of 18faae8e54)", file=sys.stderr)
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
    tests = kernel.parent / "tests"
    if not tests.is_dir():
        print(f"REFUSED no tests folder beside {kernel}; nothing written", file=sys.stderr)
        sys.exit(2)
    for name, text in texts.items():
        (kernel / name).write_text(text, encoding="utf-8")
    here = Path(__file__).resolve().parent
    for source, target in ROWS:
        (tests / target).write_text((here / source).read_text(encoding="utf-8"), encoding="utf-8")
        print(f"installed tests/{target}")
    print(f"done: {len(EDITS)} edits over {len(texts)} files; {len(ROWS)} row installed")


if __name__ == "__main__":
    main()

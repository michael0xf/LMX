#!/usr/bin/env python3
"""i386, 224, part B (opus: «ask before the narrowing whether the written number fits»): an Array axis that does not fit the width of size_t
is refused by the words of the product (walk.lm2, the limit check of an Array) and is no longer narrowed. On i386 a size_t holds 32 bits.
The integer axis 2^40 went to Types arena_type_record_negate\\admitted (types.lm2:1310-1337), then to negative_magnitude\\written and to
kept (types.lm2:1194-1205), which keeps the low 32 bits (stored, types.lm2:1207-1221): 2^40 became 0, an empty Array passed the product
check (overflow_declared). The conversion rule stays: kept keeps the low bits of casts and other conversions (LMX_semantics 2.6).

The check sits in the axis path only, before the admitted call (builder.lm2 arena_square\\extent): admitted is shared with the declared
places (admission.lm2:66 and 73) and is not changed. A non-negative axis whose magnitude does not fit sizeof(size_t) bytes of this machine
keeps its exact number in a record of unsigned long long (Literal arena_spelled system "ulonglong"); the walk refuses such a record in the
first loop of its limit check, before a zero axis is looked for, with the existing words of overflow_declared (walk.lm2:7697). On a machine
whose size_t holds 64 bits every magnitude the integer path holds fits, so nothing changes there.

  B01 builder.lm2  the decimal axis (an exact whole number): the check before the written size record (builder.lm2:2285-2287)
  B02 builder.lm2  the integer axis: the check before the admitted call, with the record of unsigned long long (builder.lm2:2289-2291)
  B03 builder.lm2  the helper arena_axis_fits\\size: 1 where the magnitude fits sizeof(size_t), 0 where it does not (before arena_square)
  B04 walk.lm2     the refusal in the first limit loop of an Array: an axis record of unsigned long long (walk.lm2:7686-7688)

Usage: python3 -B apply_224b_narrow.py KERNEL_DIR (the kernel/ folder of a copy of part A; each old text must occur once and each new text
must not be there yet; on any refusal nothing is written).
"""
import sys
from pathlib import Path


def L(*rows):
    return "\n".join(rows) + "\n"


EDITS = [
    ("B01", "builder.lm2",
     L('                    if: Builder\\arena_exact_whole\\whole(arena written @exact_negative @exact_magnitude) != 1 || exact_negative != 0',
       '                        return: 0',
       '                    return: Types\\arena_type_negative_magnitude_to_ref_byte\\written(arena Types\\arena_to_ref_lmx\\size(arena) 0 exact_magnitude)'),
     L('                    if: Builder\\arena_exact_whole\\whole(arena written @exact_negative @exact_magnitude) != 1 || exact_negative != 0',
       '                        return: 0',
       '                    # a declared decimal axis that does not fit the width of size_t keeps its exact number in an unsigned long long record (B02)',
       '                    if: Builder\\arena_axis_fits\\size(exact_magnitude) = 0',
       '                        return: Types\\arena_type_negative_magnitude_to_ref_byte\\written(arena Literal\\arena_spelled\\system(arena "ulonglong") 0 exact_magnitude)',
       '                    return: Types\\arena_type_negative_magnitude_to_ref_byte\\written(arena Types\\arena_to_ref_lmx\\size(arena) 0 exact_magnitude)')),
    ("B02", "builder.lm2",
     L('                if: literal = 0 || Types\\item_to_ref_lmx\\numeric(literal) = Types\\arena_to_ref_lmx\\floating_class(arena)',
       '                    return: 0',
       '                return: Types\\arena_type_record_negate\\admitted(arena Types\\arena_to_ref_lmx\\size(arena) written 0)'),
     L('                if: literal = 0 || Types\\item_to_ref_lmx\\numeric(literal) = Types\\arena_to_ref_lmx\\floating_class(arena)',
       '                    return: 0',
       '                # the check before the narrowing (types.lm2 kept holds the low bits of a value): a non-negative integer axis that does not fit',
       '                # the width of size_t keeps its exact number in an unsigned long long record; the walk refuses it by the words of the product',
       '                axis_negative :int 0',
       '                axis_magnitude :ulonglong 0ULL',
       '                if: Types\\arena_record_to_int\\integer(arena written @axis_negative @axis_magnitude) = 0 && axis_negative = 0 && Builder\\arena_axis_fits\\size(axis_magnitude) = 0',
       '                    return: Types\\arena_type_record_negate\\admitted(arena Literal\\arena_spelled\\system(arena "ulonglong") written 0)',
       '                return: Types\\arena_type_record_negate\\admitted(arena Types\\arena_to_ref_lmx\\size(arena) written 0)')),
    ("B03", "builder.lm2",
     L('        ---',
       '        arena_square:',
       '            arena :@KernelArena',
       '            square :@KernelLmx',
       '            return: @byte'),
     L('        ---',
       '        # 1 where the magnitude of a non-negative integer axis fits the width of size_t (sizeof(size_t) bytes of this machine, the width that',
       '        # walk.lm2 reads an axis at); 0 where it does not. Such an axis keeps its exact number (B02) and the walk refuses it: it is never narrowed',
       '        arena_axis_fits:',
       '            magnitude :ulonglong',
       '            return: int',
       '            size:',
       '                return: (cast: (int) (magnitude <= ((cast: (ulonglong) -1) >> (64U - 8U * sizeof(size_t)))))',
       '        ---',
       '        arena_square:',
       '            arena :@KernelArena',
       '            square :@KernelLmx',
       '            return: @byte')),
    ("B04", "walk.lm2",
     L('                        if: limit_extent@ = 0U',
       '                            limit_zero := 1',
       '                    limit_axis += 1U'),
     L('                        if: limit_extent@ = 0U',
       '                            limit_zero := 1',
       '                    # a declared axis that does not fit the width of size_t: the builder kept its exact number in an unsigned long long record,',
       '                    # never narrowed (builder.lm2 arena_square\\extent, B02, B03), so the words of the product refuse it here, before a zero axis is looked for',
       '                    if: Records\\value\\type_of(limit_value) = Literal\\arena_spelled\\system(arena "ulonglong")',
       '                        LowerOut\\text_to_int\\release(element_text)',
       '                        return: Walk\\state_rule_to_int\\refuse(state "the written extents of an Array multiply to more elements than a size can count")',
       '                    limit_axis += 1U')),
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
        if texts[name].count(new) != 0:
            print(f"REFUSED {row} {name}: the new text is already there (applied before?); nothing written", file=sys.stderr)
            sys.exit(2)
        texts[name] = texts[name].replace(old, new, 1)
        print(f"applied {row} to {name}")
    for name, text in texts.items():
        (kernel / name).write_text(text, encoding="utf-8")
    print(f"done: {len(EDITS)} edits over {len(texts)} files")


if __name__ == "__main__":
    main()

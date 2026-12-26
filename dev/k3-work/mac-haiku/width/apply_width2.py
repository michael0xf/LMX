#!/usr/bin/env python3
"""Width, part two (opus, after part one 'dbe2d4eed9'): the absent mask of the inputs is a 64-bit word, and a required input past the
sixty-fourth is refused by words, as a computed one already is.

Base: the kernel of part one (apply_width.py applied to 18faae8e54). Edits, each old text exactly once in its file, nothing written otherwise:
  W01 lower_text.lm2  the writer of a number takes a 64-bit value: text_decimal_to_int (ulonglong digits), and text_number_to_int
                      writes its size_t through it (one writer of numbers)
  W02 walk.lm2 9609   the header of the program takes `lm_absent :ulonglong`
  W03 walk.lm2 4301   wanted_bits is a 64-bit word
  W04 walk.lm2 4318   the read of wanted_bits is guarded: a bit past the sixty-third is never set, a shift by 64 or more is undefined
  W05 walk.lm2 4329   the bit set in wanted_bits is 64-bit
  W06 walk.lm2 4345   the read of wanted_bits at a computed input (its index is at most 63: refused above 63 at 4343) is 64-bit
  W07 walk.lm2 23782  absent_mask is a 64-bit word
  W08 walk.lm2 23789  a required input past the sixty-fourth is refused by words (the computed one is refused at 24048)
  W09 walk.lm2 24049  the bit of a computed input is 64-bit (after W08, the one left of this form)
  W11 walk.lm2 24068  the number of the mask is written by the 64-bit writer, with the literal ULL
  W12 walk.lm2 4372   the program text that tests a bit of lm_absent: 1ULL and 0ULL
  W13 walk.lm2 4390   the same text (a single line)
  W14 walk.lm2 8335   the same text (required names)
"""
import sys
from pathlib import Path

EDITS = [
    ("W01", "lower_text.lm2",
     """            write:
                scale :size_t 1U
                while: value / scale >= 10U
                    scale := scale * 10U
                while: scale != 0U
                    digit :char (cast: (char) ('0' + (cast: (int) (value / scale % 10U))))
                    if: LowerOut\\text_char_to_int\\put(text digit) != 0
                        return: 1
                    scale := scale / 10U
                return: 0
        ---
        text_lmx_to_int:
""",
     """            write:
                return: LowerOut\\text_decimal_to_int\\write(text (cast: (ulonglong) value))
        ---
        text_decimal_to_int:
            text :@LowerText
            value :ulonglong
            return: int
            # the decimal digits of a 64-bit number: the one writer of numbers; text_number_to_int writes its size_t through it
            write:
                scale :ulonglong 1ULL
                while: value / scale >= 10ULL
                    scale := scale * 10ULL
                while: scale != 0ULL
                    digit :char (cast: (char) ('0' + (cast: (int) (value / scale % 10ULL))))
                    if: LowerOut\\text_char_to_int\\put(text digit) != 0
                        return: 1
                    scale := scale / 10ULL
                return: 0
        ---
        text_lmx_to_int:
"""),
    ("W02", "walk.lm2",
     'text "lm_absent :size_t\\n"',
     'text "lm_absent :ulonglong\\n"'),
    ("W03", "walk.lm2",
     "wanted_bits :size_t 0U",
     "wanted_bits :ulonglong 0ULL"),
    ("W04", "walk.lm2",
     "if: ((wanted_bits >> later) & 1U) != 0U",
     "if: later <= 63U && ((wanted_bits >> later) & (cast: (ulonglong) 1)) != 0ULL"),
    ("W05", "walk.lm2",
     "wanted_bits := wanted_bits | ((cast: (size_t) 1U) << index)",
     "wanted_bits := wanted_bits | ((cast: (ulonglong) 1) << index)"),
    ("W06", "walk.lm2",
     "if: computed != 0 && ((wanted_bits >> index) & 1U) != 0U",
     "if: computed != 0 && ((wanted_bits >> index) & (cast: (ulonglong) 1)) != 0ULL"),
    ("W07", "walk.lm2",
     "absent_mask :size_t 0U",
     "absent_mask :ulonglong 0ULL"),
    ("W08", "walk.lm2",
     """                    if: asks_required != 0 && values[at] = 0 && at <= 63U
                        absent_mask := absent_mask | ((cast: (size_t) 1U) << at)
""",
     """                    if: asks_required != 0 && values[at] = 0 && at > 63U
                        return: Walk\\state_form_to_int\\note(state "a required input past the sixty-fourth" 0)
                    if: asks_required != 0 && values[at] = 0 && at <= 63U
                        absent_mask := absent_mask | ((cast: (ulonglong) 1) << at)
"""),
    ("W09", "walk.lm2",
     "absent_mask := absent_mask | ((cast: (size_t) 1U) << at)",
     "absent_mask := absent_mask | ((cast: (ulonglong) 1) << at)"),
    ("W11", "walk.lm2",
     "if: LowerOut\\text_number_to_int\\write(text absent_mask) != 0 || LowerOut\\text_char_to_int\\put(text 'U') != 0",
     "if: LowerOut\\text_decimal_to_int\\write(text absent_mask) != 0 || LowerOut\\text_word_to_int\\add(text \"ULL\") != 0"),
    ("W12", "walk.lm2",
     'text "U) & 1U) != 0U && ((lm_absent >> "',
     'text "U) & 1ULL) != 0ULL && ((lm_absent >> "'),
    ("W13", "walk.lm2",
     'write(text index) != 0 || LowerOut\\text_word_to_int\\add(text "U) & 1U) != 0U\\n")',
     'write(text index) != 0 || LowerOut\\text_word_to_int\\add(text "U) & 1ULL) != 0ULL\\n")'),
    ("W14", "walk.lm2",
     'write(text (cast: (size_t) which)) != 0 || LowerOut\\text_word_to_int\\add(text "U) & 1U) != 0U\\n")',
     'write(text (cast: (size_t) which)) != 0 || LowerOut\\text_word_to_int\\add(text "U) & 1ULL) != 0ULL\\n")'),
]


def main():
    if len(sys.argv) != 2:
        print("usage: apply_width2.py KERNEL_DIR (the kernel/ folder of a copy of part one)", file=sys.stderr)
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
    print(f"done: {len(EDITS)} edits over {len(texts)} files")


if __name__ == "__main__":
    main()

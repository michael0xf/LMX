#!/usr/bin/env python3
r"""i386, 224, part B (astra-1's note; opus: «graph_tool.lm2:938-942 and graph_put.lm2:892-936 know a floating number of 4, 8 and 16 bytes;
an i386 ldouble has 12. By sizeof of the TYPE on the machine, not by a list of numbers.»).

Base: the scratch copy 224a-copy, that is part two with part A (apply_224a.py) already applied. The floating record of the graph takes its
sizes from the TYPEs of the machine, and a real of 12 bytes gets a method of its own. Edits, each old text exactly once in its file;
nothing is written unless all of them are found once:
  B01 graph_tool.lm2  the count is refused unless it is sizeof(float), sizeof(double), sizeof(ldouble) or the size of the decimal TYPE
                      (16 bytes on every machine: types.lm2:415, spelled decimal 16U 8U; written decimal is 16U too, types.lm2:354).
                      A decimal record is a floating one too (graph_tool.lm2 record: family 52, width is the bytes of its target),
                      so the three TYPE sizes alone would refuse it on i386, where ldouble is 12 bytes.
  B02 graph_tool.lm2  digits and real_name by the sizes: float real4, double real8, ldouble real12 on i386 and real16 on x86-64,
                      the decimal size real16 too; a count with no method (an ldouble of another size) is refused by the same refusal.
  B03 graph_tool.lm2  a comment: the padding of an i386 ldouble is 2 of its 12 bytes (Types arena_item_to_size_t held gives 10).
  B04 graph_put.lm2   put_type_b0_..._b11_name with real12, between the 8-byte and the 16-byte methods, written as real16 is written.

Usage: python3 -I -B apply_224b_float.py KERNEL_DIR  (the kernel/ folder of a copy of the base; the old texts are counted before any edit)
"""
import sys
from pathlib import Path

EDITS = [
    ("B01", "graph_tool.lm2",
     r"""            # a record of count bytes (4, 8 or 16): its bytes one by one, the least significant first, into a record of its TYPE; a real, or a record of an exact number
            floating:
                if: count != 4U && count != 8U && count != 16U
""",
     r"""            # a record of count bytes: the size of a float, a double or an ldouble of this machine (ldouble is 12 bytes on i386, 16 on x86-64), or the size
            # of the decimal TYPE (16 bytes on every machine); its bytes one by one, the least significant first, into a record of its TYPE; a real,
            # or a record of an exact number
            floating:
                decimal_bytes :size_t Types\item\bytes(Literal\arena_spelled\system(state\arena "decimal"))
                if: count != sizeof(float) && count != sizeof(double) && count != sizeof(ldouble) && count != decimal_bytes
"""),
    ("B02", "graph_tool.lm2",
     r"""                if: count = 4U
                    digits := "b0_b1_b2_b3"
                    real_name := "real4"
                if: count = 8U
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7"
                    real_name := "real8"
                if: count = 16U
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_b12_b13_b14_b15"
                    real_name := "real16"
""",
     r"""                if: count = sizeof(float)
                    digits := "b0_b1_b2_b3"
                    real_name := "real4"
                if: count = sizeof(double)
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7"
                    real_name := "real8"
                if: count = sizeof(ldouble) && sizeof(ldouble) = 12U
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11"
                    real_name := "real12"
                if: (count = sizeof(ldouble) && sizeof(ldouble) = 16U) || (count = decimal_bytes)
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_b12_b13_b14_b15"
                    real_name := "real16"
                # no method has this count (an ldouble of another size): it is refused as the others are
                if: digits = 0
                    state\refused := GraphTool\refusal\value
                    state\refused_at := (cast: (@KernelLmx) state\at)
                    return: 1
"""),
    ("B03", "graph_tool.lm2",
     r"""# the bytes past the significant ones are padding of no value (6 of the 16 of the x87 ldouble): they are written as
""",
     r"""# the bytes past the significant ones are padding of no value (6 of the 16 of the x87 ldouble, 2 of the 12 of i386): they are written as
"""),
    ("B04", "graph_put.lm2",
     r"""        put_type_b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_b12_b13_b14_b15_name:
""",
     r"""        put_type_b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_name:
            put :@GraphPutState
            type :size_t
            size_t: b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11
            name :@char
            return: int
            # a real of 12 bytes (the ldouble of i386, whose last two bytes are padding) given one by one, the least significant first, into a record that holds as many: the bytes of a real are all that a text of the language may not spell; named by the text
            real12:
                bytes :@char (cast: (@char) Memory\count_size\allocate(12U 1U))
                if: bytes = 0
                    put\failed := put\failed + 1
                    return: 1
                bytes[0] := (cast: (char) b0)
                bytes[1] := (cast: (char) b1)
                bytes[2] := (cast: (char) b2)
                bytes[3] := (cast: (char) b3)
                bytes[4] := (cast: (char) b4)
                bytes[5] := (cast: (char) b5)
                bytes[6] := (cast: (char) b6)
                bytes[7] := (cast: (char) b7)
                bytes[8] := (cast: (char) b8)
                bytes[9] := (cast: (char) b9)
                bytes[10] := (cast: (char) b10)
                bytes[11] := (cast: (char) b11)
                made :@byte Records\arena_description_source\write(put\arena GraphPut\arena_held_index\type(put\arena put\held type) bytes)
                Memory\address\free(bytes)
                return: GraphPut\put_object_text\cell(put (cast: (@) made) name)
            ---
        put_type_b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_b12_b13_b14_b15_name:
"""),
]


def main():
    if len(sys.argv) != 2:
        print("usage: apply_224b_float.py KERNEL_DIR (the kernel/ folder of a copy of the base)", file=sys.stderr)
        sys.exit(2)
    kernel = Path(sys.argv[1])
    texts = {}
    try:
        for row, name, old, new in EDITS:
            if name not in texts:
                texts[name] = (kernel / name).read_text(encoding="utf-8")
    except OSError as error:
        print(f"REFUSED: cannot read {error.filename}; nothing written", file=sys.stderr)
        sys.exit(2)
    # every old text is counted in the base before any edit is made
    for row, name, old, new in EDITS:
        count = texts[name].count(old)
        print(f"count {row} {name}: {count}")
        if count != 1:
            print(f"REFUSED {row} {name}: the old text occurs {count} times; nothing written", file=sys.stderr)
            sys.exit(2)
    for row, name, old, new in EDITS:
        texts[name] = texts[name].replace(old, new, 1)
        print(f"applied {row} to {name}")
    for name, text in texts.items():
        (kernel / name).write_text(text, encoding="utf-8")
    print(f"done: {len(EDITS)} edits over {len(texts)} files")


if __name__ == "__main__":
    main()

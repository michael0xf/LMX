#!/usr/bin/env python3
"""i386, 224, part B (floating records), by opus's decision (26 December): a record is written by its TYPE, not by a list of sizes.

The TYPE is the family the caller already computes (graph_tool.lm2 around line 1416, the families of the floating path):
  family 13 = float (sizeof(float)), family 14 and 41 = double (sizeof(double)), family 15 = ldouble (sizeof(ldouble): 12 on i386,
  16 on x86-64), family 52 and 53 = the written decimal (its carrier, 16 bytes on every machine; decimal keeps its own way).
The size follows the TYPE; a TYPE with no method for its size is refused as the others are (the words of GraphTool\\refusal\\value).
No list of permitted sizes and no decimal size in a list.

Edits (each old text exactly once; a marker guard makes a second run refuse; nothing is written on refusal):
  F1 graph_tool.lm2   the group state_index_count_size_t gets the formal family (between index and count)
  F2 graph_tool.lm2   the head of its floating method: the chooser by family, the size guard by sizeof of the TYPE
  F3 graph_tool.lm2   the caller passes family (the one call site, around line 1452)
  F4 graph_put.lm2    the group put_type_b0..b11_name with the method real12, between real8 and real16

Base: the kernel of 18faae8e54 with parts two and A (224a). Usage: python3 -B apply_224b_float_bytype.py KERNEL_DIR
"""
import sys
from pathlib import Path

GT = "graph_tool.lm2"
GP = "graph_put.lm2"
MARK = "floating(state index family width)"

F1_OLD = "        state_index_count_size_t:\n            state :@GraphToolState\n            index :int\n"
F1_NEW = "        state_index_count_size_t:\n            state :@GraphToolState\n            index :int\n            family :int\n"

HEAD_START = "            # a record of count bytes (4, 8 or 16): its bytes one by one, the least significant first, into a record of its TYPE; a real, or a record of an exact number\n"
HEAD_END = "                if: GraphTool\\state_apart\\taken(state -2) != 0\n"
HEAD_NEW = r'''            # a record of count bytes, its bytes one by one, the least significant first, into a record of its own TYPE: the TYPE chooses the
            # method and the size follows it: a float (family 13) by sizeof(float), a double (14 and 41) by sizeof(double), an ldouble (15) by its size
            # on this machine (12 on i386, 16 on x86-64), a written decimal (52 and 53) by its carrier of 16 bytes; a TYPE with no method for its size
            # is refused as the others are
            floating:
                text :@LowerText state\body
                digits :@char 0
                real_name :@char 0
                if: family = 13 && count = sizeof(float)
                    digits := "b0_b1_b2_b3"
                    real_name := "real4"
                if: (family = 14 || family = 41) && count = sizeof(double)
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7"
                    real_name := "real8"
                if: family = 15 && count = sizeof(ldouble) && sizeof(ldouble) = 12U
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11"
                    real_name := "real12"
                if: family = 15 && count = sizeof(ldouble) && sizeof(ldouble) = 16U
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_b12_b13_b14_b15"
                    real_name := "real16"
                if: (family = 52 || family = 53) && count = 16U
                    digits := "b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_b12_b13_b14_b15"
                    real_name := "real16"
                if: digits = 0
                    state\refused := GraphTool\refusal\value
                    state\refused_at := (cast: (@KernelLmx) state\at)
                    return: 1
'''

F3_OLD = r"GraphTool\state_index_count_size_t\floating(state index width)"
F3_NEW = r"GraphTool\state_index_count_size_t\floating(state index family width)"

REAL16_HEADER = "        put_type_b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_b12_b13_b14_b15_name:\n"
REAL12_GROUP = r'''        put_type_b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_name:
            put :@GraphPutState
            type :size_t
            size_t: b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11
            name :@char
            return: int
            # a real of 12 bytes (the ldouble of i386, whose last two bytes are padding of no value) given one by one, the least significant first,
            # into a record of its TYPE: the bytes of a real are all that a text of the language may not spell; named by the text of its digits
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
'''


def once(text, old, label):
    count = text.count(old)
    if count != 1:
        print(f"REFUSED {label}: the old text occurs {count} times; nothing written", file=sys.stderr)
        sys.exit(2)


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    kernel = Path(sys.argv[1])
    gt = (kernel / GT).read_text(encoding="utf-8")
    gp = (kernel / GP).read_text(encoding="utf-8")
    if MARK in gt:
        print("REFUSED float: the marker is already in graph_tool.lm2; nothing written", file=sys.stderr)
        sys.exit(2)

    once(gt, F1_OLD, "F1")
    gt = gt.replace(F1_OLD, F1_NEW, 1)

    s = gt.find(HEAD_START)
    if s < 0 or gt.count(HEAD_START) != 1:
        print("REFUSED F2: the head of the floating method is not found once; nothing written", file=sys.stderr)
        sys.exit(2)
    e = gt.find(HEAD_END, s)
    if e < 0:
        print("REFUSED F2: the end line of the head is not found after the start; nothing written", file=sys.stderr)
        sys.exit(2)
    gt = gt[:s] + HEAD_NEW + gt[e:]

    once(gt, F3_OLD, "F3")
    gt = gt.replace(F3_OLD, F3_NEW, 1)

    once(gp, REAL16_HEADER, "F4")
    gp = gp.replace(REAL16_HEADER, REAL12_GROUP + REAL16_HEADER, 1)

    (kernel / GT).write_text(gt, encoding="utf-8")
    (kernel / GP).write_text(gp, encoding="utf-8")
    print("applied F1, F2, F3 to graph_tool.lm2 and F4 to graph_put.lm2")


if __name__ == "__main__":
    main()

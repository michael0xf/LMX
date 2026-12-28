#!/usr/bin/env python3
# UNFINISHED, not for laying (stopped 28 December by the author's order «Останавливайте все немедленно»): the script applies and iterate_named gets past the
# declaration, but is still refused at `@` (the address form of such a local is not yet written).
# For 232 (opus, 28 December; the fifteen: iterate_named `lm_cx1 :lm_context`): a local that is a record of the unit by value. It takes as many places of locals
# as its bytes, zeroed, so `@x` is its address; its place has the record's marked TYPE, over which only the address is written (every other use of x refuses).
# usage: python3 -I apply_record_locals.py TREE   (over 230 or 231, before or after the other scripts of 232)
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")


def once(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), count, old)
    text = text.replace(old, new)


once("""                return: SljitArrays\\local\\emit(s n name node type_of_it)
            if: counted != 3U
                return: 15
""", """                return: SljitArrays\\local\\emit(s n name node type_of_it)
            if: counted = 2U && type_of_it = 0 && n[4] = 2U && s[203] != 0 && Printer\\arena_place\\field(arena parts + 1U) = Printer\\field\\atom
                of_record :int SljitRecords\\value\\declared(s n name (parts + 1U))
                if: of_record >= 0
                    return: of_record
            if: counted != 3U
                return: 15
""")
once("""    # the TYPE that stands for the record named word: of no kind, so nothing is read from it, and a pointer to it is a pointer
""", """    # a local that is a record of the unit by value: -1 where the name is none
    value:
        s :@@
        n :@size_t
        name :@KernelLmx
        typed :@@
        return: int
        declared:
            alignment :size_t 0U
            size :size_t SljitRecords\\size\\read(s typed @alignment)
            if: size = 0U
                return: 0 - 1
            words :size_t (size + 7U) / 8U
            if: n[0] + words > n[1] + n[12]
                return: SljitRefusal\\reason\\told(s n "more records than places of locals")
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            marked :@KernelLmx SljitRecords\\marked\\made(arena Names\\arena_slot\\lookup(arena typed))
            if: marked = 0
                return: 16
            k :size_t 0U
            while: k < words
                ((cast: (@@) s[3U]))[n[0]] := 0
                if: k = 0U
                    ((cast: (@@) s[3U]))[n[0]] := (cast: (@) name)
                ((cast: (@@) s[212U]))[n[0]] := 0
                ((cast: (@@) s[135U]))[n[0]] := (cast: (@) marked)
                c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_MEM1(c.SLJIT_SP), (cast: (long) n[11]) + 8L * (cast: (long) (n[0] - n[1])), c.SLJIT_IMM, 0)
                n[0] := n[0] + 1U
                k := k + 1U
            return: 0
    ---
    # the TYPE that stands for the record named word: of no kind, so nothing is read from it, and a pointer to it is a pointer
""")

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied record locals")

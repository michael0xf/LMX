#!/usr/bin/env python3
# Item 36, sys.translate: `real` (binary128) and `ldouble` of 16 bytes by value, the way of `decimal` (apply_decimal.py): held by their address, copied, handed to
# rows and unit methods; a sign, a conversion or a call of C by value of them refuses by words. usage: python3 -I apply_wide.py TREE (after apply_decimal.py)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


once('''            if: type = Literal\\arena_spelled\\system(arena "decimal")
                return: 14
''', '''            if: type = Literal\\arena_spelled\\system(arena "decimal") || type = Literal\\arena_spelled\\system(arena "real")
                return: 14
            if: type = Literal\\arena_spelled\\system(arena "ldouble") && Types\\item\\bytes(type) = 16U
                return: 14
''')
# after apply_bigint the list names bigint too
if s.count('uint32_t uint64_t bigint decimal") != 0') == 1:
    once('uint32_t uint64_t bigint decimal") != 0', 'uint32_t uint64_t bigint decimal real ldouble") != 0')
else:
    once('uint32_t uint64_t decimal") != 0', 'uint32_t uint64_t decimal real ldouble") != 0')
once('''                if: field = Printer\\field\\record && WalkText\\arena_slot_to_lmx\\recorded(arena slot) = decimal
                    return: 1
''', '''                if: field = Printer\\field\\record && SljitEmit\\kind\\held(WalkText\\arena_slot_to_lmx\\recorded(arena slot)) = 14
                    return: 1
''')
once('''                if: field = Printer\\field\\atom && name != 0 && Printer\\arena_name_word\\equals(arena name "decimal") != 0
                    return: 1
''', '''                if: field = Printer\\field\\atom && name != 0 && Walk\\lmx_text_to_int\\among(name "decimal real ldouble") != 0
                    return: 1
''')
once('''            decimal :@KernelLmx Literal\\arena_spelled\\system(arena "decimal")
''', '')

# a literal of a wide real (`2.0L`): its 16 bytes put into a place; the scan that reserves the places sees the literal too
once("""                    typed@ := real_type
                    return: SljitEmit\\real_record\\emit(s record real_type c.SLJIT_R0)
""", """                    typed@ := real_type
                    if: SljitEmit\\kind\\held(real_type) = 14
                        return: SljitBlocks\\literal\\wide(s n record)
                    return: SljitEmit\\real_record\\emit(s record real_type c.SLJIT_R0)
""")
once("""    # `x :c.T sys\\c\\zero(c.T)`""", """    literal:
        s :@@
        n :@size_t
        record :@byte
        return: int
        wide:
            if: SljitEmit\\lowered\\unit(s) = 0
                return: 15
            of_unit :@@ (cast: (@@) s[203])
            if: of_unit[15] = 0 || record = 0
                return: 15
            at :long SljitBlocks\\new\\offset(s n)
            if: at < 0L
                return: 15
            low :ulonglong Types\\byte_size_t_to_ulonglong\\read(record 8U)
            high :ulonglong Types\\byte_size_t_to_ulonglong\\read(record + 8 8U)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_MEM1(c.SLJIT_SP), at, c.SLJIT_IMM, (cast: (longlong) low))
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_MEM1(c.SLJIT_SP), at + 8L, c.SLJIT_IMM, (cast: (longlong) high))
            c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, at)
            return: 0
    ---
    # `x :c.T sys\\c\\zero(c.T)`""")
once("""                if: field = Printer\\field\\atom && name != 0 && Walk\\lmx_text_to_int\\among(name "decimal real ldouble") != 0
                    return: 1
""", """                if: field = Printer\\field\\atom && name != 0 && Walk\\lmx_text_to_int\\among(name "decimal real ldouble") != 0
                    return: 1
                if: field = Printer\\field\\literal && name != 0 && length(name) > 1U && ((cast: (@char) name\\storage))[length(name) - 1U] = 'L'
                    return: 1
""")

p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied wide")

#!/usr/bin/env python3
# Item 36, sys.translate: the comparisons of two long doubles (held by their address, apply_wide.py) are C's own, made by a function of C that the machine code
# calls (SLJIT has no long double; census: power_check, power_real). usage: python3 -I apply_ldcompare.py TREE (over the tree of 227, after apply_wide.py)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


once('''            waiting :int SljitEmit\\kind\\plain(other_type)
            if: held >= 6 || waiting >= 6
                return: 15''', '''            waiting :int SljitEmit\\kind\\plain(other_type)
            # two long doubles are compared by a function of C
            if: held = 14 && waiting = 14 && left_type = Literal\\arena_spelled\\system(arena "ldouble") && other_type = left_type
                sign :int 0 - 1
                if: code = Static\\operators\\equal
                    sign := 0
                if: code = Static\\operators\\not_equal
                    sign := 1
                if: code = Static\\operators\\less
                    sign := 2
                if: code = Static\\operators\\less_equal
                    sign := 3
                if: code = Static\\operators\\greater
                    sign := 4
                if: code = Static\\operators\\greater_equal
                    sign := 5
                if: sign >= 0
                    return: SljitLongDouble\\compare\\emit(s kept sign typed)
            if: held >= 6 || waiting >= 6
                return: 15''')

# the left operand of a comparison may be a long double held by its address
once('''            held :int SljitEmit\\kind\\plain(left_type)
            if: held = 0 || held >= 6
                return: 15
            typed@ := number_type''', '''            held :int SljitEmit\\kind\\plain(left_type)
            compared_wide :int 0
            if: held = 14 && operands = 2U && left_type = Literal\\arena_spelled\\system(arena "ldouble")
                compared_wide := (cast: (int) (code = Static\\operators\\equal || code = Static\\operators\\not_equal || code = Static\\operators\\less || code = Static\\operators\\less_equal || code = Static\\operators\\greater || code = Static\\operators\\greater_equal))
            if: held = 0 || (held >= 6 && compared_wide = 0)
                return: 15
            typed@ := number_type''')

# an integer given to a long double input of a method of the unit is turned by C, into a place of its own
old = '''                if: SljitEmit\\turn\\made(s value_type formal actual c.SLJIT_R0) != 0
                    return: SljitRefusal\\reason\\told(s n "an actual of this TYPE for its input")'''
assert s.count(old) == 2, s.count(old)
s = s.replace(old, '''                if: formal = Literal\\arena_spelled\\system(arena "ldouble") && SljitEmit\\kind\\held(formal) = 14 && (SljitEmit\\kind\\plain(value_type) = 1 || SljitEmit\\kind\\plain(value_type) = 2)
                    widened_as :int SljitLongDouble\\widen\\emit(s n value_type)
                    if: widened_as != 0
                        return: widened_as
                else:
                    if: SljitEmit\\turn\\made(s value_type formal actual c.SLJIT_R0) != 0
                        return: SljitRefusal\\reason\\told(s n "an actual of this TYPE for its input")''')

# a long double declared with a written value: its 16 bytes into a place of its own
once('''                    if: fields != 0 && fields\\family != Types\\arena_to_ref_lmx\\absent_size(arena)
                        return: SljitRefusal\\reason\\told(s n "a declared value of this TYPE")
                    if: SljitBlocks\\copy\\zeroed(s n) != 0
                        return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")''', '''                    if: fields != 0 && fields\\family != Types\\arena_to_ref_lmx\\absent_size(arena)
                        if: type != Literal\\arena_spelled\\system(arena "ldouble")
                            return: SljitRefusal\\reason\\told(s n "a declared value of this TYPE")
                        if: SljitBlocks\\literal\\wide(s n (cast: (@byte) slot@)) != 0
                            return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
                    else:
                        if: SljitBlocks\\copy\\zeroed(s n) != 0
                            return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")''')

once('''SljitStructures:
''', '''# long double, which SLJIT has not: its comparisons are C's
SljitLongDouble:
    import: @layout
    # sign 0 ==, 1 !=, 2 <, 3 <=, 4 >, 5 >=
    compared:
        left :@ldouble
        right :@ldouble
        sign :int
        return: int
        called:
            a :ldouble left[0]
            b :ldouble right[0]
            if: sign = 0
                return: (cast: (int) (a = b))
            if: sign = 1
                return: (cast: (int) (a != b))
            if: sign = 2
                return: (cast: (int) (a < b))
            if: sign = 3
                return: (cast: (int) (a <= b))
            if: sign = 4
                return: (cast: (int) (a > b))
            return: (cast: (int) (a >= b))
    ---
    extended:
        out :@ldouble
        value :longlong
        below :int
        return: int
        written:
            if: below != 0
                out[0] := (cast: (ldouble) (cast: (ulonglong) value))
            else:
                out[0] := (cast: (ldouble) value)
            return: 0
    ---
    widen:
        s :@@
        n :@size_t
        type :@KernelLmx
        return: int
        # the integer in R0 made a long double in a place of its own, whose address is left in R0
        emit:
            if: SljitEmit\\kind\\plain(type) = 1
                c.sljit_emit_op1(s[0], SljitEmit\\extend\\of(type), c.SLJIT_R0, 0, c.SLJIT_R0, 0)
            at :long SljitBlocks\\new\\offset(s n)
            if: at < 0L
                return: 15
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_R1, 0, c.SLJIT_R0, 0)
            c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, at)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV32, c.SLJIT_R2, 0, c.SLJIT_IMM, (cast: (longlong) SljitEmit\\kind\\without_sign(type)))
            shape :int c.SLJIT_ARG_RETURN(c.SLJIT_ARG_TYPE_32) | c.SLJIT_ARG_VALUE(c.SLJIT_ARG_TYPE_P 1) | c.SLJIT_ARG_VALUE(c.SLJIT_ARG_TYPE_W 2) | c.SLJIT_ARG_VALUE(c.SLJIT_ARG_TYPE_32 3)
            if: c.sljit_emit_icall(s[0], c.SLJIT_CALL, shape, c.SLJIT_IMM, (cast: (size_t) (cast: (@) @(SljitLongDouble\\extended\\written)))) != 0
                return: 16
            c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, at)
            return: 0
    ---
    compare:
        s :@@
        kept :long
        sign :int
        typed :@@KernelLmx
        return: int
        # the left address at SP + kept, the right in R0; the int of the comparison in R0
        emit:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_R1, 0, c.SLJIT_R0, 0)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_R0, 0, c.SLJIT_MEM1(c.SLJIT_SP), kept)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV32, c.SLJIT_R2, 0, c.SLJIT_IMM, (cast: (longlong) sign))
            shape :int c.SLJIT_ARG_RETURN(c.SLJIT_ARG_TYPE_32) | c.SLJIT_ARG_VALUE(c.SLJIT_ARG_TYPE_P 1) | c.SLJIT_ARG_VALUE(c.SLJIT_ARG_TYPE_P 2) | c.SLJIT_ARG_VALUE(c.SLJIT_ARG_TYPE_32 3)
            if: c.sljit_emit_icall(s[0], c.SLJIT_CALL, shape, c.SLJIT_IMM, (cast: (size_t) (cast: (@) @(SljitLongDouble\\compared\\called)))) != 0
                return: 16
            if: typed != 0
                typed@ := Literal\\arena_spelled\\system(arena "int")
            return: 0

SljitStructures:
''')
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied ldcompare")

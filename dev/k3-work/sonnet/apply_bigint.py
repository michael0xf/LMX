#!/usr/bin/env python3
# Item 36, sys.translate: `bigint` by value (census: bigint_divide, bigint_power). A bigint value is a reference to an immutable Array (kernel/types.lm2), so it is a
# pointer-wide value copied as it is (kind 15); every operation on it is a call of the number library, which the walk writes. A sign, a test or a turn into
# another TYPE refuses by words. usage: python3 -I apply_bigint.py TREE (after apply_decimal.py)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


once('''            if: type = Literal\\arena_spelled\\system(arena "decimal")''', '''            if: type = Literal\\arena_spelled\\system(arena "bigint")
                return: 15
            if: type = Literal\\arena_spelled\\system(arena "decimal")''')
once('''            if: found >= 9 && found != 14
                return: 1''', '''            if: found >= 9 && found != 14 && found != 15
                return: 1''')
once('if: held = 6 || held = 7 || ((held = 13 || held = 14) && n[4] != 2U)', 'if: held = 6 || held = 7 || ((held = 13 || held = 14 || held = 15) && n[4] != 2U)')
once('''            if: kind >= 9 && kind != 14
                return: SljitEmit\\move\\of(kind) | c.SLJIT_32''', '''            if: kind >= 9 && kind != 14 && kind != 15
                return: SljitEmit\\move\\of(kind) | c.SLJIT_32''')
once('if: kind = 1 || kind = 4 || (kind >= 9 && kind != 14)', 'if: kind = 1 || kind = 4 || (kind >= 9 && kind != 14 && kind != 15)')
once('''            if: kind >= 9 && kind != 14
                return: Literal\\arena_spelled\\system(arena "int")''', '''            if: kind >= 9 && kind != 14 && kind != 15
                return: Literal\\arena_spelled\\system(arena "int")''')
once('uint32_t uint64_t decimal', 'uint32_t uint64_t bigint decimal')
once('''            if: SljitEmit\\kind\\held(from) = 14 || SljitEmit\\kind\\held(to) = 14''', '''            if: SljitEmit\\kind\\held(from) = 14 || SljitEmit\\kind\\held(to) = 14 || SljitEmit\\kind\\held(from) = 15 || SljitEmit\\kind\\held(to) = 15''')
once('if: formal = 0 || held = 0 || (held >= 6 && held != 14', 'if: formal = 0 || held = 0 || (held >= 6 && held != 14 && held != 15')
once('if: tested != 0 || SljitEmit\\kind\\held(check) = 0 || SljitEmit\\kind\\held(check) = 14\n', 'if: tested != 0 || SljitEmit\\kind\\held(check) = 0 || SljitEmit\\kind\\held(check) >= 14\n')
once('if: SljitEmit\\kind\\held(type) = 0 || SljitEmit\\kind\\held(type) = 14\n', 'if: SljitEmit\\kind\\held(type) = 0 || SljitEmit\\kind\\held(type) >= 14\n')
once('if: SljitEmit\\kind\\held(condition) = 0 || SljitEmit\\kind\\held(condition) = 14\n', 'if: SljitEmit\\kind\\held(condition) = 0 || SljitEmit\\kind\\held(condition) >= 14\n')

p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied bigint")

#!/usr/bin/env python3
# For 232 (opus, 28 December; item 36, the emitter's own numbers): 32 places of values of 16 bytes, a C value of more than 512 bytes, and 128 words of actuals
# of calls that leave the unit. Each grows as the slots of the operands do: a method (a unit) that needs more is written again with twice as many, and then they
# stand at the end of the frame; inside the old numbers the code is written byte for byte as before. n[14] says which of the three were short (bits 1, 2, 4).
# usage: python3 -I apply_values.py TREE (over 230 or 231 with the words; after apply_state.py and apply_depths.py)
import pathlib
import re
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")


def once(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), count, old)
    text = text.replace(old, new)


def either(*forms):
    # the form of release 230, or the one with the words of the bound (231): exactly one of them stands
    found = [(old, new) for old, new in forms if text.count(old) == 1]
    assert len(found) == 1, [(text.count(old), old) for old, new in forms]
    once(*found[0])


# the flag of the slots is now one bit of three
flags = text.count("n[14] := 1U\n")
assert flags >= 9, flags
text = text.replace("n[14] := 1U\n", "n[14] := n[14] | 1U\n")

# places of values of 16 bytes
either(("""            if: n[10] >= 32U
                return: 0L - 1L
            at :long 2048L + 16L * (cast: (long) n[10])
""", """            if: n[10] >= n[17]
                n[14] := n[14] | 2U
                return: 0L - 1L
            at :long (cast: (long) n[18]) + 16L * (cast: (long) n[10])
"""), ("""            if: n[10] >= 32U
                SljitRefusal\\reason\\told(s n "more than 32 values held by their address in a method, 16 bytes each")
                return: 0L - 1L
            at :long 2048L + 16L * (cast: (long) n[10])
""", """            if: n[10] >= n[17]
                n[14] := n[14] | 2U
                return: 0L - 1L
            at :long (cast: (long) n[18]) + 16L * (cast: (long) n[10])
"""))
placed = """            if: size = 0U
                return: -1
            cells :size_t (size + 15U) / 16U
            if: n[10] + cells > n[17]
                n[14] := n[14] | 2U
                return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
            at :long (cast: (long) n[18]) + 16L * (cast: (long) n[10])
"""
either(("""            if: size = 0U || size > 512U
                return: -1
            cells :size_t (size + 15U) / 16U
            if: n[10] + cells > 32U
                return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
            at :long 2048L + 16L * (cast: (long) n[10])
""", placed), ("""            if: size = 0U || size > 512U
                if: size > 512U
                    SljitRefusal\\reason\\told(s n "a C value of more than 512 bytes")
                return: -1
            cells :size_t (size + 15U) / 16U
            if: n[10] + cells > 32U
                return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
            at :long 2048L + 16L * (cast: (long) n[10])
""", placed))

# the words of the actuals of calls that leave the unit
once("""            if: base + need > 128U
                return: SljitRefusal\\reason\\told(s n "a call out with more inputs than places")
""", """            if: base + need > n[19]
                n[14] := n[14] | 4U
                return: SljitRefusal\\reason\\told(s n "a call out with more inputs than places")
""")
once("""            if: base + need > 128U
                return: SljitRefusal\\reason\\told(s n "a call of C with more actuals than places")
""", """            if: base + need > n[19]
                n[14] := n[14] | 4U
                return: SljitRefusal\\reason\\told(s n "a call of C with more actuals than places")
""")
text, moved = re.subn(r"768 \+ 8 \* \(cast: \(long\) \(base", "(cast: (long) n[20]) + 8 * (cast: (long) (base", text)
assert moved >= 10, moved
# an argument of a formatted call stands in the same words (its place is base + given)
once("""c.SLJIT_MEM1(c.SLJIT_SP), 768 + 8 * (cast: (long) place), c.SLJIT_R0, 0)
""", """c.SLJIT_MEM1(c.SLJIT_SP), (cast: (long) n[20]) + 8 * (cast: (long) place), c.SLJIT_R0, 0)
""")

# the frame: the places past the old numbers stand at its end
once("""            if: room + 256 + extra + further + operands > c.SLJIT_MAX_LOCAL_SIZE
""", """            n[18] := 2048U
            values_more :int 0
            if: n[17] > 32U
                n[18] := (cast: (size_t) (room + 256 + extra + further + operands))
                values_more := (cast: (int) (16U * n[17]))
            n[20] := 768U
            outgoing_more :int 0
            if: n[19] > 128U
                n[20] := (cast: (size_t) (room + 256 + extra + further + operands + values_more))
                outgoing_more := (cast: (int) (8U * n[19]))
            if: room + 256 + extra + further + operands + values_more + outgoing_more > c.SLJIT_MAX_LOCAL_SIZE
""")
once("""            if: c.sljit_emit_enter(compiler, 0, types, scratches, given_in, room + 256 + extra + further + operands) != 0
""", """            if: c.sljit_emit_enter(compiler, 0, types, scratches, given_in, room + 256 + extra + further + operands + values_more + outgoing_more) != 0
""")
once("allocate(20U sizeof(size_t))", "allocate(22U sizeof(size_t))", text.count("allocate(20U sizeof(size_t))"))
if "SljitState:" in text:
    once("""            n[16] := 64U
            return: n
""", """            n[16] := 64U
            n[17] := 32U
            n[18] := 2048U
            n[19] := 128U
            n[20] := 768U
            return: n
""")

# one method: twice as many of those that were short
once("""                slots :size_t 32U
                again :int 1
""", """                slots :size_t 32U
                values :size_t 32U
                words :size_t 128U
                again :int 1
""")
once("""                    n[13] := slots
                    n[14] := 0U
                    s[2] := 0
""", """                    n[13] := slots
                    n[17] := values
                    n[19] := words
                    n[14] := 0U
                    s[2] := 0
""")
once("""                        if: written != 0 && n[14] != 0U && slots < 65536U
                            slots := slots * 2U
                            again := 1
""", """                        if: written != 0 && n[14] != 0U && slots <= 32768U && values <= 32768U && words <= 65536U
                            if: (n[14] & 1U) != 0U
                                slots := slots * 2U
                            if: (n[14] & 2U) != 0U
                                values := values * 2U
                            if: (n[14] & 4U) != 0U
                                words := words * 2U
                            again := 1
""")

# a unit: the three capacities go together
once("""            # 32 slots of waiting operands at first; a unit that needs more is written again with twice as many, its refusal rows from the start
            slots :size_t 32U
            before :size_t 0U
""", """            # 32 slots of waiting operands, 32 places of values and 128 words of actuals at first; a unit that needs more of one is written again with twice as
            # many of it, its refusal rows from the start
            caps :[3]size_t
            caps[0] := 32U
            caps[1] := 32U
            caps[2] := 128U
            before :size_t 0U
""")
once("""                code := SljitUnit\\compile_attempt\\made(lowered path fault said slots @more)
                if: more != 0
                    if: code != 0 || slots >= 65536U
                        more := 0
                    else:
                        slots := slots * 2U
""", """                code := SljitUnit\\compile_attempt\\made(lowered path fault said @caps[0] @more)
                if: more != 0
                    if: code != 0 || caps[0] > 32768U || caps[1] > 32768U || caps[2] > 65536U
                        more := 0
                    else:
                        if: (more & 1) != 0
                            caps[0] := caps[0] * 2U
                        if: (more & 2) != 0
                            caps[1] := caps[1] * 2U
                        if: (more & 4) != 0
                            caps[2] := caps[2] * 2U
""")
once("""        slots :size_t
        more :@int
""", """        caps :@size_t
        more :@int
""")
once("""                n[13] := slots
                n[14] := 0U
                unit[0] := (cast: (@) hook)
""", """                n[13] := caps[0]
                n[17] := caps[1]
                n[19] := caps[2]
                n[14] := 0U
                unit[0] := (cast: (@) hook)
""")

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied values: %d flags, %d outgoing offsets" % (flags, moved))

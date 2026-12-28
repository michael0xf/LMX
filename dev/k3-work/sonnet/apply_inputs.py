#!/usr/bin/env python3
# For 232 (opus, 28 December; item 36, the emitter's own numbers, the last of them): the inputs of a method. The book sets no number of them; the emitter refused
# at 32 (31 before a result held by its address), its two readers wrote into arrays of 32, the fnptr marks were 132 and the inputs stood in 256 bytes of the
# frame. Now the arrays are as many as the group has cells (kept on s, freed with it), and a method of more than 32 inputs has them at the end of its frame.
# Up to 32 the code is written byte for byte as before. The guarded ABI keeps four.
# usage: python3 -I apply_inputs.py TREE   (after apply_state.py, apply_depths.py and apply_values.py; with or without the words of 231)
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


# memory kept on the state: arrays whose size is known only where they are read, freed with the state (s[207] the chain)
once("""            s[71U] := (cast: (@) breaks)
            return: s
""", """            s[71U] := (cast: (@) breaks)
            s[207U] := 0
            s[344U] := 0
            return: s
""")
once("""            if: s != 0
                Memory\\address\\free((cast: (@@) s[71U]))
""", """            if: s != 0
                block :@@ (cast: (@@) s[207U])
                while: block != 0
                    next :@@ (cast: (@@) block[0])
                    Memory\\address\\free(block)
                    block := next
                Memory\\address\\free((cast: (@@) s[71U]))
""")
once("""    place:
        s :@@
        at :size_t
        return: @KernelLmx
        type:
""", """    kept:
        s :@@
        count :size_t
        return: @@
        cells:
            # count cells and one more, zeroed; the cell before them links the arrays kept
            block :@@ (cast: (@@) Memory\\count_size\\allocate(count + 2U sizeof(@KernelLmx)))
            if: block = 0
                return: 0
            at :size_t 0U
            while: at < count + 2U
                block[at] := 0
                at := at + 1U
            block[0] := s[207U]
            s[207U] := (cast: (@) block)
            return: block + 1
    ---
    place:
        s :@@
        at :size_t
        return: @KernelLmx
        type:
""")

# the two readers refuse no number of inputs
once("""                    if: count@ >= 32U || (n[4] = 1U && count@ >= 4U) || SljitEmit\\admitted\\kind(n formal) = 0
""", """                    if: (n[4] = 1U && count@ >= 4U) || SljitEmit\\admitted\\kind(n formal) = 0
""")
once(""" || SljitEmit\\admitted\\kind(n formal) = 0 || count@ >= 32U
""", """ || SljitEmit\\admitted\\kind(n formal) = 0
""")

# their arrays are as long as the group they read
once("""            types :[32]@
            names :[32]@
            count :size_t 0U
            result_type :@KernelLmx SljitEmit\\signature\\read(n (cast: (@KernelLmx) groups[to]) """, """            bounded :@KernelLmx (cast: (@KernelLmx) groups[to])
            types :@@ SljitState\\kept\\cells(s length(bounded))
            names :@@ SljitState\\kept\\cells(s length(bounded))
            if: types = 0 || names = 0
                return: 16
            count :size_t 0U
            result_type :@KernelLmx SljitEmit\\signature\\read(n (cast: (@KernelLmx) groups[to]) """)
once("""            types :[32]@
            names :[32]@
            count :size_t 0U
            result_type :@KernelLmx SljitEmit\\signature\\read(n group """, """            types :@@ SljitState\\kept\\cells(s length(group))
            names :@@ SljitState\\kept\\cells(s length(group))
            if: types = 0 || names = 0
                return: 16
            count :size_t 0U
            result_type :@KernelLmx SljitEmit\\signature\\read(n group """)
once("""            types :[32]@
            count :size_t 0U
            result_type :@KernelLmx 0
            if: SljitUnit\\stated\\read(n declared """, """            types :@@ SljitState\\kept\\cells(s length(declared))
            if: types = 0
                return: 16
            count :size_t 0U
            result_type :@KernelLmx 0
            if: SljitUnit\\stated\\read(n declared """)
once("""                    types :[32]@
                    count :size_t 0U
""", """                    types :@@ SljitState\\kept\\cells(s length(declared))
                    if: types = 0
                        return: 0
                    count :size_t 0U
""")
assert ":[32]@" not in text

# the tables of places hold every input, the hidden one and the locals
once("""            # the formals are 32 at the most, and one hidden input stands among them
            places :size_t n[12] + 36U
""", """            # every formal is a cell of the group, and one hidden input may stand after them
            places :size_t n[12] + length(group) + 4U
""")
either(("""                if: n[4] != 2U || count >= 31U
                    return: 15
""", """                if: n[4] != 2U
                    return: 15
"""), ("""                if: count >= 31U
                    return: SljitRefusal\\reason\\told(s n "a result held by its address with 31 or more inputs before it")
""", ""))
if '"a method of 32 or more inputs"' in text:
    once("""                # the reader gives 0 at 32 inputs or more (count is what it read): the words are said here, where s and n are in scope
                if: count >= 32U
                    return: SljitRefusal\\reason\\told(s n "a method of 32 or more inputs")
""", "")
once("""                if: inputs >= 31
                    return: SljitRefusal\\reason\\told(s n "a call with more inputs than places")
""", "")

# the fnptr marks: one for each input
once("""            i :size_t 0U
            while: i < 132U
                s[344U + i] := 0
                i := i + 1U
            if: group = 0 || lowered = 0
                return: 0
""", """            s[344U] := 0
            if: group = 0 || lowered = 0
                return: 0
            marks :@@ SljitState\\kept\\cells(s length(group))
            if: marks = 0
                return: 16
            s[344U] := (cast: (@) marks)
""")
once("""            while: at < length(group) && count < 132U
                field :int Printer\\arena_place\\field(arena cells + at)
""", """            while: at < length(group)
                field :int Printer\\arena_place\\field(arena cells + at)
""")
once("""                            s[344U + count] := (cast: (@) word)
""", """                            marks[count] := (cast: (@) word)
""")
once("""!= (cast: (@KernelLmx) s[344U + (cast: (size_t) which)])
""", """!= (cast: (@KernelLmx) ((cast: (@@) s[344U]))[(cast: (size_t) which)])
""")
once("""                if: through >= 0 && through < 132 && s[344U + (cast: (size_t) through)] != 0
""", """                if: through >= 0 && s[344U] != 0 && (cast: (size_t) through) < n[1] && ((cast: (@@) s[344U]))[(cast: (size_t) through)] != 0
""")

# the places of the inputs in the frame: n[21]; past 32 of them, at its end
once("""                held_at :long 768 + 8 * (cast: (long) place)
                if: s[203] != 0
                    held_at := 1792 + 8 * (cast: (long) place)
""", """                held_at :long (cast: (long) n[21]) + 8 * (cast: (long) place)
""", 2)
once("""                            at_offset := 768 + 8 * (cast: (long) index)
                            if: s[203] != 0
                                at_offset := 1792 + 8 * (cast: (long) index)
""", """                            at_offset := (cast: (long) n[21]) + 8 * (cast: (long) index)
""")
once("""            if: room + 256 + extra + further + operands + values_more + outgoing_more > c.SLJIT_MAX_LOCAL_SIZE
""", """            n[21] := (cast: (size_t) room)
            inputs_more :int 0
            if: inputs > 32
                n[21] := (cast: (size_t) (room + 256 + extra + further + operands + values_more + outgoing_more))
                inputs_more := 8 * inputs
            if: room + 256 + extra + further + operands + values_more + outgoing_more + inputs_more > c.SLJIT_MAX_LOCAL_SIZE
""")
once("""given_in, room + 256 + extra + further + operands + values_more + outgoing_more) != 0
""", """given_in, room + 256 + extra + further + operands + values_more + outgoing_more + inputs_more) != 0
""")
text, spilled = re.subn(r"\(cast: \(long\) \(room \+ 8 \* k\)\)", "(cast: (long) n[21]) + 8L * (cast: (long) k)", text)
assert spilled == 2, spilled

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied inputs")

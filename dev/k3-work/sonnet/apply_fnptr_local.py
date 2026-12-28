#!/usr/bin/env python3
# For 232 (opus, 28 December; the fifteen: callback): a local of a TYPE the unit declares by `fnptr:`, and a cast to it, are a pointer in C, as such an input
# already is.
# A call through such a local goes the road of a call through such an input: the marks of fnptr names are as many as the places, a local writes its own,
# and a block's end takes back the marks of its places.
# usage: python3 -I apply_fnptr_local.py TREE   (over 230 or 231, after apply_inputs.py)
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")
old = """            type_of_it :@KernelLmx SljitEmit\\written_type\\read(parts + 1)
            if: SljitEmit\\kind\\held(type_of_it) = 7
                return: SljitArrays\\local\\emit(s n name node type_of_it)
"""
new = """            type_of_it :@KernelLmx SljitEmit\\written_type\\read(parts + 1)
            # a TYPE the unit declares by `fnptr:` is a pointer in C
            if: type_of_it = 0 && s[203] != 0 && Printer\\arena_place\\field(arena parts + 1U) = Printer\\field\\atom && SljitRecords\\function\\declared((cast: (@KernelLmx) (cast: (@@) s[203])[1]) Names\\arena_slot\\lookup(arena parts + 1U)) != 0
                type_of_it := Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void"))
            if: SljitEmit\\kind\\held(type_of_it) = 7
                return: SljitArrays\\local\\emit(s n name node type_of_it)
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)
old = """                wanted :@KernelLmx SljitEmit\\written_type\\read(written_type)
                if: SljitEmit\\admitted\\kind(n wanted) = 0
"""
new = """                wanted :@KernelLmx SljitEmit\\written_type\\read(written_type)
                if: wanted = 0 && s[203] != 0 && Printer\\arena_place\\field(arena written_type) = Printer\\field\\atom && SljitRecords\\function\\declared((cast: (@KernelLmx) (cast: (@@) s[203])[1]) Names\\arena_slot\\lookup(arena written_type)) != 0
                    wanted := Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void"))
                if: SljitEmit\\admitted\\kind(n wanted) = 0
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)


def once(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), count, old)
    text = text.replace(old, new)


# the marks are as many as the places
once("""        lowered :@KernelLmx
        return: int
        written:
            s[344U] := 0
""", """        lowered :@KernelLmx
        places :size_t
        return: int
        written:
            s[344U] := 0
""")
once("""            marks :@@ SljitState\\kept\\cells(s length(group))
""", """            marks :@@ SljitState\\kept\\cells(s places)
""")
once("""            SljitIndirect\\marked\\written(s group lowered_of)
""", """            SljitIndirect\\marked\\written(s group lowered_of (n[12] + length(group) + 4U))
""")
# a local of a `fnptr:` TYPE writes its mark
once("""            SljitEmit\\place\\store(s n here c.SLJIT_R0)
            n[0] := n[0] + 1U
""", """            SljitEmit\\place\\store(s n here c.SLJIT_R0)
            if: s[344U] != 0 && s[203] != 0 && Printer\\arena_place\\field(arena parts + 1U) = Printer\\field\\atom
                of_fnptr :@KernelLmx Names\\arena_slot\\lookup(arena parts + 1U)
                if: SljitRecords\\function\\declared((cast: (@KernelLmx) (cast: (@@) s[203])[1]) of_fnptr) != 0
                    ((cast: (@@) s[344U]))[n[0]] := (cast: (@) of_fnptr)
            n[0] := n[0] + 1U
""")
once("""                if: through >= 0 && s[344U] != 0 && (cast: (size_t) through) < n[1] && ((cast: (@@) s[344U]))[(cast: (size_t) through)] != 0
""", """                if: through >= 0 && s[344U] != 0 && ((cast: (@@) s[344U]))[(cast: (size_t) through)] != 0
""")
# the places of a block that ends are free: their marks go with them
once("""            n[0] := scope_kept
            return: 0
""", """            if: s[344U] != 0
                freed :size_t scope_kept
                while: freed < n[0]
                    ((cast: (@@) s[344U]))[freed] := 0
                    freed += 1U
            n[0] := scope_kept
            return: 0
""")

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied fnptr local")

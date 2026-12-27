#!/usr/bin/env python3
# Item 36, sys.translate: a local declared without a value (census: mail, iterate_named): a scalar or a pointer starts at 0 (C leaves it anything), a record that
# the unit declares (`lm_cx1 :lm_context`) is a zeroed block in the frame of which only `@x` is taken, as a value of a TYPE of C is (apply_ctypes.py).
# usage: python3 -I apply_record.py TREE (over the tree of 227)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


once('''            if: SljitEmit\\kind\\held(type_of_it) = 7
                return: SljitArrays\\local\\emit(s n name node type_of_it)
            if: counted != 3U
                return: 15''', '''            if: SljitEmit\\kind\\held(type_of_it) = 7
                return: SljitArrays\\local\\emit(s n name node type_of_it)
            if: counted = 2U && n[4] = 2U
                return: SljitUnset\\local\\declared(s n name (parts + 1U) type_of_it)
            if: counted != 3U
                return: 15''')

# the places of a record's block are those of the values of 16 bytes: a unit that declares a record has them
once('''                if: field = Printer\\field\\frame && name != 0 && Printer\\arena_name_word\\equals(arena name "zero") != 0
                    return: 1''', '''                if: field = Printer\\field\\frame && name != 0 && Printer\\arena_name_word\\equals(arena name "zero") != 0
                    return: 1
                if: field = Printer\\field\\frame && name != 0 && Printer\\arena_name_word\\equals(arena name "struct") != 0
                    return: 1''')

once('''SljitStructures:
''', '''# a local declared without a value
SljitUnset:
    import: @layout
    local:
        s :@@
        n :@size_t
        name :@KernelLmx
        typed :@@
        type :@KernelLmx
        return: int
        declared:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            here :int (cast: (int) n[0])
            if: type != 0
                held :int SljitEmit\\kind\\plain(type)
                if: held < 1 || held = 6 || held = 7 || held >= 14 || SljitEmit\\admitted\\kind(n type) = 0
                    return: 15
                s[3U + n[0]] := (cast: (@) name)
                s[212U + n[0]] := 0
                s[135U + n[0]] := (cast: (@) type)
                n[0] := n[0] + 1U
                c.sljit_emit_op1(s[0], SljitEmit\\move\\of(held), c.SLJIT_R0, 0, c.SLJIT_IMM, 0)
                return: SljitEmit\\place\\store(s n here c.SLJIT_R0)
            word :@KernelLmx Names\\arena_slot\\lookup(arena typed)
            if: word = 0 || s[203] = 0 || Printer\\arena_place\\field(arena typed) != Printer\\field\\atom || ((cast: (@@) s[203]))[15] = 0
                return: 15
            alignment :size_t 0U
            size :size_t SljitRecords\\size\\read(s typed @alignment)
            if: size = 0U || size > 512U
                return: 15
            cells :size_t (size + 15U) / 16U
            if: n[10] + cells > 32U
                return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
            at :long 2048L + 16L * (cast: (long) n[10])
            n[10] := n[10] + cells
            cleared :size_t 0U
            while: cleared < cells * 2U
                c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_MEM1(c.SLJIT_SP), at + 8L * (cast: (long) cleared), c.SLJIT_IMM, 0)
                cleared := cleared + 1U
            spelled :@LowerText LowerOut\\to_ref_text\\new()
            if: spelled = 0 || LowerOut\\text_char_to_int\\put(spelled '@') != 0 || LowerOut\\text_lmx_to_int\\add(spelled word) != 0
                return: 16
            pointed :@KernelLmx Names\\arena_bytes_count\\intern(arena spelled\\bytes spelled\\used)
            LowerOut\\text_to_int\\release(spelled)
            if: pointed = 0
                return: 16
            s[3U + n[0]] := (cast: (@) name)
            s[135U + n[0]] := (cast: (@) Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void")))
            s[212U + n[0]] := (cast: (@) pointed)
            n[0] := n[0] + 1U
            c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, at)
            return: SljitEmit\\place\\store(s n here c.SLJIT_R0)

SljitStructures:
''')
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied record")

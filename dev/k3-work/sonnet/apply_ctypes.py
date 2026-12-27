#!/usr/bin/env python3
# Item 36, sys.translate: a local that is a value of a TYPE of C (`set :c.decContext sys\c\zero(c.decContext)`), over apply_decimal (27 December). Its size is the
# row `c.T sizeof` that the walk writes into the product's table of calls of C for `sys.c\zero` and `sizeof` (the interpreter reads it so: NativeRows c_sized),
# so the kernel does not change. The value lives in the frame and only `@x` takes it: the key of a call of C spells `@x` as `@c.T`, as the product's key does.
# Reading it as a value, a store into it, and a field of it are refused by words. usage: python3 -I apply_ctypes.py TREE (after apply_decimal.py)
import sys, pathlib, re

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


def after(anchor, added):
    once(anchor, anchor + added)


def before(anchor, added):
    once(anchor, added + anchor)


# a mark per local: the spelling `@c.T` of a value of C, 0 for every other one
assert s.count('allocate(212U sizeof(@KernelLmx))') == 2
s = s.replace('allocate(212U sizeof(@KernelLmx))', 'allocate(344U sizeof(@KernelLmx))')
s, registered = re.subn(r'^( +)(s\[3U \+ n\[0\]\] := \(cast: \(@\) name\)\n)', r'\1\2\1s[212U + n[0]] := 0\n', s, flags=re.M)
assert registered == 5, registered
after('''            n[1] := count
''', '''            marked :size_t 0U
            while: marked < 132U
                s[212U + marked] := 0
                marked := marked + 1U
''')

# the declaration
before('''                if: SljitEmit\\admitted\\kind(n type_of_it) = 0
                    return: SljitRefusal\\reason\\told(s n "a local of this TYPE")
            written :int SljitValues\\transfer\\emit(''', '''                of_c :int SljitBlocks\\c_value\\declared(s n name (parts + 1U) (parts + value_at) type_of_it)
                if: of_c >= 0
                    return: of_c
''')

# only `@x` takes it
once('''                typed@ := (cast: (@KernelLmx) s[135U + (cast: (size_t) stood)])
                category :int SljitEmit\\kind\\held(typed@)''', '''                if: s[212U + (cast: (size_t) stood)] != 0
                    return: SljitRefusal\\reason\\told(s n "a value of a TYPE of C read as it is (only its address is taken)")
                typed@ := (cast: (@KernelLmx) s[135U + (cast: (size_t) stood)])
                category :int SljitEmit\\kind\\held(typed@)''')
before('''                        sort :int SljitEmit\\kind\\held(stood_at)
''', '''                        if: s[212U + (cast: (size_t) index)] != 0
                            SljitEmit\\place\\load(s n index c.SLJIT_R0)
                            typed@ := Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void"))
                            return: 0
''')
once('''                target := SljitEmit\\scope\\found(s n Names\\arena_slot\\lookup(arena left))
                if: target < 0
                    return: 15
                place_type''', '''                target := SljitEmit\\scope\\found(s n Names\\arena_slot\\lookup(arena left))
                if: target < 0
                    return: 15
                if: s[212U + (cast: (size_t) target)] != 0
                    return: SljitRefusal\\reason\\told(s n "a store into a value of a TYPE of C")
                place_type''')
once('''                index :int SljitEmit\\scope\\found(s n name)
                if: index < 0
                    return: 0
                return: (cast: (@KernelLmx) s[135U + (cast: (size_t) index)])''', '''                index :int SljitEmit\\scope\\found(s n name)
                if: index < 0 || s[212U + (cast: (size_t) index)] != 0
                    return: 0
                return: (cast: (@KernelLmx) s[135U + (cast: (size_t) index)])''')

# the key of a call of C: `@x` of such a value is `@c.T`
after('''                        c_pointer := SljitBlocks\\spelled_c\\pointer(arena SljitForeign\\cell\\bare(to_cell))
''', '''                if: Printer\\arena_place\\field(arena inner) = Printer\\field\\frame && inner_name != 0 && Printer\\arena_name_word\\equals(arena inner_name "@") != 0
                    @@: of_cell := 0, none := 0
                    if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) inner@) @of_cell @none) = 1U
                        of_name :@@ SljitForeign\\cell\\bare(of_cell)
                        if: Printer\\arena_place\\field(arena of_name) = Printer\\field\\atom
                            of_index :int SljitEmit\\scope\\found(s n Names\\arena_slot\\lookup(arena of_name))
                            if: of_index >= 0 && s[212U + (cast: (size_t) of_index)] != 0
                                c_pointer := (cast: (@KernelLmx) s[212U + (cast: (size_t) of_index)])
''')

# the places, and whether a unit needs them
once('''                if: field = Printer\\field\\atom && name != 0 && Printer\\arena_name_word\\equals(arena name "decimal") != 0
                    return: 1
''', '''                if: field = Printer\\field\\atom && name != 0 && Printer\\arena_name_word\\equals(arena name "decimal") != 0
                    return: 1
                if: field = Printer\\field\\frame && name != 0 && Printer\\arena_name_word\\equals(arena name "zero") != 0
                    return: 1
''')
before('''    # whether any place or result of the graph of a unit is a decimal
''', '''    # `x :c.T sys\\c\\zero(c.T)`: -1 where the declaration is no such value, else the status of writing it
    c_value:
        s :@@
        n :@size_t
        name :@KernelLmx
        typed :@@
        value :@@
        type :@KernelLmx
        return: int
        declared:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            if: type != 0 || n[4] != 2U || Printer\\arena_place\\field(arena typed) != Printer\\field\\atom
                return: -1
            word :@KernelLmx Names\\arena_slot\\lookup(arena typed)
            if: word = 0 || length(word) < 3U || Memory\\left_right_count\\compare((cast: (@char) word\\storage) "c." 2U) != 0
                return: -1
            of_value :@KernelLmx Names\\arena_slot\\lookup(arena value)
            if: of_value = 0 || Printer\\arena_place\\field(arena value) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena of_value "\\\\") = 0
                return: -1
            path :@KernelLmx (cast: (@KernelLmx) value@)
            if: length(path) != 3U
                return: -1
            steps :@@ (cast: (@@) path\\storage)
            first :@KernelLmx Names\\arena_slot\\lookup(arena steps)
            last :@KernelLmx Names\\arena_slot\\lookup(arena steps + 2U)
            if: first = 0 || last = 0 || Printer\\arena_name_word\\equals(arena first "sys") = 0 || Printer\\arena_name_word\\equals(arena last "zero") = 0
                return: -1
            text :@char Tool\\word\\text(word)
            if: text = 0
                return: 16
            size :size_t NativeRows\\state_word_to_size_t\\c_sized(0 text)
            Memory\\address\\free(text)
            if: size = 0U || size > 512U
                return: -1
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
            here :int (cast: (int) n[0])
            s[3U + n[0]] := (cast: (@) name)
            s[135U + n[0]] := (cast: (@) Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void")))
            s[212U + n[0]] := (cast: (@) pointed)
            n[0] := n[0] + 1U
            c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, at)
            return: SljitEmit\\place\\store(s n here c.SLJIT_R0)
    ---
''')

p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied ctypes")

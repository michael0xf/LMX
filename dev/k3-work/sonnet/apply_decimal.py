#!/usr/bin/env python3
# Item 36, sys.translate: `decimal` by value in machine code (opus, 27 December): a local, a copy, a store, inputs and results of the unit's methods and of rows,
# a result handed on to a call, `@x`. A value of kind 14 is 16 bytes held by their address: an expression of it gives the address, a place for it stands in the
# frame, and every copy is made where C copies the value. A unit method that gives one takes a hidden last input, where the result goes. Every form that does not
# know kind 14 refuses by words. usage: python3 -I apply_decimal.py TREE
import sys, pathlib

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


# the kind
before('''            if: type = Literal\\arena_spelled\\system(arena "float") && sizeof(float) = 4U''', '''            # `decimal`: 16 bytes held by their address, a kind of its own
            if: type = Literal\\arena_spelled\\system(arena "decimal")
                return: 14
''')
once('''            if: found >= 9
                return: 1
            return: found
''', '''            if: found >= 9 && found != 14
                return: 1
            return: found
''')
once('''            if: held = 6 || held = 7 || (held = 13 && n[4] != 2U)
                return: 0
''', '''            if: held = 6 || held = 7 || ((held = 13 || held = 14) && n[4] != 2U)
                return: 0
''')
once('''            if: kind >= 9
                return: SljitEmit\\move\\of(kind) | c.SLJIT_32
''', '''            if: kind >= 9 && kind != 14
                return: SljitEmit\\move\\of(kind) | c.SLJIT_32
''')
once('''            if: kind = 1 || kind = 4 || kind >= 9
                return: c.SLJIT_ARG_TYPE_32
''', '''            if: kind = 1 || kind = 4 || (kind >= 9 && kind != 14)
                return: c.SLJIT_ARG_TYPE_32
''')
once('''            if: kind >= 9
                return: Literal\\arena_spelled\\system(arena "int")
''', '''            if: kind >= 9 && kind != 14
                return: Literal\\arena_spelled\\system(arena "int")
''')
once('uint32_t uint64_t") != 0', 'uint32_t uint64_t decimal") != 0')
once('''        made:
            if: from != to && SljitEmit\\kind\\held(to) = 13
''', '''        made:
            # a value held by its address is turned into nothing but itself
            if: SljitEmit\\kind\\held(from) = 14 || SljitEmit\\kind\\held(to) = 14
                if: from = to
                    return: 0
                return: 15
            if: from != to && SljitEmit\\kind\\held(to) = 13
''')

# the value is its address: nothing is loaded from it
once('''                typed@ := element
                c.sljit_emit_op1(s[0], SljitEmit\\move\\of(loadKind), c.SLJIT_R0, 0, c.SLJIT_MEM1(c.SLJIT_R0), 0)
                return: 0
''', '''                typed@ := element
                if: loadKind != 14
                    c.sljit_emit_op1(s[0], SljitEmit\\move\\of(loadKind), c.SLJIT_R0, 0, c.SLJIT_MEM1(c.SLJIT_R0), 0)
                return: 0
''')
# an element of 16 bytes: its address, the step of its size
once('''            if: sized = 11 || sized = 12
                shift := 1
''', '''            if: sized = 11 || sized = 12
                shift := 1
            if: sized = 14
                shift := 4
''')
after('''                        sort :int SljitEmit\\kind\\held(stood_at)
                        if: sort = 0 || (sort >= 6 && sort <= 8)
                            return: 15
''', '''                        # `@` of a value held by its address is that address
                        if: sort = 14
                            SljitEmit\\place\\load(s n index c.SLJIT_R0)
                            typed@ := Types\\arena_item\\pointer(arena stood_at)
                            if: typed@ = 0
                                return: 15
                            return: 0
''')

# no condition is a decimal
once('if: tested != 0 || SljitEmit\\kind\\held(check) = 0\n', 'if: tested != 0 || SljitEmit\\kind\\held(check) = 0 || SljitEmit\\kind\\held(check) = 14\n')
once('''            if: SljitEmit\\kind\\held(type) = 0
                return: 15
            op :int c.SLJIT_EQUAL
''', '''            if: SljitEmit\\kind\\held(type) = 0 || SljitEmit\\kind\\held(type) = 14
                return: 15
            op :int c.SLJIT_EQUAL
''')
once('''                if: SljitEmit\\kind\\held(condition) = 0
                    return: 15
                missed :@''', '''                if: SljitEmit\\kind\\held(condition) = 0 || SljitEmit\\kind\\held(condition) = 14
                    return: 15
                missed :@''')

# a local without a value of its own: a place, zero until it is given
after('''                told :@KernelLmx L1Graph\\declaration_type\\record(arena slot)
                fields :@KernelTypeFields 0
                if: told != 0
                    fields := (cast: (@KernelTypeFields) told\\storage)
''', '''                if: sized = 14
                    if: fields != 0 && fields\\family != Types\\arena_to_ref_lmx\\absent_size(arena)
                        return: SljitRefusal\\reason\\told(s n "a declared value of this TYPE")
                    if: SljitBlocks\\copy\\zeroed(s n) != 0
                        return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
                    s[3U + n[0]] := (cast: (@) name)
                    s[135U + n[0]] := (cast: (@) type)
                    n[0] := n[0] + 1U
                    return: SljitEmit\\place\\store(s n here c.SLJIT_R0)
''')
# a local with a value: its own copy
after('''            written :int SljitValues\\transfer\\emit(s n node (parts + value_at) type_of_it 0)
            if: written != 0
                return: written
''', '''            if: SljitEmit\\kind\\held(type_of_it) = 14 && SljitBlocks\\copy\\value(s n) != 0
                return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
''')
# return: copied to where the caller gave
after('''                valued :int SljitValues\\transfer\\emit(s n node first result 0)
                if: valued != 0
                    return: valued
''', '''                # a value held by its address is copied to where the caller gave, its hidden last input
                if: category = 14
                    SljitEmit\\place\\load(s n (cast: (int) (n[1] - 1U)) c.SLJIT_R1)
                    SljitBlocks\\into\\bytes(s c.SLJIT_R1 c.SLJIT_R0)
                    c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_R0, 0, c.SLJIT_R1, 0)
''')
# a store: the bytes are copied
after('''            matched :int SljitEmit\\turn\\made(s value_type place_type right c.SLJIT_R0)
            if: matched != 0
                return: SljitRefusal\\reason\\told(s n "a conversion between these TYPEs")
''', '''            if: SljitEmit\\kind\\held(place_type) = 14
                if: target >= 0
                    SljitEmit\\place\\load(s n target c.SLJIT_R1)
                else:
                    c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_R1, 0, c.SLJIT_MEM1(c.SLJIT_SP), 0)
                SljitBlocks\\into\\bytes(s c.SLJIT_R1 c.SLJIT_R0)
                c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_R0, 0, c.SLJIT_R1, 0)
                return: 0
''')

# the method: a result held by its address is a hidden last input
after('''            result_type :@KernelLmx SljitEmit\\signature\\read(n group (cast: (@@) (s + 135U)) (cast: (@@) (s + 3U)) @count)
            if: result_type = 0
                return: 15
''', '''            # a result held by its address goes where the caller gives: a hidden last input, an address, which no name finds
            n[10] := 0U
            if: SljitEmit\\kind\\held(result_type) = 14
                if: n[4] != 2U || count >= 31U
                    return: 15
                s[135U + count] := (cast: (@) Literal\\arena_spelled\\system(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) "size_t"))
                s[3U + count] := 0
                count := count + 1U
''')
once('real_at_entry :int (cast: (int) (SljitEmit\\kind\\held(result_type) = 4 || SljitEmit\\kind\\held(result_type) = 5))',
     'real_at_entry :int (cast: (int) (SljitEmit\\kind\\held(result_type) = 4 || SljitEmit\\kind\\held(result_type) = 5 || SljitEmit\\kind\\held(result_type) = 14))')
once('if: entry_kind = 4 || entry_kind = 5\n', 'if: entry_kind = 4 || entry_kind = 5 || entry_kind = 14\n')
once('''            if: c.sljit_emit_enter(compiler, 0, types, scratches, given_in, room + 256) != 0
''', '''            # the places of values held by their address, after the frame of a unit that has any
            extra :int 0
            if: SljitEmit\\lowered\\unit(s) != 0
                of_unit :@@ (cast: (@@) s[203])
                if: of_unit[15] != 0
                    extra := 512
            if: c.sljit_emit_enter(compiler, 0, types, scratches, given_in, room + 256 + extra) != 0
''')
before('''            written :int SljitEmit\\block\\written(s n body 0U)
            if: written != 0
                return: written
            # a body that runs to its end gives 0''', '''            # an input held by its address is the method's own copy, as C passes a value
            passed_in :size_t 0U
            while: passed_in < n[1]
                if: SljitEmit\\kind\\held((cast: (@KernelLmx) s[135U + passed_in])) = 14
                    SljitEmit\\place\\load(s n (cast: (int) passed_in) c.SLJIT_R0)
                    if: SljitBlocks\\copy\\value(s n) != 0
                        return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
                    SljitEmit\\place\\store(s n (cast: (int) passed_in) c.SLJIT_R0)
                passed_in := passed_in + 1U
''')

# a call of a method of the unit
once('''            if: given != inputs
                return: 15
            arguments :int 0
''', '''            if: given != inputs
                return: 15
            answered :long 0L - 1L
            if: SljitEmit\\kind\\held(result_type) = 14
                if: inputs >= 31 || depth + inputs + 1 >= 32
                    return: SljitRefusal\\reason\\told(s n "a call with more inputs than places")
                answered := SljitBlocks\\new\\offset(s n)
                if: answered < 0L
                    return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
                c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, answered)
                c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_MEM1(c.SLJIT_SP), (cast: (long) (depth + inputs)) * 8, c.SLJIT_R0, 0)
                types[inputs] := (cast: (@) Literal\\arena_spelled\\system(arena "size_t"))
                inputs := inputs + 1
            arguments :int 0
''')
once('''            unit[3] := (cast: (@) (calls + 1U))
            # a call written as a statement asks for no TYPE
''', '''            unit[3] := (cast: (@) (calls + 1U))
            if: answered >= 0L
                c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, answered)
            # a call written as a statement asks for no TYPE
''')

# a call of a row: the value's address is the address of the actual, and the result goes into a place
once('''                c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, 768 + 8 * (cast: (long) (base + k)))
                c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_MEM1(c.SLJIT_SP), 768 + 8 * (cast: (long) (base + count)) + (cast: (long) (sizeof(@) * k)), c.SLJIT_R0, 0)
                k := k + 1U
            answer :long 768 + 8 * (cast: (long) (base + 2U * count))
''', '''                c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, 768 + 8 * (cast: (long) (base + k)))
                if: SljitEmit\\kind\\held((cast: (@KernelLmx) types[k])) = 14
                    c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_R0, 0, c.SLJIT_MEM1(c.SLJIT_SP), 768 + 8 * (cast: (long) (base + k)))
                c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_MEM1(c.SLJIT_SP), 768 + 8 * (cast: (long) (base + count)) + (cast: (long) (sizeof(@) * k)), c.SLJIT_R0, 0)
                k := k + 1U
            answer :long 768 + 8 * (cast: (long) (base + 2U * count))
            held_answer :long 0L - 1L
            if: result_type != 0 && SljitEmit\\kind\\held(result_type) = 14
                held_answer := SljitBlocks\\new\\offset(s n)
                if: held_answer < 0L
                    return: SljitRefusal\\reason\\told(s n "more values of 16 bytes than places")
''')
once('''            c.sljit_get_local_base(s[0], c.SLJIT_R2, 0, answer)
            c.sljit_get_local_base(s[0], c.SLJIT_R3, 0, answer + 8)
            helper :@SljitUnit\\Out''', '''            if: held_answer >= 0L
                c.sljit_get_local_base(s[0], c.SLJIT_R2, 0, held_answer)
            else:
                c.sljit_get_local_base(s[0], c.SLJIT_R2, 0, answer)
            c.sljit_get_local_base(s[0], c.SLJIT_R3, 0, answer + 8)
            helper :@SljitUnit\\Out''')
loaded = '''            if: result_type != 0
                c.sljit_emit_op1(s[0], SljitEmit\\move\\of(SljitEmit\\kind\\held(result_type)), c.SLJIT_R0, 0, c.SLJIT_MEM1(c.SLJIT_SP), answer)
            unit[9] := (cast: (@) base)
'''
# the first of the two is the call of a row; the second, the call of C, gives no value of this kind
assert s.count(loaded) == 2 and s.index("SljitUnit\\out\\called)") < s.index(loaded)
s = s.replace(loaded, '''            if: held_answer >= 0L
                c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, held_answer)
            else:
                if: result_type != 0
                    c.sljit_emit_op1(s[0], SljitEmit\\move\\of(SljitEmit\\kind\\held(result_type)), c.SLJIT_R0, 0, c.SLJIT_MEM1(c.SLJIT_SP), answer)
            unit[9] := (cast: (@) base)
''', 1)
once('if: formal = 0 || held = 0 || held >= 6 || SljitEmit\\admitted\\kind(n formal) = 0',
     'if: formal = 0 || held = 0 || (held >= 6 && held != 14) || SljitEmit\\admitted\\kind(n formal) = 0')

# a pointer to a TYPE of C is spelled in the key of a call of C as written, as the product's key is (walk state_type_text_to_int_class: `@c.…` kept)
once('''                value_type :@KernelLmx 0
                status :int SljitEmit\\expression\\written(s n actual (depth + 1) @value_type)
                if: status != 0
                    return: status
                class_type :@KernelLmx SljitForeign\\type_class\\promoted(value_type)
                if: class_type = 0 || SljitForeign\\type_text\\spelled(class_type key) != 0
''', '''                c_pointer :@KernelLmx 0
                if: Printer\\arena_place\\field(arena inner) = Printer\\field\\frame && inner_name != 0 && Printer\\arena_name_word\\equals(arena inner_name "cast") != 0
                    @@: to_cell := 0, from_cell := 0
                    if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) inner@) @to_cell @from_cell) = 2U
                        c_pointer := SljitBlocks\\spelled_c\\pointer(arena SljitForeign\\cell\\bare(to_cell))
                value_type :@KernelLmx 0
                status :int SljitEmit\\expression\\written(s n actual (depth + 1) @value_type)
                if: status != 0
                    return: status
                class_type :@KernelLmx SljitForeign\\type_class\\promoted(value_type)
                if: class_type = 0 || (c_pointer = 0 && SljitForeign\\type_text\\spelled(class_type key) != 0) || (c_pointer != 0 && LowerOut\\text_lmx_to_int\\add(key c_pointer) != 0)
''')

# C takes no value of this kind, and gives none
before('''                if: SljitEmit\\kind\\held(class_type) != 3 && SljitEmit\\turn\\made(s value_type class_type actual c.SLJIT_R0) != 0''', '''                if: SljitEmit\\kind\\held(value_type) = 14
                    return: SljitRefusal\\reason\\told(s n "a value of 16 bytes handed to C by value")
''')
once('if: sized = 0 || (sized >= 6 && sized <= 8) || SljitForeign\\type_text\\spelled(result_type key) != 0',
     'if: sized = 0 || (sized >= 6 && sized <= 8) || sized = 14 || SljitForeign\\type_text\\spelled(result_type key) != 0')

# the unit: whether any place of it is of this kind; a counter of places per method
once('unit :@@ (cast: (@@) Memory\\count_size\\allocate(15U sizeof(@)))', 'unit :@@ (cast: (@@) Memory\\count_size\\allocate(16U sizeof(@)))')
after('''                unit[14] := (cast: (@) 256U)
''', '''                unit[15] := (cast: (@) (cast: (size_t) SljitBlocks\\in\\graph(lowered 0)))
''')
assert s.count('allocate(10U sizeof(size_t))') == 2
s = s.replace('allocate(10U sizeof(size_t))', 'allocate(12U sizeof(size_t))')

after('end: SljitEmit\n', '''
# VALUES HELD BY THEIR ADDRESS (`decimal`, kind 14): 16 bytes each, their places in the frame after its 2048 bytes, counted in n[10], 32 at the most
SljitBlocks:
    import: @layout
    new:
        s :@@
        n :@size_t
        return: long
        offset:
            if: n[10] >= 32U
                return: 0L - 1L
            at :long 2048L + 16L * (cast: (long) n[10])
            n[10] := n[10] + 1U
            return: at
    ---
    into:
        s :@@
        int: to from
        return: int
        bytes:
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_R2, 0, c.SLJIT_MEM1(from), 0)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_MEM1(to), 0, c.SLJIT_R2, 0)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_R2, 0, c.SLJIT_MEM1(from), 8)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_MEM1(to), 8, c.SLJIT_R2, 0)
            return: 0
    ---
    # a new place: of the value R0 gives the address of, or zero; R0 is its address. 1 where no place is left
    copy:
        s :@@
        n :@size_t
        return: int
        value:
            at :long SljitBlocks\\new\\offset(s n)
            if: at < 0L
                return: 1
            c.sljit_get_local_base(s[0], c.SLJIT_R1, 0, at)
            SljitBlocks\\into\\bytes(s c.SLJIT_R1 c.SLJIT_R0)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_R0, 0, c.SLJIT_R1, 0)
            return: 0
        zeroed:
            at :long SljitBlocks\\new\\offset(s n)
            if: at < 0L
                return: 1
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_MEM1(c.SLJIT_SP), at, c.SLJIT_IMM, 0)
            c.sljit_emit_op1(s[0], c.SLJIT_MOV, c.SLJIT_MEM1(c.SLJIT_SP), at + 8L, c.SLJIT_IMM, 0)
            c.sljit_get_local_base(s[0], c.SLJIT_R0, 0, at)
            return: 0
    ---
    # `@c.T` as a cast writes it: one atom, or `@` over the atom `c.T`; 0 for any other TYPE
    spelled_c:
        arena :@KernelArena
        cell :@@
        return: @KernelLmx
        pointer:
            name :@KernelLmx Names\\arena_slot\\lookup(arena cell)
            if: name = 0 || length(name) = 0U
                return: 0
            chars :@char (cast: (@char) name\\storage)
            if: Printer\\arena_place\\field(arena cell) != Printer\\field\\frame
                if: length(name) > 3U && Memory\\left_right_count\\compare(chars "@c." 3U) = 0
                    return: name
                return: 0
            stars :size_t 0U
            while: stars < length(name) && chars[stars] = '@'
                stars := stars + 1U
            @@: under := 0, spare := 0
            if: stars = 0U || stars != length(name) || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) cell@) @under @spare) != 1U
                return: 0
            word :@KernelLmx Names\\arena_slot\\lookup(arena under)
            if: word = 0 || length(word) < 3U || Memory\\left_right_count\\compare((cast: (@char) word\\storage) "c." 2U) != 0
                return: 0
            spelled :@LowerText LowerOut\\to_ref_text\\new()
            if: spelled = 0 || LowerOut\\text_lmx_to_int\\add(spelled name) != 0 || LowerOut\\text_lmx_to_int\\add(spelled word) != 0
                return: 0
            made :@KernelLmx Names\\arena_bytes_count\\intern(arena spelled\\bytes spelled\\used)
            LowerOut\\text_to_int\\release(spelled)
            return: made
    ---
    # whether any place or result of the graph of a unit is a decimal
    in:
        node :@KernelLmx
        depth :int
        return: int
        graph:
            if: node = 0 || depth >= 64
                return: 0
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            decimal :@KernelLmx Literal\\arena_spelled\\system(arena "decimal")
            cells :@@ (cast: (@@) node\\storage)
            at :size_t 0U
            while: at < length(node)
                slot :@@ (cells + at)
                at := at + 1U
                if: SljitEmit\\cell_of\\floating(slot) = 0
                    continue
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\record && WalkText\\arena_slot_to_lmx\\recorded(arena slot) = decimal
                    return: 1
                if: field = Printer\\field\\atom && name != 0 && Printer\\arena_name_word\\equals(arena name "decimal") != 0
                    return: 1
                if: (field = Printer\\field\\frame || field = Printer\\field\\group || field = Printer\\field\\declaration) && slot@ != 0
                    if: SljitBlocks\\in\\graph((cast: (@KernelLmx) slot@) depth + 1) != 0
                        return: 1
            return: 0
''')

p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied decimal")

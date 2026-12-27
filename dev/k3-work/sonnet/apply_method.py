#!/usr/bin/env python3
# Item 36, sys.translate (census: mail_admit_takes): the address of a method of the unit (`@(…)`), and a call through an input of a TYPE the unit declares by
# `fnptr:` (`admit(arena payload model @answer)`), by C's own convention. usage: python3 -I apply_method.py TREE (over the tree of 227, after apply_alias.py)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


# the state holds, beside each input, the name of its `fnptr:` TYPE (s[344+i])
s = s.replace("Memory\\count_size\\allocate(344U sizeof(@KernelLmx))", "Memory\\count_size\\allocate(476U sizeof(@KernelLmx))")
assert s.count("Memory\\count_size\\allocate(476U sizeof(@KernelLmx))") >= 1
once('''            result_type :@KernelLmx SljitEmit\\signature\\read(n group (cast: (@@) (s + 135U)) (cast: (@@) (s + 3U)) @count lowered_of)''', '''            result_type :@KernelLmx SljitEmit\\signature\\read(n group (cast: (@@) (s + 135U)) (cast: (@@) (s + 3U)) @count lowered_of)
            SljitIndirect\\marked\\written(s group lowered_of)''')

# `@` of a method of the unit
once('''                        index :int SljitEmit\\scope\\found(s n Names\\arena_slot\\lookup(arena pointed_at))
                        if: index < 0
                            return: 15
                        stood_at''', '''                        index :int SljitEmit\\scope\\found(s n Names\\arena_slot\\lookup(arena pointed_at))
                        if: index < 0
                            return: SljitIndirect\\method\\written(s n Names\\arena_slot\\lookup(arena pointed_at) typed)
                        stood_at''')

# a call through an input of a `fnptr:` TYPE
once('''            if: c.strncmp(word "l_" 2U) != 0
                return: 0 - 1
            unit :@@ (cast: (@@) s[203])''', '''            if: c.strncmp(word "l_" 2U) != 0
                through :int SljitEmit\\scope\\found(s n name)
                if: through >= 0 && through < 132 && s[344U + (cast: (size_t) through)] != 0
                    return: SljitIndirect\\through\\emit(s n slot through depth typed)
                return: 0 - 1
            unit :@@ (cast: (@@) s[203])''')

once('''SljitStructures:
''', '''# the address of a method of the unit, and a call through a pointer to a function
SljitIndirect:
    import: @layout
    # beside each input of the method group whose TYPE the unit declares by `fnptr:`, that name; 0 beside every other place
    marked:
        s :@@
        group :@KernelLmx
        lowered :@KernelLmx
        return: int
        written:
            i :size_t 0U
            while: i < 132U
                s[344U + i] := 0
                i := i + 1U
            if: group = 0 || lowered = 0
                return: 0
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            cells :@@ (cast: (@@) group\\storage)
            at :size_t 0U
            count :size_t 0U
            while: at < length(group) && count < 132U
                field :int Printer\\arena_place\\field(arena cells + at)
                if: field = Printer\\field\\record
                    count := count + 1U
                if: field = Printer\\field\\declaration
                    node :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                    if: node != 0 && (length(node) = 2U || length(node) = 3U)
                        typed :@@ (cast: (@@) node\\storage) + 1U
                        word :@KernelLmx Names\\arena_slot\\lookup(arena typed)
                        if: Printer\\arena_place\\field(arena typed) = Printer\\field\\atom && SljitRecords\\function\\declared(lowered word) != 0
                            s[344U + count] := (cast: (@) word)
                        count := count + 1U
                at := at + 1U
            return: 0
    ---
    method:
        s :@@
        n :@size_t
        name :@KernelLmx
        typed :@@KernelLmx
        return: int
        # the address of the code of the unit's method, in R0: the method is queued as a call queues it, and the label of its code is set with the calls
        written:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            if: s[203] = 0 || name = 0
                return: 15
            unit :@@ (cast: (@@) s[203])
            to :int SljitUnit\\queue\\index(unit name)
            if: to < 0
                return: 15
            groups :@@ (cast: (@@) unit[5])
            types :[32]@
            names :[32]@
            count :size_t 0U
            result_type :@KernelLmx SljitEmit\\signature\\read(n (cast: (@KernelLmx) groups[to]) (cast: (@@) @types[0]) (cast: (@@) @names[0]) @count (cast: (@KernelLmx) unit[1]))
            if: result_type = 0 || count > 4U || SljitEmit\\kind\\held(result_type) = 14
                return: SljitRefusal\\reason\\told(s n "the address of a method that C does not call as the unit does")
            k :size_t 0U
            while: k < count
                if: SljitEmit\\kind\\held((cast: (@KernelLmx) types[k])) = 14
                    return: SljitRefusal\\reason\\told(s n "the address of a method that C does not call as the unit does")
                k := k + 1U
            calls :size_t (cast: (size_t) unit[3])
            if: calls >= (cast: (size_t) unit[14]) && SljitUnit\\room\\calls(unit) != 0
                return: 16
            later :@ c.sljit_emit_op_addr(s[0], c.SLJIT_MOV_ADDR, c.SLJIT_R0, 0)
            if: later = 0
                return: 16
            jumps :@@ (cast: (@@) unit[7])
            targets :@@ (cast: (@@) unit[8])
            jumps[calls] := later
            targets[calls] := (cast: (@) (cast: (size_t) to))
            unit[3] := (cast: (@) (calls + 1U))
            typed@ := Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void"))
            return: 0
    ---
    through:
        s :@@
        n :@size_t
        slot :@@
        which :int
        depth :int
        typed :@@KernelLmx
        return: int
        # a call through the input `which`: at most four actuals, each in its place of the operands, then the function's address beside them
        emit:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            unit :@@ (cast: (@@) s[203])
            lowered :@KernelLmx (cast: (@KernelLmx) unit[1])
            result_type :@KernelLmx 0
            cells :@@ (cast: (@@) lowered\\storage)
            at :size_t 0U
            while: at < length(lowered) && result_type = 0
                line :@@ (cells + at)
                at := at + 1U
                head :@KernelLmx Names\\arena_slot\\lookup(arena line)
                if: head = 0 || Printer\\arena_place\\field(arena line) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena head "fnptr") = 0
                    continue
                block :@KernelLmx (cast: (@KernelLmx) line@)
                if: length(block) = 0U || Names\\arena_slot\\lookup(arena (cast: (@@) block\\storage)) != (cast: (@KernelLmx) s[344U + (cast: (size_t) which)])
                    continue
                result_type := SljitEmit\\written_type\\read((cast: (@@) block\\storage) + length(block) - 1U)
            if: result_type = 0 || (SljitEmit\\kind\\held(result_type) != 1 && SljitEmit\\kind\\held(result_type) != 2 && SljitEmit\\kind\\held(result_type) != 3)
                return: SljitRefusal\\reason\\told(s n "a call through a pointer to a function whose result has this TYPE")
            node :@KernelLmx (cast: (@KernelLmx) slot@)
            actuals :@@ (cast: (@@) node\\storage)
            count :int 0
            kinds :[4]int
            at := 0U
            while: at < length(node)
                if: SljitEmit\\cell_of\\floating(actuals + at) != 0
                    if: count >= 4 || depth + count + 1 >= 32
                        return: SljitRefusal\\reason\\told(s n "a call through a pointer to a function with more than four actuals")
                    value_type :@KernelLmx 0
                    status :int SljitEmit\\expression\\written(s n actuals + at (depth + count + 1) @value_type)
                    if: status != 0
                        return: status
                    kind :int SljitEmit\\kind\\plain(value_type)
                    if: kind != 1 && kind != 2 && kind != 3
                        return: SljitRefusal\\reason\\told(s n "a call through a pointer to a function with an actual of this TYPE")
                    kinds[count] := kind
                    c.sljit_emit_op1(s[0], SljitEmit\\move\\of(kind), c.SLJIT_MEM1(c.SLJIT_SP), (cast: (long) (depth + count)) * 8, c.SLJIT_R0, 0)
                    count := count + 1
                at := at + 1U
            function_type :@KernelLmx 0
            loaded :int SljitEmit\\place\\load(s n which c.SLJIT_R0)
            if: loaded != 0
                return: loaded
            kept :long (cast: (long) (depth + count)) * 8
            c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_MEM1(c.SLJIT_SP), kept, c.SLJIT_R0, 0)
            registers :[4]int
            registers[0] := c.SLJIT_R0
            registers[1] := c.SLJIT_R1
            registers[2] := c.SLJIT_R2
            registers[3] := c.SLJIT_R3
            shape :int c.SLJIT_ARG_RETURN(SljitEmit\\passed\\code(SljitEmit\\kind\\plain(result_type)))
            k :int 0
            while: k < count
                c.sljit_emit_op1(s[0], SljitEmit\\move\\of(kinds[k]), registers[k], 0, c.SLJIT_MEM1(c.SLJIT_SP), (cast: (long) (depth + k)) * 8)
                shape := shape | c.SLJIT_ARG_VALUE(SljitEmit\\passed\\code(kinds[k]) (k + 1))
                k := k + 1
            if: c.sljit_emit_icall(s[0], c.SLJIT_CALL, shape, c.SLJIT_MEM1(c.SLJIT_SP), kept) != 0
                return: 16
            if: typed != 0
                typed@ := result_type
            return: 0

SljitStructures:
''')
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied method")

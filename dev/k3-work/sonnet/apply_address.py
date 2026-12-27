#!/usr/bin/env python3
# KEPT, NOT LAID (opus, 27 December): see SYS-TRANSLATE-REST.md; it is worth laying only with a program of its own callback that is right with it.
# Item 36, sys.translate, the first cause of the rest (27 December): `Calls\arena_graph_body\put(arena graph @(method))`. The input's TYPE is a named TYPE of a pointer
# to a function (`Calls_Body`), and what is handed is the address of a method of the unit: SLJIT code is a C function of its own inputs, and its address is set
# when the unit is generated, as the targets of the unit's calls are. A method whose inputs C does not pass as the unit does (more than four, or a value held by
# its address) has no address here. usage: python3 -I apply_address.py TREE (after apply_decimal.py and apply_ctypes.py)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


# a pointer to a function is handed to a compiled method as a pointer
once('if: formal = 0 || held = 0 || (held >= 6 && held != 14) || SljitEmit\\admitted\\kind(n formal) = 0',
     'if: formal = 0 || held = 0 || (held >= 6 && held != 14 && held != 8) || (held != 8 && SljitMethodAddress\\function\\behind(formal) = 0 && SljitEmit\\admitted\\kind(n formal) = 0)')

# `@` of a method of the unit
once('''                        index :int SljitEmit\\scope\\found(s n Names\\arena_slot\\lookup(arena pointed_at))
                        if: index < 0
                            return: 15
                        stood_at''', '''                        index :int SljitEmit\\scope\\found(s n Names\\arena_slot\\lookup(arena pointed_at))
                        if: index < 0
                            return: SljitMethodAddress\\method\\written(s n Names\\arena_slot\\lookup(arena pointed_at) typed)
                        stood_at''')

once('end: SljitEmit\n', '''end: SljitEmit

# THE ADDRESS OF A METHOD OF THE UNIT, into R0: the method is queued as a call queues it, and the label of its code is set with the calls' targets
SljitMethodAddress:
    import: @layout
    # whether a function stands behind the pointers of type: a pointer to a function is a pointer value like any other
    function:
        type :@KernelLmx
        return: int
        behind:
            at :@KernelLmx type
            deep :int 0
            while: at != 0 && deep < 8 && SljitEmit\\kind\\held(at) = 3
                fields :@KernelTypeFields (cast: (@KernelTypeFields) at\\storage)
                at := (cast: (@KernelLmx) (fields\\target)@)
                deep := deep + 1
            return: (cast: (int) (deep > 0 && at != 0 && SljitEmit\\kind\\held(at) = 8))
    ---
    method:
        s :@@
        n :@size_t
        name :@KernelLmx
        typed :@@KernelLmx
        return: int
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
            result_type :@KernelLmx SljitEmit\\signature\\read(n (cast: (@KernelLmx) groups[to]) (cast: (@@) @types[0]) (cast: (@@) @names[0]) @count)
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
''')

# a TYPE of a pointer to a function that the unit declares by `fnptr:` (`body :Calls_Body`) is a pointer value; the reader of a prototype is told the unit
once("""        result :@@KernelLmx
        return: int
        read:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            cells :@@ (cast: (@@) declared\\storage)""", """        result :@@KernelLmx
        lowered :@KernelLmx
        return: int
        read:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            cells :@@ (cast: (@@) declared\\storage)""")
once("""                        formal := SljitEmit\\written_type\\read((cast: (@@) node\\storage) + 1U)
                held :int SljitEmit\\kind\\plain(formal)""", """                        formal := SljitEmit\\written_type\\read((cast: (@@) node\\storage) + 1U)
                        if: formal = 0 && SljitMethodAddress\\named\\declared(lowered Names\\arena_slot\\lookup(arena (cast: (@@) node\\storage) + 1U)) != 0
                            formal := Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void"))
                held :int SljitEmit\\kind\\plain(formal)""")
assert s.count("@result_type) != 0") == 2
s = s.replace("@result_type) != 0", "@result_type (cast: (@KernelLmx) unit[1])) != 0")
# and in the signature of a method of the unit, a pointer to a function
once("""SljitEmit\\admitted\\kind(n formal) = 0
                        return: 0
                    types[count@]""", """(SljitEmit\\kind\\held(formal) != 8 && SljitMethodAddress\\function\\behind(formal) = 0 && SljitEmit\\admitted\\kind(n formal) = 0)
                        return: 0
                    types[count@]""")
once("""    ---
    method:
        s :@@
        n :@size_t
        name :@KernelLmx
        typed :@@KernelLmx""", """    ---
    # whether the unit declares word by `fnptr:`
    named:
        lowered :@KernelLmx
        word :@KernelLmx
        return: int
        declared:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            if: lowered = 0 || word = 0
                return: 0
            cells :@@ (cast: (@@) lowered\\storage)
            at :size_t 0U
            while: at < length(lowered)
                slot :@@ (cells + at)
                at := at + 1U
                head :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: head = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena head "fnptr") = 0
                    continue
                @@: first := 0, second := 0
                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @first @second) >= 1U && Names\\arena_slot\\lookup(arena first) = word
                    return: 1
            return: 0
    ---
    method:
        s :@@
        n :@size_t
        name :@KernelLmx
        typed :@@KernelLmx""")

p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied address")

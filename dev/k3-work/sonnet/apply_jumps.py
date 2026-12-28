#!/usr/bin/env python3
# For 232 (opus, 28 December; the fifteen: post_actual_fails): the L1 jumps `l1_jump(L)` and `l1_label(L)`, which the translator writes for `catch`. A label and the
# jumps that wait for it are kept on s (s[208] the list, freed with the state); every method has its own.
# usage: python3 -I apply_jumps.py TREE   (over 230 or 231, after apply_state.py and apply_inputs.py)
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")


def once(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), count, old)
    text = text.replace(old, new)


once("""            @@: first := 0, second := 0
            carried :size_t SljitEmit\\node_cells\\carried(node @first @second)
            if: Printer\\arena_name_word\\equals(arena name "if") != 0
""", """            @@: first := 0, second := 0
            carried :size_t SljitEmit\\node_cells\\carried(node @first @second)
            if: Printer\\arena_name_word\\equals(arena name "l1_jump") != 0 || Printer\\arena_name_word\\equals(arena name "l1_label") != 0
                if: other != 0 || carried != 1U || Printer\\arena_place\\field(arena first) != Printer\\field\\atom
                    return: 15
                return: SljitJumps\\place\\written(s Names\\arena_slot\\lookup(arena first) Printer\\arena_name_word\\equals(arena name "l1_label"))
            if: Printer\\arena_name_word\\equals(arena name "if") != 0
""")
once("""            written :int SljitEmit\\block\\written(s n body 0U)
            if: written != 0
                return: written
""", """            s[208U] := 0
            written :int SljitEmit\\block\\written(s n body 0U)
            if: written != 0
                return: written
            if: SljitJumps\\places\\open(s) != 0
                return: SljitRefusal\\reason\\told(s n "a jump to a label this method does not write")
""")
once("""# the list of the breaks that wait for the end of their loop: twice as long when it is full
""", """# `l1_label(L)` and `l1_jump(L)` of one method. Each record of the list: the name, the label once written (else 0), a jump that waits for it (else 0), the next.
SljitJumps:
    import: @layout
    places:
        s :@@
        return: int
        # 1 where a jump of the method still waits for its label
        open:
            record :@@ (cast: (@@) s[208U])
            while: record != 0
                if: record[2] != 0
                    return: 1
                record := (cast: (@@) record[3])
            return: 0
    place:
        s :@@
        name :@KernelLmx
        labelled :int
        return: int
        written:
            known :@ 0
            record :@@ (cast: (@@) s[208U])
            while: record != 0
                if: record[0] = (cast: (@) name) && record[1] != 0
                    known := record[1]
                record := (cast: (@@) record[3])
            made :@@ SljitState\\kept\\cells(s 4U)
            if: made = 0
                return: 16
            made[0] := (cast: (@) name)
            made[3] := s[208U]
            s[208U] := (cast: (@) made)
            if: labelled != 0
                if: known != 0
                    return: 15
                label :@ c.sljit_emit_label(s[0])
                made[1] := label
                record := (cast: (@@) s[208U])
                while: record != 0
                    if: record[0] = (cast: (@) name) && record[2] != 0
                        c.sljit_set_label(record[2], label)
                        record[2] := 0
                    record := (cast: (@@) record[3])
                return: 0
            jump :@ c.sljit_emit_jump(s[0], c.SLJIT_JUMP)
            if: known != 0
                c.sljit_set_label(jump, known)
            else:
                made[2] := jump
            return: 0
---
end: SljitJumps

# the list of the breaks that wait for the end of their loop: twice as long when it is full
""")

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied jumps")

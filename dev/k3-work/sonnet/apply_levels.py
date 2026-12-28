#!/usr/bin/env python3
# For 230/231 (opus, 28 December; item 36): the emitter's own numbers "64 pending breaks" and "32 expression levels". The break list grows as it is filled.
# The slots of the waiting operands are 32 at first; a method (a unit) that needs more is written again with twice as many, and then they stand at the end
# of the frame. A method inside the old numbers is written byte for byte as before. The refusal left is the real bound of a frame of machine code.
# usage: python3 -I apply_levels.py TREE (over apply_places.py)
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


once("""# Unsupported forms, over 32 expression levels or over 64 pending breaks give 15.
# The first 256 frame bytes hold operands by depth, then 512 bytes hold the first
""", """# Unsupported forms give 15. The first 256 frame bytes hold operands by depth, 32
# of them; a method that needs more is written again with twice as many, at the
# end of its frame (n[13] slots from n[15]). Then 512 bytes hold the first
""")
once("""open breaks (71..134), the table of TYPEs""", """the list of the open breaks (71), the table of TYPEs""")

# every slot of a waiting operand begins at n[15]
text, plain = re.subn(r"\(cast: \(long\) depth\) \* 8\b", "(cast: (long) n[15]) + (cast: (long) depth) * 8", text)
text, further = re.subn(r"\(cast: \(long\) \(depth \+ (\w+)\)\) \* 8\b", r"(cast: (long) n[15]) + (cast: (long) (depth + \1)) * 8", text)
assert plain + further == 14, (plain, further)

too_deep = 'SljitRefusal\\reason\\told(s n "an expression too deep for a frame of machine code")'

# the levels: each place that could run past the slots says that more are needed (n[14])
once("""            if: depth >= 31
                return: 15
""", """            if: depth >= (cast: (int) n[13]) - 1
                n[14] := 1U
                return: 15
""")
once("""            if: depth >= 32
                return: SljitRefusal\\reason\\told(s n "an expression of more than 32 levels")
""", """            if: depth >= (cast: (int) n[13])
                n[14] := 1U
                return: %s
""" % too_deep)
once("""        emit:
            if: depth >= 32
                return: 15
""", """        emit:
            if: depth >= (cast: (int) n[13])
                n[14] := 1U
                return: 15
""", 2)
once("""            if: depth >= 31 || head@ = 0 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) head@) @first @spare) != 1U
                return: 15
""", """            if: depth >= (cast: (int) n[13]) - 1
                n[14] := 1U
                return: 15
            if: head@ = 0 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) head@) @first @spare) != 1U
                return: 15
""")
once("""                    if: count >= 4 || depth + count + 1 >= 32
                        return: SljitRefusal\\reason\\told(s n "a call through a pointer to a function with more than four actuals")
""", """                    if: count >= 4
                        return: SljitRefusal\\reason\\told(s n "a call through a pointer to a function with more than four actuals")
                    if: depth + count + 1 >= (cast: (int) n[13])
                        n[14] := 1U
                        return: %s
""" % too_deep)
once("""            if: depth + inputs >= 32
                return: SljitRefusal\\reason\\told(s n "a call with more inputs than places")
""", """            if: depth + inputs >= (cast: (int) n[13])
                n[14] := 1U
                return: %s
""" % too_deep)
once("""                if: inputs >= 31 || depth + inputs + 1 >= 32
                    return: SljitRefusal\\reason\\told(s n "a call with more inputs than places")
""", """                if: inputs >= 31
                    return: SljitRefusal\\reason\\told(s n "a call with more inputs than places")
                if: depth + inputs + 1 >= (cast: (int) n[13])
                    n[14] := 1U
                    return: %s
""" % too_deep)
once("""                    if: stride = 0L || depth >= 30 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) (steps + at)@) @index @spare) != 1U
                        return: SljitRefusal\\reason\\told(s n "an index over a field of this TYPE")
""", """                    if: depth >= (cast: (int) n[13]) - 2
                        n[14] := 1U
                        return: %s
                    if: stride = 0L || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) (steps + at)@) @index @spare) != 1U
                        return: SljitRefusal\\reason\\told(s n "an index over a field of this TYPE")
""" % too_deep)

# the break list grows as it is filled
once("""                c.sljit_set_label(s[71U + n[3]], end_of)
""", """                c.sljit_set_label(((cast: (@@) s[71U]))[n[3]], end_of)
""")
once("""                    if: n[3] >= 64U
                        return: 15
                    s[71U + n[3]] := c.sljit_emit_jump(s[0], c.SLJIT_JUMP)
""", """                    if: n[3] >= n[16] && SljitBreakList\\room\\made(s n) != 0
                        return: 16
                    ((cast: (@@) s[71U]))[n[3]] := c.sljit_emit_jump(s[0], c.SLJIT_JUMP)
""")
once("""            made :int SljitEmit\\framed\\placed(s n group body)
            s[3U] := 0
""", """            breaks :@@ (cast: (@@) Memory\\count_size\\allocate(64U sizeof(@KernelLmx)))
            if: breaks = 0
                Memory\\address\\free(table)
                return: 16
            s[71U] := (cast: (@) breaks)
            n[16] := 64U
            made :int SljitEmit\\framed\\placed(s n group body)
            # the list may have been made anew
            Memory\\address\\free((cast: (@@) s[71U]))
            s[71U] := 0
            s[3U] := 0
""")

# the slots past 32 stand at the end of the frame
once("""            if: room + 256 + extra + further > c.SLJIT_MAX_LOCAL_SIZE
                return: SljitRefusal\\reason\\told(s n "the locals of a method do not fit a frame of machine code")
            if: c.sljit_emit_enter(compiler, 0, types, scratches, given_in, room + 256 + extra + further) != 0
""", """            n[15] := 0U
            operands :int 0
            if: n[13] > 32U
                n[15] := (cast: (size_t) (room + 256 + extra + further))
                operands := (cast: (int) (8U * (n[13] + 16U)))
            if: room + 256 + extra + further + operands > c.SLJIT_MAX_LOCAL_SIZE
                return: SljitRefusal\\reason\\told(s n "a method does not fit a frame of machine code")
            if: c.sljit_emit_enter(compiler, 0, types, scratches, given_in, room + 256 + extra + further + operands) != 0
""")
once("allocate(14U sizeof(size_t))", "allocate(20U sizeof(size_t))", 2)

# one method: written again with more slots while it asks for them
start = text.index("""                n[0] := 0U
                n[2] := 0U
                n[3] := 0U
                n[4] := 0U
                n[5] := 0U
                s[203] := 0
                compiler := c.sljit_create_compiler(0)
""")
finish = text.index("""            Memory\\address\\free(n)
            Memory\\address\\free(s)
            return: code
""", start)
old_single = text[start:finish]
assert "written :int SljitEmit\\framed\\emitted(s n group body)" in old_single, old_single
new_single = """                # 32 slots of waiting operands at first; a method that needs more is written again with twice as many
                slots :size_t 32U
                again :int 1
                while: again != 0
                    again := 0
                    n[0] := 0U
                    n[2] := 0U
                    n[3] := 0U
                    n[4] := 0U
                    n[5] := 0U
                    n[13] := slots
                    n[14] := 0U
                    s[2] := 0
                    s[203] := 0
                    compiler := c.sljit_create_compiler(0)
                    if: compiler = 0
                        fault@ := 16
                    else:
                        s[0] := compiler
                        written :int SljitEmit\\framed\\emitted(s n group body)
                        if: written = 0
                            code := c.sljit_generate_code(compiler, 0, 0)
                            written := 16
                            if: code != 0
                                written := 0
                        c.sljit_free_compiler(compiler)
                        fault@ := written
                        if: written != 0 && n[14] != 0U && slots < 65536U
                            slots := slots * 2U
                            again := 1
"""
text = text[:start] + new_single + text[finish:]

# a unit: the whole of it is written again
once("""    # the same, the rows of the refusal into said: `a form is not written yet: <form> <name> in Module\\group\\method`, each on its line
    compile_words:
        lowered :@KernelLmx
        path :@char
        fault :@int
        said :@LowerText
        return: @
        made:
            fault@ := 15
""", """    # the same, the rows of the refusal into said: `a form is not written yet: <form> <name> in Module\\group\\method`, each on its line
    compile_words:
        lowered :@KernelLmx
        path :@char
        fault :@int
        said :@LowerText
        return: @
        made:
            # 32 slots of waiting operands at first; a unit that needs more is written again with twice as many, its refusal rows from the start
            slots :size_t 32U
            before :size_t 0U
            if: said != 0
                before := said\\used
            more :int 1
            code :@ 0
            while: more != 0
                if: said != 0
                    said\\used := before
                code := SljitUnit\\compile_attempt\\made(lowered path fault said slots @more)
                if: more != 0
                    if: code != 0 || slots >= 65536U
                        more := 0
                    else:
                        slots := slots * 2U
            return: code
    ---
    compile_attempt:
        lowered :@KernelLmx
        path :@char
        fault :@int
        said :@LowerText
        slots :size_t
        more :@int
        return: @
        made:
            more@ := 0
            fault@ := 15
""")
once("""                unit[0] := (cast: (@) hook)
""", """                n[13] := slots
                n[14] := 0U
                unit[0] := (cast: (@) hook)
""")
once("""            Memory\\address\\free(names)
            Memory\\address\\free(n)
            Memory\\address\\free(s)
            Memory\\address\\free(unit)
""", """            Memory\\address\\free(names)
            if: n != 0 && written != 0
                more@ := (cast: (int) n[14])
            Memory\\address\\free(n)
            Memory\\address\\free(s)
            Memory\\address\\free(unit)
""")

once("""# how many declarations a body holds""", """# the list of the breaks that wait for the end of their loop: twice as long when it is full
SljitBreakList:
    import: @layout
    room:
        s :@@
        n :@size_t
        return: int
        made:
            longer :size_t n[16] * 2U
            grown :@@ (cast: (@@) Memory\\count_size\\allocate(longer sizeof(@KernelLmx)))
            if: grown = 0
                return: 16
            old :@@ (cast: (@@) s[71U])
            at :size_t 0U
            while: at < n[3]
                grown[at] := old[at]
                at := at + 1U
            Memory\\address\\free(old)
            s[71U] := (cast: (@) grown)
            n[16] := longer
            return: 0
    ---
end: SljitBreakList

# how many declarations a body holds""")

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied levels: %d operand slots rewritten" % (plain + further))

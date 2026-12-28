#!/usr/bin/env python3
# For 230 (opus, 28 December; item 36): "more than 64 locals in scope" was a number of the emitter's own that no book names. The three tables kept by place
# (names, TYPEs, marks) are made for each method by the count of its declarations; past 64 the locals stand at the end of the frame. The refusal that is left is
# the real bound of a frame of machine code (SLJIT_MAX_LOCAL_SIZE). A method of 64 declarations or fewer is written byte for byte as before.
# usage: python3 -I apply_places.py TREE (over 229)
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


once("""# Unsupported forms, over 32 expression levels, over 64 locals in scope or over
# 64 pending breaks give 15. The first 256 frame bytes hold operands by depth,
# then 512 bytes hold locals. One Thread owns the executable allocation.
""", """# Unsupported forms, over 32 expression levels or over 64 pending breaks give 15.
# The first 256 frame bytes hold operands by depth, then 512 bytes hold the first
# 64 locals; a method of more declarations has all its locals at the end of its
# frame. One Thread owns the executable allocation.
""")
once("""# s holds the compiler (0), return TYPE (1), nearest loop label (2), names (3..70),
# open breaks (71..134) and TYPEs (135..202). n holds scope size (0), formal count
# (1), loop depth (2), pending break count (3) and the guarded ABI flag (4).
""", """# s holds the compiler (0), return TYPE (1), nearest loop label (2), the table of
# names by place (3), open breaks (71..134), the table of TYPEs (135) and the
# table of marks (212). n holds scope size (0), formal count (1), loop depth (2),
# pending break count (3), the guarded ABI flag (4), where the locals begin in the
# frame (11) and how many declarations the tables have room for (12).
""")

# the frame offset of a local
once("at :long 256 + 8 * (cast: (long) ((cast: (size_t) place) - n[1]))", "at :long (cast: (long) n[11]) + 8 * (cast: (long) ((cast: (size_t) place) - n[1]))", 2)
once("at_offset :long 256 + 8 * (cast: (long) ((cast: (size_t) index) - n[1]))", "at_offset :long (cast: (long) n[11]) + 8 * (cast: (long) ((cast: (size_t) index) - n[1]))")

# the three tables by place are read through their pointers
once("(cast: (@@) (s + 135U)) (cast: (@@) (s + 3U))", "(cast: (@@) s[135U]) (cast: (@@) s[3U])")


def indexed(source):
    # s[3U + X], s[135U + X], s[212U + X] -> ((cast: (@@) s[3U]))[X], X with its own brackets
    out, at, done = [], 0, 0
    head = re.compile(r"(?<![A-Za-z0-9_\\])s\[(3|135|212)U \+ ")
    while True:
        found = head.search(source, at)
        if not found:
            out.append(source[at:])
            return "".join(out), done
        depth, end = 1, found.end()
        while depth:
            assert source[end] != "\n", source[found.start():end]
            depth += {"[": 1, "]": -1}.get(source[end], 0)
            end += 1
        inner = source[found.end():end - 1]
        out.append(source[at:found.start()])
        out.append("((cast: (@@) s[%sU]))[%s]" % (found.group(1), inner))
        at = end
        done += 1


# the loop that cleared 132 marks goes: a table is made cleared
once("""            marked :size_t 0U
            while: marked < 132U
                s[212U + marked] := 0
                marked := marked + 1U
""", "")
text, rewritten = indexed(text)
assert rewritten >= 30, rewritten

once("""            name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            if: name = 0 || n[0] >= n[1] + 64U
                return: SljitRefusal\\reason\\told(s n "more than 64 locals in scope")
""", """            name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            if: name = 0 || n[0] >= n[1] + n[12]
                return: SljitRefusal\\reason\\told(s n "a local that the count of the body's declarations did not see")
""")

# the method is written with its tables: made before it, given back after it
once("""    framed:
        s :@@
        n :@size_t
        group :@KernelLmx
        body :@KernelLmx
        return: int
        emitted:
            count :size_t 0U
""", """    framed:
        s :@@
        n :@size_t
        group :@KernelLmx
        body :@KernelLmx
        return: int
        emitted:
            n[12] := SljitDeclared\\declared\\counted(body 0)
            if: n[12] < 64U
                n[12] := 64U
            if: n[12] > 131072U
                return: SljitRefusal\\reason\\told(s n "the locals of a method do not fit a frame of machine code")
            # the formals are 32 at the most, and one hidden input stands among them
            places :size_t n[12] + 36U
            table :@@ (cast: (@@) Memory\\count_size\\allocate(3U * places sizeof(@KernelLmx)))
            if: table = 0
                return: 16
            cleared :size_t 0U
            while: cleared < 3U * places
                table[cleared] := 0
                cleared := cleared + 1U
            s[3U] := (cast: (@) table)
            s[135U] := (cast: (@) (table + places))
            s[212U] := (cast: (@) (table + 2U * places))
            made :int SljitEmit\\framed\\placed(s n group body)
            s[3U] := 0
            s[135U] := 0
            s[212U] := 0
            Memory\\address\\free(table)
            return: made
        placed:
            count :size_t 0U
""")

once("""            if: c.sljit_emit_enter(compiler, 0, types, scratches, given_in, room + 256 + extra) != 0
""", """            # the locals past 64 stand after everything else of the frame
            further :int 0
            n[11] := 256U
            if: n[12] > 64U
                n[11] := (cast: (size_t) (room + 256 + extra))
                further := (cast: (int) (8U * n[12]))
            if: room + 256 + extra + further > c.SLJIT_MAX_LOCAL_SIZE
                return: SljitRefusal\\reason\\told(s n "the locals of a method do not fit a frame of machine code")
            if: c.sljit_emit_enter(compiler, 0, types, scratches, given_in, room + 256 + extra + further) != 0
""")
once("allocate(12U sizeof(size_t))", "allocate(14U sizeof(size_t))", 2)

once("""# whether a body takes the address of anything (a TYPE written with @ counts too: the formals then stand in the frame, which changes no result)
SljitEscapes:
    import: @layout
""", """# how many declarations a body holds: each local of a method is one of them (a record or a declaration cell), so no method has more locals in scope
SljitDeclared:
    import: @layout
    declared:
        node :@KernelLmx
        depth :int
        return: size_t
        counted:
            if: node = 0 || depth >= 64
                return: 0U
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            cells :@@ (cast: (@@) node\\storage)
            total :size_t 0U
            at :size_t 0U
            while: at < length(node)
                slot :@@ (cells + at)
                at := at + 1U
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\record || field = Printer\\field\\declaration
                    total := total + 1U
                if: slot@ = 0 || (field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square && field != Printer\\field\\declaration)
                    continue
                total := total + SljitDeclared\\declared\\counted((cast: (@KernelLmx) slot@) (depth + 1))
            return: total
    ---
end: SljitDeclared

# whether a body takes the address of anything (a TYPE written with @ counts too: the formals then stand in the frame, which changes no result)
SljitEscapes:
    import: @layout
""")

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied places: %d table reads and writes rewritten" % rewritten)

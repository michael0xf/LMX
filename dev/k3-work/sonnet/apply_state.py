#!/usr/bin/env python3
# For 231 (opus, 28 December): a caller of the emitter with a frame of its own (docs/runtime_server/sljit) asks the emitter for its state instead of laying
# out s and n itself: SljitState gives s and n with the sizes the emitter keeps, sets and reads a place, and takes them back. A change of the layout of the
# tables then does not reach that caller. usage: python3 -I apply_state.py TREE (over 230, or over apply_places.py and apply_levels.py)
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")

old = """# the list of the breaks that wait for the end of their loop: twice as long when it is full
SljitBreakList:
    import: @layout
"""
assert text.count(old) == 1
new = """# THE STATE OF THE EMITTER FOR A CALLER WITH A FRAME OF ITS OWN (docs/runtime_server/sljit): s and n with the sizes the emitter keeps, a place set and read,
# both given back. Such a caller writes none of the tables itself. s holds its three tables by place (100 places) behind its own 476 cells; the list of the
# breaks stands apart, for it is made anew when it grows. n: locals from 256 of the frame, 64 of them, 32 slots of waiting operands, 64 breaks at first
SljitState:
    import: @layout
    to_cells:
        return: @@
        new:
            s :@@ (cast: (@@) Memory\\count_size\\allocate(776U sizeof(@KernelLmx)))
            breaks :@@ (cast: (@@) Memory\\count_size\\allocate(64U sizeof(@KernelLmx)))
            if: s = 0 || breaks = 0
                Memory\\address\\free(s)
                Memory\\address\\free(breaks)
                return: 0
            s[3U] := (cast: (@) (s + 476U))
            s[135U] := (cast: (@) (s + 576U))
            s[212U] := (cast: (@) (s + 676U))
            s[71U] := (cast: (@) breaks)
            return: s
    ---
    to_sizes:
        return: @size_t
        new:
            n :@size_t (cast: (@size_t) Memory\\count_size\\allocate(20U sizeof(size_t)))
            if: n = 0
                return: 0
            n[11] := 256U
            n[12] := 64U
            n[13] := 32U
            n[16] := 64U
            return: n
    ---
    cells_sizes:
        s :@@
        n :@size_t
        return: int
        closed:
            if: s != 0
                Memory\\address\\free((cast: (@@) s[71U]))
                Memory\\address\\free(s)
            Memory\\address\\free(n)
            return: 0
    ---
    place:
        s :@@
        at :size_t
        return: @KernelLmx
        type:
            return: (cast: (@KernelLmx) ((cast: (@@) s[135U]))[at])
    ---
    place_name_type:
        s :@@
        at :size_t
        name :@KernelLmx
        type :@KernelLmx
        return: int
        set:
            ((cast: (@@) s[3U]))[at] := (cast: (@) name)
            ((cast: (@@) s[135U]))[at] := (cast: (@) type)
            ((cast: (@@) s[212U]))[at] := 0
            return: 0
    ---
end: SljitState

""" + old
text = text.replace(old, new)
path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied state")

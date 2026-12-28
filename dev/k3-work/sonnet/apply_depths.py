#!/usr/bin/env python3
# For 232 (opus, 28 December; item 36, the emitter's own numbers): the guards of depth are no bound of anything, for what they walk is a tree (groups peeled
# one by one, the forms of DATA, the syntax of a body), and no array stands behind them. They go: groups around a value and around a statement, the nesting of
# a data form (32), a path of more than 32 steps, the walkers of a body (64). usage: python3 -I apply_depths.py TREE (over 230)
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


def either(*forms):
    # the form of release 230, or the one with the words of the bound (231): exactly one of them stands
    found = [(old, new) for old, new in forms if text.count(old) == 1]
    assert len(found) == 1, [(text.count(old), old) for old, new in forms]
    once(*found[0])


# groups around a value (the numeral of a decimal)
once("""                if: depth >= 32 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @one @spare) != 1U
""", """                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @one @spare) != 1U
""")
# groups around a statement
either(("""            layers :int 0
            while: Printer\\arena_place\\field(arena slot) = Printer\\field\\group
                @@: inside := 0, spare := 0
                if: layers >= 32 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @inside @spare) != 1U
                    return: 15
                layers += 1
                slot := inside
""", """            while: Printer\\arena_place\\field(arena slot) = Printer\\field\\group
                @@: inside := 0, spare := 0
                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @inside @spare) != 1U
                    return: 15
                slot := inside
"""), ("""            layers :int 0
            while: Printer\\arena_place\\field(arena slot) = Printer\\field\\group
                @@: inside := 0, spare := 0
                if: layers >= 32
                    return: SljitRefusal\\reason\\told(s n "a name in 32 or more brackets")
                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @inside @spare) != 1U
                    return: 15
                layers += 1
                slot := inside
""", """            while: Printer\\arena_place\\field(arena slot) = Printer\\field\\group
                @@: inside := 0, spare := 0
                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @inside @spare) != 1U
                    return: 15
                slot := inside
"""))
# the forms of DATA
once("""            if: model = 0 || depth >= 32
""", """            if: model = 0
""")
once("""            if: actual = 0 || model = 0 || depth >= 32
""", """            if: actual = 0 || model = 0
""")
once("""            if: left = 0 || right = 0 || depth >= 32 || length(left) = 0U || length(left) != length(right)
""", """            if: left = 0 || right = 0 || length(left) = 0U || length(left) != length(right)
""")
# a path of many steps
either(("""            if: n[4] != 1U || chain = 0 || length(chain) < 2U || length(chain) > 33U
""", """            if: n[4] != 1U || chain = 0 || length(chain) < 2U
"""), ("""            if: length(chain) > 33U
                return: SljitRefusal\\reason\\told(s n "a path of more than 33 steps")
""", ""))
# the walkers of a body: whether it has blocks, how many names it declares, whether it takes an address
once("""            if: node = 0 || depth >= 64
                return: 0
""", """            if: node = 0
                return: 0
""", 2)
once("""            if: node = 0 || depth >= 64
                return: 0U
""", """            if: node = 0
                return: 0U
""")
assert "depth >= 32" not in text and "depth >= 64" not in text and "layers >= 32" not in text and "length(chain) > 33U" not in text
path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied depths")

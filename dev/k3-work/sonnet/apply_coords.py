#!/usr/bin/env python3
# WITHDRAWN, DO NOT LAY (sonnet, item 36): its premise was false. n[8] IS assigned: docs/runtime_server/sljit/runtime.lm2 sets n[7], n[8] and the guarded
# mode n[4] = 1, which alone reaches the branch of SljitArrays\indexed\address. The emitter file alone does not show it.
# usage: python3 -I apply_coords.py TREE (over 229; also over apply_places.py and apply_levels.py)
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")
levels = "apply_levels" in text or "n[15] := 0U" in text


def once(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), count, old)
    text = text.replace(old, new)


once("""# n[7] counts live coordinates in 64 words, n[8] holds their frame offset.
""", "")

if levels:
    # apply_levels has split this check already
    once("""            if: depth >= (cast: (int) n[13]) - 1
                n[14] := 1U
                return: 15
            if: head@ = 0 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) head@) @first @spare) != 1U
                return: 15
            indices[rank - 1U] := first
""", """            if: depth >= (cast: (int) n[13]) - 1
                n[14] := 1U
                return: 15
            if: head@ = 0 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) head@) @first @spare) != 1U
                return: 15
            indices[rank - 1U] := first
            # the coordinates of more than one stand in the slots of the operands from this level, the indices are worked out above them
            above :int 1
            if: rank > 1U
                above := (cast: (int) rank)
                if: depth + above >= (cast: (int) n[13]) - 1
                    n[14] := 1U
                    return: 15
""")
    offset = "(cast: (size_t) n[15]) + (cast: (size_t) depth) * sizeof(ptrdiff_t)"
else:
    once("""            indices[rank - 1U] := first
""", """            indices[rank - 1U] := first
            # the coordinates of more than one stand in the slots of the operands from this level, the indices are worked out above them
            above :int 1
            if: rank > 1U
                if: rank >= 31U || depth + (cast: (int) rank) >= 31
                    return: 15
                above := (cast: (int) rank)
""")
    offset = "(cast: (size_t) depth) * sizeof(ptrdiff_t)"

once("""            start :size_t n[7]
            offset :size_t n[8] + start * sizeof(ptrdiff_t)
""", """            offset :size_t %s
""" % offset)
once("""                if: start + rank > 64U
                    return: 15
                n[7] := start + rank
""", "")
once("""                status :int SljitEmit\\expression\\written(s n indices[rank - at - 1U] (depth + 1) @indexed)
""", """                status :int SljitEmit\\expression\\written(s n indices[rank - at - 1U] (depth + above) @indexed)
""")
once("""            n[7] := start
""", "")

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied coords%s" % (" (over levels)" if levels else ""))

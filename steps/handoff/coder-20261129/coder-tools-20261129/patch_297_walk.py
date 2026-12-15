"""297 (327): the three walk values prototypes lmx_graph calls, in the manual declarations of the walk header.

    python patch_297_walk.py <package-root>

Only selfbuild/tools/build.lm2 of the package changes: decl_walk gets the exact signatures of lmx_walk_value_lit,
lmx_walk_value_receive and lmx_walk_value_integer_parts. Nothing else.
"""
import io
import sys
from pathlib import Path

OLD = r'''    fn: lmx_walk_place_context (@: LmxArena arena; @: LmxWalkPlace place) @: LmxWalkValue\nend: prototype\n", f) < 0'''
NEW = (r'''    fn: lmx_walk_place_context (@: LmxArena arena; @: LmxWalkPlace place) @: LmxWalkValue\n'''
       r'''    fn: lmx_walk_value_lit (@: LmxWalkValue out; LmxScalarMagnitude: magnitude; int: usuf; int: negative) int\n'''
       r'''    fn: lmx_walk_value_receive (@: LmxWalkValue value; int: ty; @: LmxWalkValue out) int\n'''
       r'''    fn: lmx_walk_value_integer_parts (@: LmxWalkValue value; @: LmxScalarMagnitude magnitude; @: int negative) void\n'''
       r'''end: prototype\n", f) < 0''')


def main():
    path = Path(sys.argv[1]) / "out/selfbuild/tools/build.lm2"
    text = io.open(path, "r", encoding="utf-8", newline="").read()
    if text.count(OLD) != 1:
        raise SystemExit("anchor found %d times" % text.count(OLD))
    for name in ("lmx_walk_value_lit (", "lmx_walk_value_receive (", "lmx_walk_value_integer_parts ("):
        if name in text:
            raise SystemExit("already declared manually: " + name)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
    print("build.lm2: three walk prototypes added to decl_walk")


if __name__ == "__main__":
    main()

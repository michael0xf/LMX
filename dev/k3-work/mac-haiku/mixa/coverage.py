#!/usr/bin/env python3
# dev/k3-work/mac-haiku/mixa/coverage.py (mac-haiku, 24 December 2026): which methods of the given .lm2 files the translated C contains.
#   python3 -B dev/k3-work/mac-haiku/mixa/coverage.py <lmx.c> [<lmx.c> ...] <file.lm2> [<file.lm2> ...]
# A method is group\method of a top-level structure: `Structure:` at column 0, `group:` at 4 spaces, `method:` at 8 spaces (fields are written with
# a space before the colon, so they are not taken). The C name of a method is l_<Structure>_<group>_<method>_<16 hex>. A method is reached when one
# of the given C files holds that name. A group that is a type (for example MixaShell\screen\Screen) is listed as not reached; it is not a method.
import re
import sys

KEY = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*$")


def methods(path):
    out = []
    structure = group = None
    for line in open(path, encoding="utf-8").read().split("\n"):
        m = KEY.match(line)
        if not m:
            continue
        indent, name = len(m.group(1)), m.group(2)
        if indent == 0:
            structure, group = name, None
        elif indent == 4 and name != "import":
            group = name
        elif indent == 8 and structure and group and name != "return":
            out.append((structure, group, name))
    return out


def is_reached(text, structure, group, name):
    cname = f"{structure}_{group}_{name}"
    return re.search(r"\bl_" + re.escape(cname) + r"_[0-9a-f]{16}\b", text) is not None


def main(argv):
    cs = [a for a in argv if a.endswith(".c")]
    lm2 = [a for a in argv if not a.endswith(".c")]
    if not cs or not lm2:
        print(__doc__)
        return 2
    text = "\n".join(open(p, encoding="utf-8", errors="replace").read() for p in cs)
    total = reached = 0
    missing = []
    for f in lm2:
        ms = methods(f)
        r = 0
        for s, g, n in ms:
            if is_reached(text, s, g, n):
                r += 1
            else:
                missing.append(f"{f}: {s}\\{g}\\{n}")
        total += len(ms)
        reached += r
        print(f"{f}: methods {len(ms)}, reached {r}, not reached {len(ms) - r}")
    print(f"total {total}, reached {reached}, not reached {total - reached}")
    for line in missing:
        print("  not reached: " + line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

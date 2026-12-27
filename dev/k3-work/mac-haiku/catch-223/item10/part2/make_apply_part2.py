#!/usr/bin/env python3
# make_apply_part2.py (mac-haiku, 26 December 2026): writes apply_part2.py, the difference between two kernel trees as exact replacements. A is the
# part-1 tree (clean a705e6c4e + apply_occ2.py); B is the part-2 tree (clean + apply_occ3.py + apply_occ4.py + apply_occ5.py). The replacements are
# built bottom-up from the line difference, each with enough context to occur exactly once at the moment it is applied, and the generator checks
# that applying them to A gives B exactly. apply_part2.py holds them as literals and checks each one again when it applies it.
import difflib, pathlib, sys
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
A_DIR = root / "build/mac-haiku/a705p/kernel"
B_DIR = root / "build/mac-haiku/a705p2/kernel"
OUT = root / "dev/k3-work/mac-haiku/catch-223/item10/part2/apply_part2.py"

def replacements(name):
    a = (A_DIR / name).read_text(encoding="utf-8")
    b = (B_DIR / name).read_text(encoding="utf-8")
    al, bl = a.split("\n"), b.split("\n")
    ops = [o for o in difflib.SequenceMatcher(None, al, bl, autojunk=False).get_opcodes() if o[0] != "equal"]
    cur, lines, pairs = a, al[:], []
    for tag, i1, i2, j1, j2 in reversed(ops):
        k = 0
        while True:
            before = lines[max(0, i1 - k):i1]
            after = lines[i2:i2 + k]
            old = "\n".join(before + lines[i1:i2] + after)
            new = "\n".join(before + bl[j1:j2] + after)
            if old and cur.count(old) == 1:
                break
            k += 1
            if k > 400:
                sys.exit(f"{name}: no unique context for the change at line {i1 + 1}")
        cur = cur.replace(old, new, 1)
        lines = cur.split("\n")
        pairs.append((old, new))
    if cur != b:
        sys.exit(f"{name}: the replacements do not give the part-2 tree")
    return pairs

walk = replacements("walk.lm2")
interp = replacements("interpreter.lm2")
def literal(pairs):
    return "[\n" + "".join(f"    ({o!r},\n     {n!r}),\n" for o, n in pairs) + "]"
OUT.write_text(f'''#!/usr/bin/env python3
# apply_part2.py KERNEL (mac-haiku, 26 December 2026): part 2 on top of the part-1 tree (clean a705e6c4e + apply_occ2.py). Applies, in this order,
# the exact replacements that turn the part-1 walk.lm2 and interpreter.lm2 into those of the part-2 tree (clean + apply_occ3.py + apply_occ4.py
# + apply_occ5.py). Each old text must occur exactly once at the moment it is applied, or the script stops and writes nothing.
import pathlib, sys

kernel = pathlib.Path(sys.argv[1])
WALK = {literal(walk)}
INTERP = {literal(interp)}

def apply(path, pairs):
    text = path.read_text(encoding="utf-8")
    for n, (old, new) in enumerate(pairs, start=1):
        found = text.count(old)
        if found != 1:
            sys.exit(f"{{path.name}}: replacement {{n}} occurs {{found}} times, expected 1; nothing written")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")
    return len(pairs)

w = apply(kernel / "walk.lm2", WALK)
i = apply(kernel / "interpreter.lm2", INTERP)
print(f"applied: walk.lm2 {{w}} replacements, interpreter.lm2 {{i}} replacements")
''', encoding="utf-8")
print(f"apply_part2.py written: walk {len(walk)} replacements, interpreter {len(interp)} replacements")

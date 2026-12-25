#!/usr/bin/env python3
# dev/k3-work/mac-haiku/sljit/patches.py (mac-haiku, 25 December 2026): the steps that remove the silent limits of
# lmx-dev/kernel-3/tests/sljit_emit.lm2 (kernel 205, commit b7561ab83), one step at a time, in the order of mac-opus's task.
#   python3 -B dev/k3-work/mac-haiku/sljit/patches.py <file> <step>
# applies exactly that step to the file, which must hold the steps before it (step 1 to a file of b7561ab83). Each old text
# must occur exactly once; otherwise nothing is written. The file is the export's copy or a scratch copy of it.
import pathlib
import sys

# step: (the line in b7561ab83 by its words, [(old text, new text), ...])
STEPS = {
    1: ("find (up < 64U) and its twin in SljitSignatures\\reference (level < 64)", [
        # the model find: no cap on the climb; a parent chain that comes back to itself is refused by a second walker
        ("            owner :@KernelLmx start\\parent\n"
         "            up :size_t 0U\n"
         "            while: owner != 0 && up < 64U\n",
         "            owner :@KernelLmx start\\parent\n"
         "            # the climb has no fixed end: fields, formals, methods, paths and depths have no fixed limit (docs/spec/CORE.md, rule 7).\n"
         "            # A parent chain that came back to itself would never end, so a second walker moving twice as fast (tortoise and hare,\n"
         "            # as the control of kernel/l1_graph.lm2) meets the first one; the name is then not found there.\n"
         "            hare :@KernelLmx owner\n"
         "            while: owner != 0\n"),
        ("                owner := owner\\parent\n"
         "                up := up + 1U\n"
         "            return: 0\n",
         "                owner := owner\\parent\n"
         "                if: hare != 0\n"
         "                    hare := hare\\parent\n"
         "                if: hare != 0\n"
         "                    hare := hare\\parent\n"
         "                if: owner != 0 && owner = hare\n"
         "                    return: 0\n"
         "            return: 0\n"),
        # the twin: the same climb in SljitSignatures\reference\read
        ("            owner :@KernelLmx start\\parent\n"
         "            level :int 0\n",
         "            owner :@KernelLmx start\\parent\n"
         "            hare :@KernelLmx owner\n"),
        ("            while: owner != 0 && level < 64\n",
         "            while: owner != 0\n"),
        ("                owner := owner\\parent\n"
         "                level := level + 1\n",
         "                owner := owner\\parent\n"
         "                if: hare != 0\n"
         "                    hare := hare\\parent\n"
         "                if: hare != 0\n"
         "                    hare := hare\\parent\n"
         "                if: owner != 0 && owner = hare\n"
         "                    return: 0\n"),
    ]),
    2: ("the nested group layers of clause\\write (layers >= 32)", [
        ("            layers :int 0\n"
         "            while: Printer\\arena_place\\field(arena slot) = Printer\\field\\group\n"
         "                @@: inside := 0, spare := 0\n"
         "                if: layers >= 32 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @inside @spare) != 1U\n"
         "                    return: 15\n"
         "                layers += 1\n"
         "                slot := inside\n",
         "            while: Printer\\arena_place\\field(arena slot) = Printer\\field\\group\n"
         "                # each layer is one group with one cell inside it: the walk goes down the tree of the graph, so it ends\n"
         "                @@: inside := 0, spare := 0\n"
         "                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @inside @spare) != 1U\n"
         "                    return: 15\n"
         "                slot := inside\n"),
    ]),
    3: ("the four formals (n[0] >= 4U): the frame array is laid for seven formals and 64 locals, the arguments of sljit_emit_enter", [
        # header comments of the layout and of the formals bound (comments only)
        ("# The plain entry takes up to four formals. Both paths support",
         "# The plain entry takes up to seven formals, the arguments of sljit_emit_enter. Both paths support", None),
        ("# 64 pending breaks give 15. The first 256 frame bytes hold operands by depth,",
         "# 64 pending breaks or more than seven formals give 15. The first 256 frame bytes hold operands by depth,", None),
        ("names (3..70),\n"
         "# open breaks (71..134) and TYPEs (135..202).",
         "names (3..73),\n"
         "# open breaks (74..137) and TYPEs (138..208).", None),
        ("# Linked and dynamic compilation set s[203] to the linker context.\n"
         "# The live path keeps the group (204), body (205) and expected TYPE (206).",
         "# Linked and dynamic compilation set s[209] to the linker context.\n"
         "# The live path keeps the group (210), body (211) and expected TYPE (212).", None),
        # the frame array: names 3..73 (seven formals and 64 locals), breaks 74..137, TYPEs 138..208, linker cells 209..212
        ("            s :@@ (cast: (@@) Memory\\count_size\\allocate(212U sizeof(@KernelLmx)))\n",
         "            s :@@ (cast: (@@) Memory\\count_size\\allocate(218U sizeof(@KernelLmx)))\n", 1),
        ("                        if: n[0] >= 4U || SljitEmit\\admitted\\kind(n formal) = 0\n",
         "                        # the arguments of sljit_emit_enter: four bits of the arg_types word each, seven at most\n"
         "                        if: n[0] >= 7U || SljitEmit\\admitted\\kind(n formal) = 0\n", 1),
        ("s[135U + ", "s[138U + ", None),
        ("s[71U + ", "s[74U + ", None),
        ("s[203]", "s[209]", None),
        ("s[205]", "s[211]", None),
        ("s[206]", "s[212]", None),
    ]),
    4: ("the path of more than 33 cells (length(chain) > 33U)", [
        ("            if: n[4] != 1U || chain = 0 || length(chain) < 2U || length(chain) > 33U\n",
         "            if: n[4] != 1U || chain = 0 || length(chain) < 2U\n"),
    ]),
    5: ("the Array of more than 63 axes (length(axes) > 63U)", [
        ("            if: axes = 0 || length(axes) = 0U || length(axes) > 63U\n",
         "            if: axes = 0 || length(axes) = 0U\n"),
    ]),
    6: ("the composite head of more than 65 cells (length(head) > 65U)", [
        ("            if: head = 0 || length(head) < 2U || length(head) > 65U\n",
         "            if: head = 0 || length(head) < 2U\n"),
    ]),
}


def apply(text, old, new, step, expected=1):
    """Replace old by new. expected: the exact number of occurrences (1 by default); None: every one, at least one."""
    count = text.count(old)
    if expected is None:
        if count < 1:
            raise SystemExit(f"step {step}: the old text does not occur:\n{old}")
    elif count != expected:
        raise SystemExit(f"step {step}: the old text occurs {count} times (must be {expected}):\n{old}")
    print(f"  step {step}: {count} x {old.splitlines()[0][:70]!r}")
    return text.replace(old, new)


# after a step, these texts must not be left in the code (comments are allowed to say the same in words)
FORBIDDEN = {3: ["s[135U", "s[71U", "s[203]", "s[205]", "s[206]", "n[0] >= 4U", "allocate(212U"]}


def main():
    path = pathlib.Path(sys.argv[1])
    step = int(sys.argv[2])
    if step not in STEPS:
        raise SystemExit(f"no step {step} (steps: {sorted(STEPS)})")
    what, pairs = STEPS[step]
    text = path.open(encoding="utf-8", newline="").read()
    for pair in pairs:
        old, new = pair[0], pair[1]
        expected = pair[2] if len(pair) > 2 else 1
        text = apply(text, old, new, step, expected)
    for bad in FORBIDDEN.get(step, []):
        if bad in text:
            raise SystemExit(f"step {step}: {bad!r} is still in the file")
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"step {step}: applied {len(pairs)} replacement(s) for {what}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

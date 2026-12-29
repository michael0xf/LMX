# apply.py (haiku, 29 December 2026; opus's request, found by astra): takes the LMX_POISON_FREED diagnostic out of the kernel.
#   kernel/arena.lm2, the release of a chunk chain: the sentence of the comment about the switch (its first sentence stays), the lines
#   `poison :int 0`, `if: Platform\name\environment("LMX_POISON_FREED") != 0` with `poison := 1`, and `if: poison != 0` with its
#   `c.memset(chunk\bytes 170 chunk\capacity)`. The release loop otherwise stays as it is.
#   tests/types_arenas.lm2 names the switch in its comment: that sentence goes too.
#   Platform\name\environment itself stays: sys.lm2 still calls it (finder: ENVIRON-CALLERS-20261229.md, commit e7d6a13c0).
# Usage: python -I -B apply.py TREE/lmx-dev/kernel-3
# Every old text must be found exactly as many times as written here; otherwise the script stops and writes nothing.
import os
import sys

ARENA = os.path.join("kernel", "arena.lm2")
TYPES = os.path.join("tests", "types_arenas.lm2")
SWITCH_SENTENCE = (" Run with LMX_POISON_FREED set, a description that is read after its arena is released reads as 0xAA.")


def read_text(path):
    with open(path, encoding="utf-8", newline="") as f:
        raw = f.read()
    return raw, ("\r\n" if "\r\n" in raw else "\n")


def write_text(path, text, newline):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text.replace("\n", newline))


def plan_arena(lines):
    """Return (drop, change): the 0-based line numbers to drop, and the replacement text for the lines that change."""
    drop = set()
    change = {}

    def one(predicate, what):
        hits = [i for i, line in enumerate(lines) if predicate(line)]
        if len(hits) != 1:
            raise SystemExit("refused: %s is found %d times in arena.lm2, expected 1" % (what, len(hits)))
        return hits[0]

    # the comment of release: the sentence about the switch goes; its first sentence stays
    head = one(lambda line: line.strip().startswith(
        "# a chain of chunks goes back to the heap. The debug switch LMX_POISON_FREED"), "the comment head")
    if not (lines[head + 1].strip().startswith("# released chunk with 0xAA before the free")
            and lines[head + 2].strip() == "# touched a freed arena that way until the repair of 17 December)"):
        raise SystemExit("refused: the three comment lines of the switch differ from the text written here")
    indent = lines[head][: len(lines[head]) - len(lines[head].lstrip())]
    change[head] = indent + "# a chain of chunks goes back to the heap."
    drop.update({head + 1, head + 2})

    # the declaration of the switch variable
    declaration = one(lambda line: line.strip() == "poison :int 0", "the declaration poison :int 0")
    drop.add(declaration)

    # the test of the environment and its assignment
    test = one(lambda line: line.strip() == 'if: Platform\\name\\environment("LMX_POISON_FREED") != 0',
               "the environment test")
    if lines[test + 1].strip() != "poison := 1":
        raise SystemExit("refused: the line after the environment test is not poison := 1")
    drop.update({test, test + 1})

    # the guard of the fill and its memset
    guard = one(lambda line: line.strip() == "if: poison != 0", "the guard if: poison != 0")
    if lines[guard + 1].strip() != "c.memset(chunk\\bytes 170 chunk\\capacity)":
        raise SystemExit("refused: the line after the guard is not the memset written here")
    drop.update({guard, guard + 1})
    return drop, change


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: apply.py TREE/lmx-dev/kernel-3")
    kdir = sys.argv[1]
    arena_path = os.path.join(kdir, ARENA)
    types_path = os.path.join(kdir, TYPES)

    arena_raw, arena_nl = read_text(arena_path)
    arena_lines = arena_raw.replace("\r\n", "\n").split("\n")
    drop, change = plan_arena(arena_lines)
    arena_out = []
    for i, line in enumerate(arena_lines):
        if i in drop:
            continue
        arena_out.append(change.get(i, line))
    arena_text = "\n".join(arena_out)

    types_raw, types_nl = read_text(types_path)
    types_text = types_raw.replace("\r\n", "\n")
    found = types_text.count(SWITCH_SENTENCE)
    if found != 1:
        raise SystemExit("refused: the switch sentence is found %d times in tests/types_arenas.lm2, expected 1" % found)
    types_text = types_text.replace(SWITCH_SENTENCE, "")

    # every check passed: write both files
    write_text(arena_path, arena_text, arena_nl)
    write_text(types_path, types_text, types_nl)

    print("kernel/arena.lm2: lines removed (1-based, of the file before): %s" % sorted(i + 1 for i in drop))
    print("kernel/arena.lm2: line changed: %d (the comment's head now reads: %s)" % (
        min(change) + 1, change[min(change)].strip()))
    print("tests/types_arenas.lm2: the switch sentence removed")
    left = []
    for root, _dirs, files in os.walk(kdir):
        for name in files:
            if not name.endswith(".lm2"):
                continue
            path = os.path.join(root, name)
            with open(path, encoding="utf-8", errors="replace", newline="") as f:
                for n, line in enumerate(f, 1):
                    if "LMX_POISON_FREED" in line:
                        left.append("%s:%d" % (os.path.relpath(path, kdir).replace("\\", "/"), n))
    print("mentions of LMX_POISON_FREED left under kernel-3: %s" % (left if left else "none"))


if __name__ == "__main__":
    main()

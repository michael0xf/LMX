#!/usr/bin/env python3
"""make_exposed1.py (helper, 22 December 2026): the reader `exposed` (state_slot_name_to_ref_lmx) asks the index of the names of
the imported container instead of every one of its cells (Opus's cure, WALK-ONE-QUESTION: the name is looked up in the index the
walk already keeps for a container, kind 1; the cells it names are the frames of that name, the modifiers' members among them).

The old scan counts state\\named once for every cell of the container that is a frame of the name, and returns the first of them
(the lowest cell). The new loop walks the bucket of the name: each entry is looked at once (an entry that an earlier one of the
bucket already names at the same cell is not counted again), and a cell counts only when the scan's own test holds for it (its name
is the name and it is a frame). The lowest such cell is the first. Where the index is not there (get answers 0), the scan stands
as it was. The result and every count of state\\named are the scan's.

usage: make_exposed1.py WALK OUT_FOLDER     (the walk may be marked: its lines are indented four spaces more; the layout is
the one of the step before, copied beside by the caller)
"""
import os
import sys

OLD = (
    "            first :@KernelLmx 0\n"
    "            count :size_t 0U\n"
    "            while: count < length(owner)\n"
    "                if: Names\\arena_slot\\lookup(arena cells + count) = name && Printer\\arena_place\\field(arena cells + count) = Printer\\field\\frame\n"
    "                    state\\named := state\\named + 1\n"
    "                    if: first = 0\n"
    "                        first := (cast: (@KernelLmx) (cells + count)@)\n"
    "                count := count + 1U\n"
    "            return: first\n")

NEW = (
    "            first :@KernelLmx 0\n"
    "            # the cells of owner that are frames of the name, from the index of its names (kind 1, the same one level reads): an entry\n"
    "            # of the bucket of name is checked as the scan checks its cell (the name, a frame), each cell once, and the lowest is the first.\n"
    "            # Where the index is not there, the scan stands as it was\n"
    "            index :@ScopeIndex Walk\\state_container_to_ref_index\\get(state owner 1)\n"
    "            if: index = 0\n"
    "                count :size_t 0U\n"
    "                while: count < length(owner)\n"
    "                    if: Names\\arena_slot\\lookup(arena cells + count) = name && Printer\\arena_place\\field(arena cells + count) = Printer\\field\\frame\n"
    "                        state\\named := state\\named + 1\n"
    "                        if: first = 0\n"
    "                            first := (cast: (@KernelLmx) (cells + count)@)\n"
    "                    count := count + 1U\n"
    "                return: first\n"
    "            lowest :size_t (cast: (size_t) -1)\n"
    "            bucket :size_t ((cast: (size_t) (cast: (uintptr_t) name)) >> 4U) & (index\\buckets - 1U)\n"
    "            entry :size_t index\\heads[bucket]\n"
    "            while: entry != 0U\n"
    "                if: index\\keys[entry - 1U] = (cast: (@) name)\n"
    "                    at :size_t index\\cells[entry - 1U]\n"
    "                    again :int 0\n"
    "                    probe :size_t index\\heads[bucket]\n"
    "                    while: probe != entry\n"
    "                        if: index\\keys[probe - 1U] = (cast: (@) name) && index\\cells[probe - 1U] = at\n"
    "                            again := 1\n"
    "                        probe := index\\next[probe - 1U]\n"
    "                    if: again = 0 && Names\\arena_slot\\lookup(arena cells + at) = name && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame\n"
    "                        state\\named := state\\named + 1\n"
    "                        if: at < lowest\n"
    "                            lowest := at\n"
    "                entry := index\\next[entry - 1U]\n"
    "            if: lowest != (cast: (size_t) -1)\n"
    "                first := (cast: (@KernelLmx) (cells + lowest)@)\n"
    "            return: first\n")


def indent(block, n):
    pad = " " * n
    return "".join((pad + line if line.strip() else line) for line in block.splitlines(True))


def main():
    walk_path, out = sys.argv[1], sys.argv[2]
    with open(walk_path, "rb") as f:
        text = f.read().decode("utf-8").replace("\r\n", "\n")
    if text.count(OLD) == 1:
        old, new = OLD, NEW
    elif text.count(indent(OLD, 4)) == 1:
        old, new = indent(OLD, 4), indent(NEW, 4)
    else:
        sys.exit("the scan of exposed is not found once (plain or marked)")
    if "state_container_to_ref_index\\get(state owner 1)" in text:
        sys.exit("the index read is already in the walk")
    text = text.replace(old, new, 1)
    target = os.path.join(out, "kernel-3", "kernel")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "walk.lm2"), "wb") as f:
        f.write(text.encode("utf-8"))
    print("written: %s (walk %d lines)" % (target, text.count("\n")))


if __name__ == "__main__":
    main()

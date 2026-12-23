#!/usr/bin/env python3
"""make_getter2.py (helper, 23 December 2026): the scope index getter finds the entry of (container, kind) through a table of 128
slots keyed by the hash of the container (Opus, 23 December: the hash of the holder's address, not a scan of 64). The first version
(the last hit first) won nothing: the profile of 23 December gave the getter 4.07 % with it, 4.01 % without. The scan's cost was the
comparison of every entry and the choice of the victim on each call.

The table holds the index of an entry plus one (0 empty); it is made again from the entries after every miss, before the made entry
is filled, so a call that the fill makes finds the entry too. The victim is chosen as before on a miss, so the entries and the state
are the same; only the look of a hit is one probe instead of a scan.

usage: make_getter2.py WALK LAYOUT OUT_FOLDER   (writes OUT_FOLDER/kernel-3/kernel/walk.lm2 and layout.lm2)
Every replacement matches the number of times given; lines are matched by content and indentation relative to an anchor.
"""
import os
import sys


def stripped(line):
    return line.strip(" ")


def indentation(line):
    return len(line) - len(line.lstrip(" "))


def find_lines(lines, text, indent):
    return [i for i, line in enumerate(lines) if stripped(line) == text and indentation(line) == indent]


def insert_after(lines, name, text, indent, new, expected=1):
    hits = find_lines(lines, text, indent)
    if len(hits) != expected:
        sys.exit("%s: expected %d anchor(s), found %d" % (name, expected, len(hits)))
    out = list(lines)
    for i in sorted(hits, reverse=True):
        out[i + 1:i + 1] = [" " * (indent + rel) + content for rel, content in new]
    print("applied: %s (%d)" % (name, expected))
    return out


def insert_before(lines, name, text, indent, new, expected=1):
    hits = find_lines(lines, text, indent)
    if len(hits) != expected:
        sys.exit("%s: expected %d anchor(s), found %d" % (name, expected, len(hits)))
    out = list(lines)
    for i in sorted(hits, reverse=True):
        out[i:i] = [" " * (indent + rel) + content for rel, content in new]
    print("applied: %s (%d)" % (name, expected))
    return out


def replace_range(lines, name, start, start_indent, end, end_indent, new, expected=1):
    starts = find_lines(lines, start, start_indent)
    if len(starts) != expected:
        sys.exit("%s: expected %d start(s), found %d" % (name, expected, len(starts)))
    out = list(lines)
    for i in sorted(starts, reverse=True):
        j = i + 1
        while j < len(out) and not (stripped(out[j]) == end and indentation(out[j]) == end_indent):
            j += 1
        if j >= len(out):
            sys.exit("%s: no end line after line %d" % (name, i + 1))
        out[i:j + 1] = [" " * (start_indent + rel) + content for rel, content in new]
    print("applied: %s (%d)" % (name, expected))
    return out


# the table is allocated with the first call (the scopes are allocated with the first call as before)
TABLE_ALLOCATE = [
    (0, "if: state\\scope_table = 0"),
    (4, "state\\scope_table := (cast: (@size_t) Memory\\count_size\\allocate(128U sizeof(size_t)))"),
    (4, "if: state\\scope_table = 0"),
    (8, "return: 0"),
    (4, "Memory\\destination_value_count\\fill(state\\scope_table, 0, 128U * sizeof(size_t))"),
]

# the look: one probe of the table by the hash of the container; a hit returns its entry, a miss chooses the victim as before
LOOK_AND_VICTIM = [
    (0, "# the entry of this container and kind is found through the table of the entries by the hash of the container: one probe, not a scan of the 64 entries"),
    (0, "slot :size_t Names\\address_to_size_t\\hash((cast: (@) container)) & 127U"),
    (0, "while: state\\scope_table[slot] != 0U"),
    (4, "hit :@ScopeIndex (state\\scopes + (state\\scope_table[slot] - 1U))"),
    (4, "if: hit\\container = container && hit\\kind = kind"),
    (8, "hit\\age := state\\scope_age"),
    (8, "if: hit\\ready = 0"),
    (12, "return: 0"),
    (8, "return: hit"),
    (4, "slot := (slot + 1U) & 127U"),
    (0, "# a miss: the victim is chosen as before, an empty entry or else the oldest"),
    (0, "victim :size_t 0U"),
    (0, "oldest :size_t (cast: (size_t) -1)"),
    (0, "at :size_t 0U"),
    (0, "while: at < 64U"),
    (4, "entry :@ScopeIndex (state\\scopes + at)"),
    (4, "if: entry\\container = 0"),
    (8, "victim := at"),
    (8, "oldest := 0U"),
    (4, "if: entry\\container != 0 && entry\\age < oldest"),
    (8, "victim := at"),
    (8, "oldest := entry\\age"),
    (4, "at := at + 1U"),
]

# the table is made again from the entries after the made one has its container, before its fill
REMAKE_TABLE = [
    (0, "# the table is made again from the entries, the made one among them, before its fill: a call that the fill makes finds it too"),
    (0, "Memory\\destination_value_count\\fill(state\\scope_table, 0, 128U * sizeof(size_t))"),
    (0, "at := 0U"),
    (0, "while: at < 64U"),
    (4, "listed :@ScopeIndex (state\\scopes + at)"),
    (4, "if: listed\\container != 0"),
    (8, "place :size_t Names\\address_to_size_t\\hash((cast: (@) listed\\container)) & 127U"),
    (8, "while: state\\scope_table[place] != 0U"),
    (12, "place := (place + 1U) & 127U"),
    (8, "state\\scope_table[place] := at + 1U"),
    (4, "at := at + 1U"),
    (0, "made\\ready := 0"),
]


def main():
    walk_in, layout_in, out = sys.argv[1:4]

    def read(path):
        with open(path, "rb") as f:
            return f.read().decode("utf-8").replace("\r\n", "\n").split("\n")

    layout = read(layout_in)
    layout = insert_after(layout, "layout: the table of the scope entries", "scope_age :size_t", 12,
                          [(0, "# the entries of the scope cache by the hash of their container: 128 slots, each the index of an entry plus one, 0 empty"),
                           (0, "scope_table :@size_t")])

    walk = read(walk_in)
    walk = insert_before(walk, "walk: the table is allocated with the first call", "state\\scope_age := state\\scope_age + 1U", 16, TABLE_ALLOCATE)
    walk = replace_range(walk, "walk: the look by the hash, then the victim as before",
                         "victim :size_t 0U", 16, "at := at + 1U", 20, LOOK_AND_VICTIM)
    walk = insert_before(walk, "walk: the table is made again after a miss", "made\\ready := 0", 16, REMAKE_TABLE[:-1])

    target = os.path.join(out, "kernel-3", "kernel")
    os.makedirs(target, exist_ok=True)
    for name, lines in (("walk", walk), ("layout", layout)):
        with open(os.path.join(target, name + ".lm2"), "wb") as f:
            f.write("\n".join(lines).encode("utf-8"))
        print("written: %s" % os.path.join(target, name + ".lm2"))


if __name__ == "__main__":
    main()

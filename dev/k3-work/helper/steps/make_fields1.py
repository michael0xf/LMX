#!/usr/bin/env python3
"""make_fields1.py (helper, 23 December 2026): the first share of the callers of the printer's field query in walk.lm2 (the table
of 23 December: found, step_modified, below, holder_at cell, advance, written_type, own). Opus's rule: where a caller needs the name
and the kind of one cell, it asks Graph cell_asked ONCE and reads asked\\name and asked\\kind; where it needs only the kind, it asks
as today; a test that the kind follows (a modifier, a name) is put before the kind, so that the kind is asked only where the other
test holds. declares_result is not here: it is a step of its own, on the index of the names of its group (after this share).

Every replacement matches the number of times given. Lines are matched by their content and their relative indentation, so the
walk may be plain or marked (the marking adds four spaces to every line of the module).

usage: make_fields1.py WALK OUT_FOLDER   (writes OUT_FOLDER/kernel-3/kernel/walk.lm2; the layout is the same as the walk's)
"""
import os
import sys

# each replacement: (name, expected count, old lines, new lines); a line is (relative indentation, content)
REPLACEMENTS = [
    ("found: the kind and the name of a cell from one question", 1,
     [(0, "slot :@@ cells + at"),
      (0, "if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame"),
      (4, "label :@KernelLmx Names\\arena_slot\\lookup(arena slot)")],
     [(0, "slot :@@ cells + at"),
      (0, "asked :c.CellAsked sys.c\\zero(c.CellAsked)"),
      (0, "Graph\\cell_asked\\fill(arena slot @asked)"),
      (0, "if: asked\\kind = Printer\\field\\frame"),
      (4, "label :@KernelLmx asked\\name")]),

    ("step_modified: the modifier test before the kind (passed_over and held)", 2,
     [(0, "if: label != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Modifiers\\arena_name_to_int\\modifier(arena label) != 0")],
     [(0, "if: label != 0 && Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame")]),

    ("below: the modifier test before the kind", 1,
     [(0, "if: label != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Modifiers\\arena_name_to_int\\modifier(arena label) != 0")],
     [(0, "if: label != 0 && Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame")]),

    ("holder_at cell: the modifier test before the kind", 1,
     [(0, "if: label != 0 && label != name && Printer\\arena_place\\field(arena slots + at) = Printer\\field\\frame && Modifiers\\arena_name_to_int\\modifier(arena label) != 0")],
     [(0, "if: label != 0 && label != name && Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Printer\\arena_place\\field(arena slots + at) = Printer\\field\\frame")]),

    ("holder_at cell, the os branches: the name and the kind of a branch from one question", 1,
     [(0, "branch_name :@KernelLmx Names\\arena_slot\\lookup(arena os_branches + branch)"),
      (0, "if: branch_name != 0 && Printer\\arena_place\\field(arena os_branches + branch) = Printer\\field\\frame")],
     [(0, "branch_cell :@@ (os_branches + branch)"),
      (0, "asked :c.CellAsked sys.c\\zero(c.CellAsked)"),
      (0, "Graph\\cell_asked\\fill(arena branch_cell @asked)"),
      (0, "branch_name :@KernelLmx asked\\name"),
      (0, "if: branch_name != 0 && asked\\kind = Printer\\field\\frame")]),

    ("advance: the name of the step and its kind from one question", 1,
     [(0, "name :@KernelLmx Names\\arena_slot\\lookup(arena step)"),
      (0, "if: state\\sys_name != 0"),
      (4, "name := state\\sys_name"),
      (4, "state\\sys_name := 0"),
      (0, "if: name = 0"),
      (4, "return: Walk\\state_form_to_int\\note(state \"path_noname\")"),
      (0, "field :int Printer\\arena_place\\field(arena step)")],
     [(0, "asked :c.CellAsked sys.c\\zero(c.CellAsked)"),
      (0, "Graph\\cell_asked\\fill(arena step @asked)"),
      (0, "name :@KernelLmx asked\\name"),
      (0, "if: state\\sys_name != 0"),
      (4, "name := state\\sys_name"),
      (4, "state\\sys_name := 0"),
      (0, "if: name = 0"),
      (4, "return: Walk\\state_form_to_int\\note(state \"path_noname\")"),
      (0, "field :int asked\\kind")]),

    ("written_type: the kind of the wanted cell asked once", 1,
     [(0, "held_type :@KernelLmx 0"),
      (0, "if: Printer\\arena_place\\field(arena state\\want_cell) = Printer\\field\\record")],
     [(0, "asked :c.CellAsked sys.c\\zero(c.CellAsked)"),
      (0, "Graph\\cell_asked\\fill(arena state\\want_cell @asked)"),
      (0, "held_type :@KernelLmx 0"),
      (0, "if: asked\\kind = Printer\\field\\record")]),

    ("written_type: the second kind of the same cell", 1,
     [(0, "held_kind :int Printer\\arena_place\\field(arena state\\want_cell)")],
     [(0, "held_kind :int asked\\kind")]),

    ("own: the head of the block cell before the kind", 1,
     [(0, "if: Printer\\arena_place\\field(arena owned + block_at) = Printer\\field\\frame && head != 0 && Printer\\arena_name_word\\equals(arena head \"context\") != 0")],
     [(0, "if: head != 0 && Printer\\arena_name_word\\equals(arena head \"context\") != 0 && Printer\\arena_place\\field(arena owned + block_at) = Printer\\field\\frame")]),
]


def stripped(line):
    return line.strip(" ")


def indentation(line):
    return len(line) - len(line.lstrip(" "))


def find_block(lines, old):
    """the positions where the old lines match by content and by relative indentation"""
    hits = []
    width = len(old)
    for i in range(len(lines) - width + 1):
        base = indentation(lines[i]) - old[0][0]
        if base < 0:
            continue
        good = True
        for k, (rel, content) in enumerate(old):
            line = lines[i + k]
            if stripped(line) != content or indentation(line) != base + rel:
                good = False
                break
        if good:
            hits.append((i, base))
    return hits


def apply(lines, name, expected, old, new):
    hits = find_block(lines, old)
    if len(hits) != expected:
        sys.exit("%s: expected %d match(es), found %d" % (name, expected, len(hits)))
    out = list(lines)
    # replace from the last match to the first, so that the positions stay right
    for i, base in sorted(hits, reverse=True):
        block = [" " * (base + rel) + content for rel, content in new]
        out[i:i + len(old)] = block
    return out


def main():
    walk_path, out = sys.argv[1], sys.argv[2]
    with open(walk_path, "rb") as f:
        text = f.read().decode("utf-8").replace("\r\n", "\n")
    lines = text.split("\n")
    for name, expected, old, new in REPLACEMENTS:
        lines = apply(lines, name, expected, old, new)
        print("applied: %s (%d)" % (name, expected))
    text = "\n".join(lines)
    target = os.path.join(out, "kernel-3", "kernel")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "walk.lm2"), "wb") as f:
        f.write(text.encode("utf-8"))
    print("written: %s (walk %d lines)" % (target, text.count("\n")))


if __name__ == "__main__":
    main()

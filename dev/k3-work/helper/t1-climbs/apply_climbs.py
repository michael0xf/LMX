#!/usr/bin/env python3
# apply_climbs.py TREE (helper, 29 December 2026; the rotation of the pure climbs to the root, for fifth's T1 form, after apply_t1form.py).
# A pure climb is a loop of exactly two lines: `while: V != 0 && V\parent != 0` (or `while: V\parent != 0`) and its one body line `V := V\parent`.
# It climbs to the top of the chain. The rotation replaces the two lines by ONE line at the same indentation:
#     V := Walk\arena_cell_to_ref_lmx\unit_root(ARENA V)
# which answers the same top, except where the top is the root behind the unit's own (fifth's rule: the unit's root). A climb with any other
# condition (a level stop such as Walk\arena_rooted_to_int\module_level, a modifier, a flag) is NOT a root climb and is not touched.
# The fifteen targets are the rows of finder's ROOT-CLIMBS-232 (verified yes, loop_up_to_top) that are pure, minus fifth's three (gathered, elsewhere,
# looked_for, already rotated by apply_t1form.py). Each target must match exactly once in its method group; otherwise the script stops, writes nothing.
import io
import os
import sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")
CALL = r"Walk\arena_cell_to_ref_lmx\unit_root"

TARGETS = [
    ("walk.lm2", "state_group_name_to_ref_char", r"top_level\parent != 0", r"state\arena"),
    ("walk.lm2", "state_node_size_size_to_int_reach", r"top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_slot_name_to_ref_lmx", r"top != 0 && top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_kernel_word_to_int", r"top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_name_to_ref_lmx", r"top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_sys_to_ref_lmx", r"top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_text_to_ref_lmx", r"top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_text_text_to_ref_lmx", r"top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_text_text_text_to_ref_lmx", r"top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_dotted_to_int", r"top\parent != 0", r"state\arena"),
    ("walk.lm2", "state_owner_text_size_to_int", r"start != 0 && start\parent != 0", r"state\arena"),
    ("walk.lm2", "state_slot_serial_answer_indent_text_to_int", r"here != 0 && here\parent != 0", r"state\arena"),
    ("unit.lm2", "arena_entries_methods_tests_lines_to_ref_state", r"top != 0 && top\parent != 0", "arena"),
    ("unit.lm2", "state_to_int_fields", r"program_top != 0 && program_top\parent != 0", r"state\arena"),
    ("unit.lm2", "state_to_int_fields", r"top != 0 && top\parent != 0", r"state\arena"),
]


def indent(s):
    return len(s) - len(s.lstrip(" "))


def read(path):
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    return raw.replace("\r\n", "\n").split("\n"), nl


def store(path, lines, nl):
    io.open(path, "w", encoding="utf-8", newline="").write("\n".join(lines).replace("\n", nl))


def next_code(lines, k):
    # the index of the next non-empty line after k (or len(lines))
    k += 1
    while k < len(lines) and lines[k].strip() == "":
        k += 1
    return k


# the rotation is written after fifth's form: the climb's own method must exist in walk.lm2
walk_lines, _ = read(os.path.join(kernel, "walk.lm2"))
if sum(1 for ln in walk_lines if ln.strip() == "arena_cell_to_ref_lmx:") != 1 or sum(1 for ln in walk_lines if ln.strip() == "unit_root:") != 1:
    sys.exit("apply_climbs: the method Walk\\arena_cell_to_ref_lmx\\unit_root is missing; run fifth's apply_t1form.py first")

done = 0
for name, group, cond, arena in TARGETS:
    path = os.path.join(kernel, name)
    lines, nl = read(path)
    heads = [k for k, ln in enumerate(lines) if ln.strip() == group + ":"]
    if len(heads) != 1:
        sys.exit("apply_climbs: %s: group %s has %d headers (one needed)" % (name, group, len(heads)))
    h = heads[0]
    hind = indent(lines[h])
    end = h + 1
    while end < len(lines) and (lines[end].strip() == "" or indent(lines[end]) > hind):
        end += 1
    var = cond.split(" ")[0].split("\\")[0]
    body = var + r" := " + var + r"\parent"
    found = []
    for k in range(h + 1, end):
        if lines[k].strip() != "while: " + cond:
            continue
        if k + 1 >= end or lines[k + 1].strip() != body or indent(lines[k + 1]) <= indent(lines[k]):
            continue
        after = next_code(lines, k + 1)
        if after < len(lines) and indent(lines[after]) > indent(lines[k]):
            continue
        found.append(k)
    if len(found) != 1:
        sys.exit("apply_climbs: %s %s: %d matches of `while: %s` (one needed); nothing written" % (name, group, len(found), cond))
    k = found[0]
    ind = " " * indent(lines[k])
    new = ind + var + " := " + CALL + "(" + arena + " " + var + ")"
    lines[k:k + 2] = [new]
    store(path, lines, nl)
    done += 1
    print("OK %s:%d %s: %s" % (name, k + 1, group, new.strip()))

print("apply_climbs: %d of %d climbs rotated" % (done, len(TARGETS)))

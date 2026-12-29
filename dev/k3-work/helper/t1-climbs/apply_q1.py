#!/usr/bin/env python3
# apply_q1.py TREE (helper, 29 December 2026): fifth's Q1 (dev/k3-work/fifth/t1/VERDICT-ROOTS.md, the comparisons of a parent with a node), over fifth's
# apply_t1form.py, on refs/opus/232F after apply_s1 and apply_texts. The rule of the verdict: `x\parent != h` (a member of a level is not h) becomes
#     x\parent != h && (Walk\arena_cell_to_int\top_level(A x) = 0 || Walk\arena_cell_to_ref_lmx\unit_root(A x) != h)
# A being the arena of the place (the walk's state\arena, the interpreter's state\arena, the writer's local arena, the post's local arena). The five places:
# walk met_text\cell (called), writer told (child), interpreter_post row (first), interpreter eached (leading, holder), interpreter step_list (leading, code).
# Each old text must occur exactly once in its file; otherwise nothing is written. The climbs keep their `x != 0` on the left, as they stand.
import io
import os
import sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(name, text, nl):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, where):
    n = text.count(old)
    if n != 1:
        raise SystemExit("apply_q1: %s: %d occurrences of %r (one needed); nothing written" % (where, n, old[:90]))
    return text.replace(old, new)


# the two methods of fifth's pair must exist in walk.lm2 (apply_t1form.py ran first)
walk_text, _ = load("walk.lm2")
for label in ("arena_cell_to_ref_lmx:", "arena_cell_to_int:", "unit_root:", "top_level:"):
    if walk_text.count("\n" + "        " + label + "\n") != 1 and walk_text.count("\n            " + label + "\n") != 1:
        raise SystemExit("apply_q1: the method %s is missing in walk.lm2; run fifth's apply_t1form.py first" % label)

UNIT_ROOT = "Walk\\arena_cell_to_ref_lmx\\unit_root"
TOP_LEVEL = "Walk\\arena_cell_to_int\\top_level"


def q1(a, x, h):
    # x\parent != h, made member-of-level aware: the rule of the verdict, A the arena expression
    return "%s\\parent != %s && (%s(%s %s) = 0 || %s(%s %s) != %s)" % (x, h, TOP_LEVEL, a, x, UNIT_ROOT, a, x, h)


def member(a, x, h):
    # x\parent = h, made member-of-level aware (fifth's Q1 for the equalities): (x\parent = h || (top_level(A x) != 0 && unit_root(A x) = h))
    return "(%s\\parent = %s || (%s(%s %s) != 0 && %s(%s %s) = %s))" % (x, h, TOP_LEVEL, a, x, UNIT_ROOT, a, x, h)


# (file, old, new) of each place; the new text is the old one with the comparison replaced. Twelve places: five of the first list, seven of fifth's
# second list (walk: declared_below, declared_else, owned, given, reaches, passed, spot).
PLACES = [
    ("walk.lm2",
     "if: called != 0 && (called\\parent != state\\group || Walk\\state_holder_to_int\\holds_code(state called) = 0)",
     "if: called != 0 && ((" + q1("state\\arena", "called", "state\\group") + ") || Walk\\state_holder_to_int\\holds_code(state called) = 0)"),
    ("writer.lm2",
     "if: word = 0 || child\\parent != root",
     "if: word = 0 || (" + q1("arena", "child", "root") + ")"),
    ("interpreter_post.lm2",
     "if: first = 0 || first\\parent != root",
     "if: first = 0 || (" + q1("arena", "first", "root") + ")"),
    ("interpreter.lm2",
     "while: leading != 0 && leading\\parent != holder",
     "while: leading != 0 && (" + q1("state\\arena", "leading", "holder") + ")"),
    ("interpreter.lm2",
     "while: leading != 0 && leading\\parent != code",
     "while: leading != 0 && (" + q1("state\\arena", "leading", "code") + ")"),
    ("walk.lm2",
     "if: inner\\parent = level && Walk\\arena_level_name_to_int\\declared_below(arena inner name) != 0",
     "if: " + member("arena", "inner", "level") + " && Walk\\arena_level_name_to_int\\declared_below(arena inner name) != 0"),
    ("walk.lm2",
     "if: inner\\parent = level && Walk\\arena_level_name_slot_to_int\\declared_else(arena inner name slot) != 0",
     "if: " + member("arena", "inner", "level") + " && Walk\\arena_level_name_slot_to_int\\declared_else(arena inner name slot) != 0"),
    ("walk.lm2",
     "if: inner\\parent = node",
     "if: " + member("arena", "inner", "node")),
    ("walk.lm2",
     "if: called\\parent != state\\reads_owner || length(call_node) = 0U",
     "if: (" + q1("state\\arena", "called", "state\\reads_owner") + ") || length(call_node) = 0U"),
    ("walk.lm2",
     "if: called\\parent != state\\reads_owner\n",
     "if: (" + q1("state\\arena", "called", "state\\reads_owner") + ")\n"),
    ("walk.lm2",
     "reading\\parent != owner",
     "(" + q1("state\\arena", "reading", "owner") + ")"),
    ("walk.lm2",
     "holding != owner && holding\\parent = owner",
     "holding != owner && " + member("arena", "holding", "owner")),
]

# all places are checked first; the files are written only when every one of them matches exactly once
texts = {}
for name, old, new in PLACES:
    if name not in texts:
        texts[name] = load(name)
    text, nl = texts[name]
    texts[name] = (one(text, old, new, name), nl)
for name, (text, nl) in texts.items():
    store(name, text, nl)
print("apply_q1: %d comparisons turned in %d files (Q1 of the verdict)" % (len(PLACES), len(texts)))

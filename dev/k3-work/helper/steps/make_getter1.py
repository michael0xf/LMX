#!/usr/bin/env python3
"""make_getter1.py (helper, 23 December 2026): the scope index getter (Walk state_container_to_ref_index get) tests the entry
of the last hit of its kind FIRST. The profile of 23 December (sampler, main-own.tar): the getter's scan over the 64 entries of
the cache is 4.0 % of the time, most of it on the comparison of each entry's container. The entries are unique by container and
kind (an entry is made only where the scan found none), so the entry tested first is the one the scan would return: the answer
and the state are the same; a hit at the last entry costs one comparison. Two fields are added to the state in layout.lm2
(scope_last_0 for kind 0, scope_last_1 for every other kind): the index of the last hit of each.

usage: make_getter1.py WALK LAYOUT OUT_FOLDER   (writes OUT_FOLDER/kernel-3/kernel/walk.lm2 and layout.lm2)
Every replacement matches the number of times given; lines are matched by content and relative indentation (marked or plain).
"""
import os
import sys

REPLACEMENTS = [
    ("layout: the last hit of each kind", "layout", 1,
     [(0, "scope_age :size_t")],
     [(0, "scope_age :size_t"),
      (0, "# the index of the entry of the last hit, of kind 0 and of the other kinds: the getter tests it first"),
      (0, "scope_last_0 :size_t"),
      (0, "scope_last_1 :size_t")]),

    ("walk: the entry of the last hit of the kind tested before the scan", "walk", 1,
     [(0, "state\\scope_age := state\\scope_age + 1U"),
      (0, "victim :size_t 0U"),
      (0, "oldest :size_t (cast: (size_t) -1)"),
      (0, "at :size_t 0U"),
      (0, "while: at < 64U"),
      (4, "entry :@ScopeIndex (state\\scopes + at)"),
      (4, "if: entry\\container = container && entry\\kind = kind"),
      (8, "entry\\age := state\\scope_age"),
      (8, "if: entry\\ready = 0"),
      (12, "return: 0"),
      (8, "return: entry")],
     [(0, "state\\scope_age := state\\scope_age + 1U"),
      (0, "# the entry of the last hit of this kind is tested first: the entries are unique by container and kind, so it is the entry the scan gives"),
      (0, "last :size_t state\\scope_last_1"),
      (0, "if: kind = 0"),
      (4, "last := state\\scope_last_0"),
      (0, "first :@ScopeIndex (state\\scopes + last)"),
      (0, "if: first\\container = container && first\\kind = kind"),
      (4, "first\\age := state\\scope_age"),
      (4, "if: first\\ready = 0"),
      (8, "return: 0"),
      (4, "return: first"),
      (0, "victim :size_t 0U"),
      (0, "oldest :size_t (cast: (size_t) -1)"),
      (0, "at :size_t 0U"),
      (0, "while: at < 64U"),
      (4, "entry :@ScopeIndex (state\\scopes + at)"),
      (4, "if: entry\\container = container && entry\\kind = kind"),
      (8, "entry\\age := state\\scope_age"),
      (8, "if: kind = 0"),
      (12, "state\\scope_last_0 := at"),
      (8, "else:"),
      (12, "state\\scope_last_1 := at"),
      (8, "if: entry\\ready = 0"),
      (12, "return: 0"),
      (8, "return: entry")]),
]


def stripped(line):
    return line.strip(" ")


def indentation(line):
    return len(line) - len(line.lstrip(" "))


def find_block(lines, old):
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
    for i, base in sorted(hits, reverse=True):
        out[i:i + len(old)] = [" " * (base + rel) + content for rel, content in new]
    return out


def main():
    walk_path, layout_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
    files = {}
    for key, path in (("walk", walk_path), ("layout", layout_path)):
        with open(path, "rb") as f:
            files[key] = f.read().decode("utf-8").replace("\r\n", "\n").split("\n")
    for name, key, expected, old, new in REPLACEMENTS:
        files[key] = apply(files[key], name, expected, old, new)
        print("applied: %s (%d)" % (name, expected))
    target = os.path.join(out, "kernel-3", "kernel")
    os.makedirs(target, exist_ok=True)
    for key in ("walk", "layout"):
        with open(os.path.join(target, key + ".lm2"), "wb") as f:
            f.write("\n".join(files[key]).encode("utf-8"))
        print("written: %s" % os.path.join(target, key + ".lm2"))


if __name__ == "__main__":
    main()

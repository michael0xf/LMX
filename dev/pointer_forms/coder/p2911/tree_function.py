"""Compare two `-- p0` tree dumps of one module by the names of their top-level definitions.

    python -I -B tree_function.py TREE.head.txt TREE.new.txt [NAME ...]

coder, 4 December 2026. A lead's reading tool. The tree dump of `graph_trans-prod.exe 0 entry 0 -- p0 FILE` is
indented two spaces per level; a top-level item starts at two spaces and is `frame head="fn|sub|..."` followed by the
name of the definition as its first atom. Every top-level item is keyed by that first atom (the name it defines or
declares); the two dumps are compared by key, not by position. Without NAME the script prints the counts, the keys
only in one dump, and the keys whose subtree differs. With NAME arguments it prints SAME or DIFFERENT for each and the
first lines of the difference.
"""
import difflib
import sys
from pathlib import Path


def items(path):
    tree = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    blocks, start = [], None
    for index, line in enumerate(tree):
        if line.strip() and len(line) - len(line.lstrip(" ")) == 2:
            if start is not None:
                blocks.append(tree[start:index])
            start = index
    if start is not None:
        blocks.append(tree[start:])
    keyed, order = {}, []
    for block in blocks:
        key = block[0].strip()
        for line in block[1:]:
            if line.strip().startswith('atom "'):
                key = line.strip()[6:].rstrip('"')
                break
        order.append(key)
        keyed.setdefault(key, []).append("\n".join(block))
    return order, keyed


def main():
    rest = sys.argv[1:]
    if len(rest) < 2:
        raise SystemExit(__doc__)
    a_order, a = items(rest[0])
    b_order, b = items(rest[1])
    if len(rest) == 2:
        print(f"top-level items: head {len(a_order)} ({len(a)} keys), new {len(b_order)} ({len(b)} keys)")
        only_a = sorted(a.keys() - b.keys())
        only_b = sorted(b.keys() - a.keys())
        print(f"keys only in the head dump: {len(only_a)}")
        for key in only_a[:30]:
            print(f"  - {key}")
        print(f"keys only in the new dump: {len(only_b)}")
        for key in only_b[:30]:
            print(f"  + {key}")
        changed = [key for key in b_order if key in a and a[key] != b[key]]
        print(f"keys whose subtree differs: {len(changed)}")
        for key in changed[:60]:
            old_lines = sum(text.count("\n") for text in a[key]) + len(a[key])
            new_lines = sum(text.count("\n") for text in b[key]) + len(b[key])
            print(f"  ~ {key}  ({old_lines} -> {new_lines} lines)")
        moved = [key for key in b_order if key in a_order and a_order.index(key) != b_order.index(key)]
        print(f"order of the common keys kept: {'yes' if not moved else 'no (' + str(len(moved)) + ' moved)'}")
        return 0
    for name in rest[2:]:
        x, y = a.get(name), b.get(name)
        if not x or not y:
            print(f"{name}: MISSING in one dump (head {bool(x)}, new {bool(y)})")
            continue
        same = x == y
        print(f"{name}: {'SAME' if same else 'DIFFERENT'} ({len(x[0].splitlines())} -> {len(y[0].splitlines())} lines)")
        if not same:
            for line in list(difflib.unified_diff(x[0].splitlines(), y[0].splitlines(), lineterm="", n=1))[:40]:
                print("    " + line[:200])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

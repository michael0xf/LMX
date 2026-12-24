#!/usr/bin/env python3
# dev/k3-work/mac-haiku/acceptance/compare_columns.py (mac-haiku, for examples, 24 December 2026): two run outputs of examples' programs
# (lines `name VALUE`, `name REFUSED <code>: <words>`, or another outcome line), compared program by program: the count of each outcome in
# each run, the transitions (the outcome in the base run -> the outcome in the new run), and the programs whose outcome or refusal text changed.
# A program missing from a run is `absent`. A header line `examples on commit ...` is skipped.
#   python3 -B dev/k3-work/mac-haiku/acceptance/compare_columns.py <base run.out> <new run.out>
import collections
import re
import sys


def read(path):
    """name -> (class, detail): class VALUE, a refusal code (15, 11, ...), or other; detail is the words or the rest of the line."""
    out = {}
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if not line.strip() or line.startswith("examples on commit"):
                continue
            parts = line.split(" ", 2)
            if len(parts) < 2:
                continue
            name, tag = parts[0], parts[1]
            if tag == "VALUE":
                out[name] = ("VALUE", "")
            elif tag == "REFUSED":
                rest = parts[2] if len(parts) > 2 else ""
                m = re.match(r"(\d+):\s*(.*)$", rest)
                if m:
                    out[name] = (m.group(1), m.group(2).strip())
                else:
                    out[name] = ("refused", rest.strip())
            else:
                out[name] = ("other", line.split(" ", 1)[1])
    return out


def summary(label, path, runs):
    tally = collections.Counter(cls for cls, _ in runs.values())
    order = ["VALUE", "15", "11"]
    rest = sorted(k for k in tally if k not in order and k != "absent")
    parts = [f"{k} {tally[k]}" for k in order + rest if tally[k]]
    print(f"{label} {path}: {len(runs)} programs: " + ", ".join(parts))


def main(base_path, new_path):
    base, new = read(base_path), read(new_path)
    names = sorted(set(base) | set(new))
    summary("base:", base_path, base)
    summary("new: ", new_path, new)
    transitions = collections.defaultdict(list)
    same_class_changed = []
    unchanged = 0
    for name in names:
        b = base.get(name, ("absent", ""))
        n = new.get(name, ("absent", ""))
        if b == n:
            unchanged += 1
        elif b[0] != n[0]:
            transitions[(b[0], n[0])].append(name)
        else:
            same_class_changed.append((name, b[1], n[1]))
    print(f"unchanged: {unchanged} of {len(names)} programs")
    print("transitions (base -> new), by count:")
    for (bc, nc), group in sorted(transitions.items(), key=lambda kv: -len(kv[1])):
        print(f"  {bc} -> {nc}: {len(group)}: {' '.join(group)}")
    print(f"same class, the words changed: {len(same_class_changed)}")
    for name, bw, nw in same_class_changed:
        print(f"  {name}:")
        print(f"      base: {bw}")
        print(f"      new:  {nw}")
    print("the changed programs, with both outcomes:")
    for (bc, nc), group in sorted(transitions.items(), key=lambda kv: -len(kv[1])):
        for name in group:
            print(f"  {name}: {bc} {base.get(name, ('absent', ''))[1][:90]!r} -> {nc} {new.get(name, ('absent', ''))[1][:90]!r}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: compare_columns.py <base run.out> <new run.out>")
    main(sys.argv[1], sys.argv[2])

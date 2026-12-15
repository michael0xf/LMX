# Duplicate declarations of one identifier inside one generated C function (legal in C only when the second is in a
# nested block: it shadows the first). Counts them per file and prints the functions where the two files disagree.
#   python -I dup_decls.py BASE_C NEW_C
import io
import re
import sys

DECL = re.compile(r"^\s+[A-Za-z_][A-Za-z_0-9]*(?:\s*\*+)?\s+(l2_[A-Za-z_0-9]+)\s*(?:=|;|\[)")


def duplicates(path):
    lines = io.open(path, encoding="utf-8", errors="replace").read().split("\n")
    result = {}
    current, depth, seen = None, 0, {}
    inside = False
    for line in lines:
        if current is None:
            m = re.match(r"^[A-Za-z_][A-Za-z_0-9 *]*\b(l2_m\d+)\(", line)
            if m and not line.rstrip().endswith(";"):
                current, depth, seen, inside = m.group(1), 0, {}, False
            continue
        m = DECL.match(line)
        if m:
            seen[m.group(1)] = seen.get(m.group(1), 0) + 1
        if "{" in line:
            inside = True
        depth += line.count("{") - line.count("}")
        if inside and depth <= 0:
            result[current] = sorted((n, c) for n, c in seen.items() if c > 1)
            current = None
    return result


def main():
    a, b = duplicates(sys.argv[1]), duplicates(sys.argv[2])
    ta = sum(len(v) for v in a.values())
    tb = sum(len(v) for v in b.values())
    print("duplicated identifiers: base %d | new %d" % (ta, tb))
    shown = 0
    for name in sorted(set(a) | set(b), key=lambda n: int(n[4:])):
        if a.get(name) != b.get(name):
            print("== %s: base %s | new %s" % (name, a.get(name, [])[:4], b.get(name, [])[:6]))
            shown += 1
            if shown >= 12:
                break


if __name__ == "__main__":
    main()

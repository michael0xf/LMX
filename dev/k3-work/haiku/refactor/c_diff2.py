# c_diff2.py BASE_C VAR_C (haiku, 24 December 2026): compares two products' C by function NAME and BODY, so a definition that only moved is not a change.
# It also compares the entries of the native rows table as sets (their order follows the order of the definitions).
import re, sys

HEAD = re.compile(r'^static [^;]*?\b(l_[A-Za-z0-9_]+)\s*\(')

def functions(path):
    lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    out, i, n = {}, 0, len(lines)
    while i < n:
        m = HEAD.match(lines[i])
        if m and not lines[i].rstrip().endswith(";"):
            name = m.group(1)
            j = i
            while j < n and lines[j] != "}":
                j += 1
            out[name] = "\n".join(lines[i:j + 1])
            i = j + 1
        else:
            i += 1
    return out

def native_entries(path):
    for line in open(path, encoding="utf-8", errors="replace"):
        if line.startswith("static const lm_native_row lm_native_rows"):
            return line.split("}, {")
    return []

a, b = functions(sys.argv[1]), functions(sys.argv[2])
print("functions: base %d, variant %d" % (len(a), len(b)))
print("only in base:", sorted(set(a) - set(b)))
print("only in variant:", sorted(set(b) - set(a)))
print("changed bodies:", sorted(k for k in set(a) & set(b) if a[k] != b[k]))
ea, eb = native_entries(sys.argv[1]), native_entries(sys.argv[2])
sa, sb = set(ea), set(eb)
print("native rows: base %d entries, variant %d; only base %d, only variant %d" % (len(ea), len(eb), len(sa - sb), len(sb - sa)))
for e in sorted(sa - sb)[:4]:
    print("  base only:", e[:150])
for e in sorted(sb - sa)[:4]:
    print("  variant only:", e[:150])

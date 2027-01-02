# the TRANSLATOR's path expressions in the C: every outermost expression of owner_index_to_ref_read / owner_above_to_ref_up that stands on lm0_graph; is it compared
# (inside an owner_place_to_ref_same) and, if not, by what shape. covered.py lmx.c
import sys, re, collections
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
c = collections.Counter(); ex = {}
for line in s.split("\n"):
    if line.startswith("static ") or line.startswith("/*") or "lm0_graph" not in line: continue
    t = re.sub(r'"(\\.|[^"\\])*"', '""', line)
    for m in re.finditer(r"l_Records_owner_(?:index_to_ref_read|above_to_ref_up)_[0-9a-f]+\(", t):
        before = t[:m.start()]
        # outermost only: not directly an argument of another path call
        if re.search(r"l_Records_owner_(?:index_to_ref_read|above_to_ref_up)_[0-9a-f]+\((?:\(\(KernelLmx \*\))?$", before): continue
        depth = 0; i = m.end() - 1
        while i < len(t):
            if t[i] == "(": depth += 1
            elif t[i] == ")":
                depth -= 1
                if depth == 0: break
            i += 1
        expr = t[m.start():i + 1]
        if "lm0_graph" not in expr: continue
        outer = re.search(r"owner_place_to_ref_same_[0-9a-f]+\((?:\(\(KernelLmx \*\))?$", before) is not None
        idx = "index_to_ref_read" in expr
        cons = re.findall(r"(l_Records_[a-z_]+?)_[0-9a-f]{16}\(", before[-140:])
        by = cons[-1] if cons else "?"
        k = ("compared" if outer else "NOT compared: " + ("cells from the root/parent, in " + by if idx else "a climb alone, read by " + by))
        c[k] += 1; ex.setdefault(k, (before[-90:] + expr[:120]))
print("path expressions of the translator:", sum(c.values()))
for k, v in c.most_common(): print("%5d %s" % (v, k)); print("      e.g.", re.sub(r"_[0-9a-f]{16}", "", ex[k])[:230])

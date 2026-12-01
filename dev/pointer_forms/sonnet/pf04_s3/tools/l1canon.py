"""Full-text L1 diff with every generated temporary named by its place in the source graph (no translator).
Each `l2_rwN` becomes RW<path> (root index plus the slot path from the root); each `l2_ids[N]U` becomes ID<text>. Renumbering
disappears; what is left is a real change of content. A removed or added node shows up as its own lines.
    python -I -B l1canon.py BASE NEW"""
import difflib
import re
import sys
from pathlib import Path

ROW = re.compile(r"\s+@: Lmx (l2_rw\d+) (.*)$")
SYM = re.compile(r"\s+@: void (l2_rw\d+) 0$")
STORE = re.compile(r"\s+if: lmx_arena_ref_store\(l2_program_arena, (l2_rw\d+), (\d+)U, \(cast: \(@: void\) (l2_rw\d+)\)\)")
PARENT = re.compile(r"(?:lmx_walk_frame_profiled|lmx_walk_plain_profiled)\(l2_program_arena, (l2_rw\d+),")
IDROW = re.compile(r'\s+l2_ids_table\[(\d+)U\]: lmx_ids_code\("((?:[^"\\]|\\.)*)", \d+U\)')


def canon(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    lines = text.split("\n")
    order, stores, ids = [], [], {}
    for l in lines:
        m = ROW.match(l) or SYM.match(l)
        if m:
            order.append(m.group(1))
            continue
        m = STORE.match(l)
        if m:
            stores.append((m.group(1), int(m.group(2)), m.group(3)))
            continue
        m = IDROW.match(l)
        if m:
            ids[m.group(1)] = m.group(2)
    child_of = {}
    for pa, k, c in stores:
        child_of.setdefault(pa, {})[k] = c
    attached = {c for pa, k, c in stores}
    label = {}

    def walk(v, p):
        label[v] = p
        for k, c in sorted(child_of.get(v, {}).items()):
            walk(c, "%s.%d" % (p, k))

    r = 0
    for v in order:
        if v not in attached:
            walk(v, "R%d" % r)
            r += 1
    out = []
    for l in lines:
        l = re.sub(r"l2_rw(\d+)", lambda m: "RW<%s>" % label.get("l2_rw" + m.group(1), "?" + m.group(1)), l)
        l = re.sub(r"l2_ids\[(\d+)U\]", lambda m: "ID<%s>" % ids.get(m.group(1), "?"), l)
        out.append(l)
    return out


a, b = canon(sys.argv[1]), canon(sys.argv[2])
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
print("lines", len(a), len(b), "differing hunks", len(ops))
for tag, i1, i2, j1, j2 in ops:
    print("--- %s base[%d:%d] new[%d:%d]" % (tag, i1 + 1, i2, j1 + 1, j2))
    for l in a[i1:i2]:
        print("-", l.strip()[:230])
    for l in b[j1:j2]:
        print("+", l.strip()[:230])

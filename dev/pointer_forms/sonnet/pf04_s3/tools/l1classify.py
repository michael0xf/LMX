"""Classify every differing line of a base/new L1 pair of the 3b class (no translator).
Canonical text as in l1canon.py (temporaries named by their place in the source graph, ids by their text). A site is a node
that is a Frame `@..` over `void` in base and the symbol `@..` in new. Allowed differing lines:
  (a) a line of a node row that exists only in base (the Frame's Structure and the symbol `void`) or whose node kind changes at the
      site (Frame row -> symbol row): the row, its `if: RW<..> = 0` check, memset/name_set/ref_store lines, and the `return: 1` that each
      such `if:` carries;
  (b) the ids table: new == base without the interned `void` entries (counted), and the `calloc` size.
Anything else is printed as DEFECT.
    python -I -B l1classify.py BASE NEW"""
import difflib
import re
import sys
from pathlib import Path

ROW = re.compile(r"\s+@: Lmx (l2_rw\d+) (.*)$")
SYM = re.compile(r"\s+@: void (l2_rw\d+) 0$")
STORE = re.compile(r"\s+if: lmx_arena_ref_store\(l2_program_arena, (l2_rw\d+), (\d+)U, \(cast: \(@: void\) (l2_rw\d+)\)\)")
IDROW = re.compile(r'\s+l2_ids_table\[(\d+)U\]: lmx_ids_code\("((?:[^"\\]|\\.)*)", \d+U\)')
FRAME = re.compile(r"lmx_walk_frame_profiled\(l2_program_arena, (l2_rw\d+), c\.(LMX_WALK_OP_\w+), (\d+)U")
PLAIN = re.compile(r"lmx_walk_plain_profiled\(l2_program_arena, (l2_rw\d+), (\d+)U")
NAMESET = re.compile(r"lmx_source_name_set\(l2_program_arena, \(cast: \(@: void\) (l2_rw\d+)\), l2_ids\[(\d+)U\]\)")


def parse(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    lines = text.split("\n")
    order, stores, ids, kind, name = [], [], {}, {}, {}
    for l in lines:
        m = ROW.match(l)
        if m:
            v, init = m.groups()
            order.append(v)
            f = FRAME.match(init)
            if f:
                kind[v] = "frame/%s/%s" % (f.group(2), f.group(3))
            elif PLAIN.match(init):
                kind[v] = "plain/" + PLAIN.match(init).group(2)
            else:
                kind[v] = "source"
            continue
        m = SYM.match(l)
        if m:
            order.append(m.group(1))
            kind[m.group(1)] = "symbol"
            continue
        m = STORE.match(l)
        if m:
            stores.append((m.group(1), int(m.group(2)), m.group(3)))
            continue
        m = IDROW.match(l)
        if m:
            ids[m.group(1)] = m.group(2)
    for l in lines:
        m = NAMESET.search(l)
        if m and "if: lmx_source_name_set" in l:
            name[m.group(1)] = ids.get(m.group(2), "?")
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
    return lines, label, kind, name, ids


def canon(lines, label, ids):
    out = []
    rank = {}
    for l in lines:
        for m in re.finditer(r"l2_rwp(\d+)", l):
            rank.setdefault(m.group(1), len(rank))
    for l in lines:
        l = re.sub(r"l2_rwp(\d+)", lambda m: "RWP#%d" % rank[m.group(1)], l)
        l = re.sub(r"l2_rw(\d+)", lambda m: "RW<%s>" % label.get("l2_rw" + m.group(1), "?" + m.group(1)), l)
        l = re.sub(r"l2_ids\[(\d+)U\]", lambda m: "ID<%s>" % ids.get(m.group(1), "?"), l)
        out.append(l)
    return out


bl, blab, bkind, bname, bids = parse(sys.argv[1])
nl, nlab, nkind, nname, nids = parse(sys.argv[2])
b_by = {blab[v]: (bkind[v], bname.get(v)) for v in blab}
n_by = {nlab[v]: (nkind[v], nname.get(v)) for v in nlab}
removed = {p for p in b_by if p not in n_by}
added = {p for p in n_by if p not in b_by}
changed = {p for p in b_by if p in n_by and b_by[p][0] != n_by[p][0]}
sites = {p for p in changed if b_by[p][0].startswith("frame/LMX_WALK_OP_SOURCE_INERT/2") and n_by[p][0] == "symbol" and b_by[p][1] == n_by[p][1]}
print("nodes base %d new %d | removed %d added %d changed %d | sites %d (frame->symbol, same name)" % (len(b_by), len(n_by), len(removed), len(added), len(changed), len(sites)))
odd = [p for p in changed if p not in sites] + sorted(added)
if odd:
    print("DEFECT nodes added or changed otherwise:", odd[:10])
allowed = removed | changed | sites
allowed |= {p.rsplit(".", 1)[0] for p in (removed | changed) if "." in p}
a, b = canon(bl, blab, bids), canon(nl, nlab, nids)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
cls = {"row": 0, "check_if": 0, "return1": 0, "ids": 0, "calloc": 0, "other": 0}
rm_if = ad_if = rm_ret = ad_ret = 0
defects = []
tok = re.compile(r"RW<([^>]*)>")
for tag, i1, i2, j1, j2 in ops:
    for side, seg in (("-", a[i1:i2]), ("+", b[j1:j2])):
        for l in seg:
            s = l.strip()
            if s == "return: 1":
                if side == "-":
                    rm_ret += 1
                else:
                    ad_ret += 1
                continue
            if s.startswith("l2_ids_table["):
                cls["ids"] += 1
                continue
            if "l2_ids_table: (cast: (@: size_t) c.calloc(" in s or "lmx_ids_unit_publish(" in s:
                cls["calloc"] += 1
                continue
            labs = tok.findall(s)
            if labs and all(x in allowed for x in labs):
                if s.startswith("if: ") and not s.startswith("if: lmx_source_name_set") and not s.startswith("if: lmx_arena_ref_store") and not s.startswith("if: lmx_walk"):
                    if side == "-":
                        rm_if += 1
                    else:
                        ad_if += 1
                else:
                    cls["row"] += 1
                continue
            if labs and "if: " in s and all(x in allowed for x in labs):
                continue
            defects.append((side, s[:200]))
print("differing hunks:", len(ops), "| lines by class:", cls)
print("null checks `if: RW = 0` removed %d added %d; `return: 1` removed %d added %d" % (rm_if, ad_if, rm_ret, ad_ret))
# every removed `if:` line that guards (null check, name_set, ref_store) is followed by exactly one `return: 1`: count them all
guards_removed = 0
guards_added = 0
for tag, i1, i2, j1, j2 in ops:
    for l in a[i1:i2]:
        s = l.strip()
        if s.startswith("if: ") and not s.startswith("if: l2_ids") and "calloc" not in s:
            guards_removed += 1
    for l in b[j1:j2]:
        s = l.strip()
        if s.startswith("if: ") and not s.startswith("if: l2_ids") and "calloc" not in s:
            guards_added += 1
print("guard `if:` lines removed %d added %d -> return: 1 removed %d added %d (each guard carries one)" % (guards_removed, guards_added, rm_ret, ad_ret))
print("return-1 balance ok:", (guards_removed - guards_added) == (rm_ret - ad_ret))
bt = [x for x in bids.values()]
nt = [x for x in nids.values()]
need = len(bt) - len(nt)
import itertools
vi = [i for i, x in enumerate(bids.values()) if x == "void"]
ok = None
bl2 = list(bids.values())
if need <= len(vi) and need >= 0:
    # removing 'void' entries by position is exhaustive only for small counts; fall back to a multiset test
    from collections import Counter
    cb, cn = Counter(bl2), Counter(nt)
    diff = cb - cn
    ok = (set(diff) <= {"void"} and diff.get("void", 0) == need and not (cn - cb))
print("ids table: base %d new %d, new == base minus %d 'void' entries (multiset): %s" % (len(bt), len(nt), need, ok))
print("DEFECT lines:", len(defects))
for d in defects[:25]:
    print("  ", d)

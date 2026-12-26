#!/usr/bin/env python3
# compare_cases.py LABEL (mac-haiku, 26 December 2026): the item-10 cases of build/mac-haiku/occ-cases/LABEL against the base 224 run
# (occ-cases/base). Rows p1-p11 are checked against the expectation in each row's header: "exit0" (both roads exit 0) or "const" (both roads
# refuse, the words name a const binding or a bare name). Neighbours are expected unchanged from base. Writes results/LABEL-cases.tsv (every
# answer) and results/base-vs-LABEL.tsv (the comparison).
import pathlib, re, sys
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
C = root / "dev/k3-work/mac-haiku/catch-223/item10"
label = sys.argv[1]
RUNS = {"base": root / "build/mac-haiku/occ-cases/base", label: root / "build/mac-haiku/occ-cases" / label}
cases = [l.split("\t") for l in (C / "cases.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
EXPECT = {
    "item10_p1_pairs": ("exit0", "exit0"),
    "item10_p2_const_assign": ("const", "const"),
    "item10_p3_const_incr": ("const", "const"),
    "item10_p4_const_pair_incr": ("const", "const"),
    "item10_p5_const_pair_decr": ("const", "const"),
    "item10_p6_const_pair_plus": ("const", "const"),
    "item10_p7_explicit_incr": ("exit0", "exit0"),
    "item10_p8_explicit_assign": ("exit0", "exit0"),
    "item10_p9_expr_composite": ("const", "const"),
    "item10_p10_expr_bare": ("const", "const"),
    "item10_p11_double_paren": ("const", "const"),
}
def read(p):
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else None
def tr_answer(B, n):
    t = read(B / f"tr-{n}.log")
    if t is None: return "no log"
    m = re.search(r"^tool: (-?\d+)\s*(.*)$", t, re.M)
    if m and m.group(1) != "0": return f"refused {m.group(1)}: {m.group(2)[:160]}"
    m = re.search(r"^program exit: (-?\d+)", t, re.M)
    return f"exit {m.group(1)}" if m else "no result"
def in_answer(B, n):
    t = read(B / f"in-{n}.log")
    if t is None: return "-"
    m = re.search(r"^tool: (-?\d+)\s*(.*)$", t, re.M)
    if m and m.group(1) != "0": return f"refused {m.group(1)}: {m.group(2)[:160]}"
    m = re.search(r"^program exit: (-?\d+)", t, re.M)
    if not m: return "no result"
    if m.group(1) == "126":
        out = read(B / f"in-{n}" / "program.out")
        words = " | ".join(w.strip() for w in (out or "").strip().splitlines()[:2])
        return f"exit 126: {words[:160]}"
    return f"exit {m.group(1)}"
def ok(expect, ans):
    if expect == "exit0": return ans == "exit 0"
    if expect == "const":
        return (ans.startswith("refused") or ans.startswith("exit 126")) and bool(re.search(r"const|by name", ans, re.I))
    return False
C_OUT = C / "results"; C_OUT.mkdir(exist_ok=True)
answers = []
for c in cases:
    n = c[0]; probe = c[3] if len(c) > 3 else "0"
    row = {"case": n, "probe": probe}
    for name, B in RUNS.items():
        row[name + " tr"] = tr_answer(B, n)
        row[name + " in"] = in_answer(B, n) if probe == "1" else "-"
    answers.append(row)
keys = ["case", "probe", "base tr", "base in", label + " tr", label + " in"]
(C_OUT / f"{label}-cases.tsv").write_text("\n".join("\t".join(r[k] for k in keys) for r in [dict(zip(keys, keys))] + answers) + "\n", encoding="utf-8")
cmp_rows = []; summary = {"match": 0, "mismatch": 0, "neighbour_changed": 0, "neighbour_same": 0}
for r in answers:
    n = r["case"]
    if n in EXPECT:
        et, ei = EXPECT[n]
        mt = ok(et, r[label + " tr"]); mi = ok(ei, r[label + " in"]) if r["probe"] == "1" else None
        verdict = "match" if (mt and (mi is None or mi)) else "mismatch"
        summary["match" if verdict == "match" else "mismatch"] += 1
    else:
        changed = (r["base tr"] != r[label + " tr"]) or (r["base in"] != r[label + " in"])
        verdict = "neighbour changed" if changed else "neighbour same"
        summary["neighbour_changed" if changed else "neighbour_same"] += 1
    cmp_rows.append([n, EXPECT.get(n, ("same as base", "same as base"))[0], r["base tr"], r[label + " tr"],
                     r["base in"], r[label + " in"], verdict])
hdr = ["case", "expected (tr)", "base tr", label + " tr", "base in", label + " in", "verdict"]
(C_OUT / f"base-vs-{label}.tsv").write_text("\n".join("\t".join(x) for x in [hdr] + cmp_rows) + "\n", encoding="utf-8")
print(summary)
for x in cmp_rows: print(" | ".join(x)[:260])

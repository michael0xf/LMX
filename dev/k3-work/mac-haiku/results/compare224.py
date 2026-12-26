#!/usr/bin/env python3
# compare224.py (mac-haiku, 26 December 2026): the acceptance rows over the 224 base, unpatched (base) and patched (both), against the
# expected exits of the row tables and against the base-223 results of the earlier tables. Reads only the logs that rows_on_join.sh wrote
# and writes one TSV in dev/k3-work/mac-haiku/results. Nothing is run and no log is changed.
import pathlib, re

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
A = ROOT / "dev/k3-work/mac-haiku/catch-223"
R = ROOT / "build/mac-haiku/rows-join224"
OUT = ROOT / "dev/k3-work/mac-haiku/results/acceptance-224.tsv"
PROGRAM_EXIT = re.compile(r"program exit: (-?\d+)")
TOOL_EXIT = re.compile(r"tool: exit (\d+)")


def observed(path):
    if not path.exists():
        return "not yet"
    text = path.read_text(encoding="utf-8", errors="replace")
    found = PROGRAM_EXIT.findall(text)
    if found:
        return found[-1]
    refused = TOOL_EXIT.findall(text)
    if refused:
        return "tool " + refused[-1]
    return "no result"


expected = {}
for table in ("refusal-rows.tsv", "group/catch-rows.tsv"):
    for line in (A / table).read_text(encoding="utf-8").splitlines():
        parts = line.split("\t")
        if len(parts) >= 4 and parts[0] and not parts[0].startswith("#"):
            expected[parts[0]] = parts[3]

base223 = {}
for table in ("results/item7-v3-vs-base223.tsv", "results/group-v4-vs-base223.tsv"):
    rows = [l for l in (A / table).read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
    for line in rows[1:]:
        parts = line.split("\t")
        if len(parts) >= 2:
            base223.setdefault(parts[0], parts[1])

names = set(expected)
for side in ("base", "both"):
    names |= {p.stem for p in (R / side).glob("*.log")}

lines = ["name\texpected\tbase223\tbase224\tboth224\tbase224_vs_223\tboth224_vs_base224"]
for name in sorted(names):
    exp = expected.get(name, "-")
    b223 = base223.get(name, "-")
    b224 = observed(R / "base" / f"{name}.log")
    p224 = observed(R / "both" / f"{name}.log")
    same223 = "-" if b223 == "-" else ("SAME" if b224 == b223 else "DIFF")
    vs_base = "-" if p224 in ("not yet", "no result") else ("SAME" if p224 == b224 else "DIFF")
    lines.append("\t".join([name, exp, b223, b224, p224, same223, vs_base]))
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

rows = [l.split("\t") for l in lines[1:]]
done_base = [r for r in rows if r[3] not in ("not yet", "no result")]
done_both = [r for r in rows if r[4] not in ("not yet", "no result")]
print(f"rows: {len(rows)}; base224 logs with a result: {len(done_base)}; both224: {len(done_both)}")
print("base224 vs base223, DIFF:", [r[0] for r in rows if r[5] == "DIFF"])
print("base224 vs base223, SAME:", sum(1 for r in rows if r[5] == "SAME"), "; no 223 reference:", sum(1 for r in rows if r[5] == "-"))
print("base224 vs expected, mismatches:", [(r[0], r[1], r[3]) for r in rows if r[1] != "-" and r[3] != r[1] and r[3] not in ("not yet", "no result")])
print("both224 vs base224, DIFF:", [(r[0], r[3], r[4]) for r in rows if r[6] == "DIFF"])

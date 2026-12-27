#!/usr/bin/env python3
# summarize_rows.py (mac-haiku, 26 December 2026): the verdict of each row of item10/occ/ACCEPTANCE-ROWS.tsv, from its run log
# (build/mac-haiku/a705-rows/<case>.log) and the program output beside it. A translator row passes when the tool gives the expected exit: 0
# with a program exit 0, or the refusal code 11. An interpreter row passes when the tool translates the file and its check returns 0.
# Writes RESULTS-a705.tsv beside the rows table and prints the count.
import pathlib, re
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
OCC = root / "dev/k3-work/mac-haiku/catch-223/item10/occ"
RUNS = root / "build/mac-haiku/a705-rows"
rows = [l.split("\t") for l in (OCC / "ACCEPTANCE-ROWS.tsv").read_text(encoding="utf-8").splitlines()[1:]]
out = ["case\ttest file\tentry\texpected exit\ttool\tprogram exit\twords\tverdict"]
passed = 0
for case, fil, entry, exp, note in rows:
    log = RUNS / f"{case}.log"
    if not log.exists():
        out.append("\t".join([case, fil, entry, exp, "-", "-", "-", "NOT RUN"]))
        continue
    t = log.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^tool: (-?\d+)", t, re.M)
    tool = m.group(1) if m else "none"
    e = re.search(r"^program exit: (-?\d+)", t, re.M)
    prog = e.group(1) if e else "none"
    po = RUNS / case / "program.out"
    words = ""
    if po.exists():
        lines = po.read_text(encoding="utf-8", errors="replace").strip().splitlines()
        words = " | ".join(x.strip() for x in lines[-2:])[:200]
    ok = (tool == "11") if exp == "11" else (tool == "0" and prog == exp)
    passed += ok
    out.append("\t".join([case, fil, entry, exp, tool, prog, words, "PASS" if ok else "FAIL"]))
(OCC / "RESULTS-a705.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"passed {passed} of {len(rows)}")

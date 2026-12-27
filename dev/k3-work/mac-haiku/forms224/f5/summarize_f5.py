#!/usr/bin/env python3
# summarize_f5.py (mac-haiku, 26 December 2026): the verdicts of the operator-sign rows over clean a705e6c4e, from build/mac-haiku/f5-rows.
# A translator row (pN_tr) passes when the tool translates the program and it returns the book's value (program exit = expected exit).
# An interpreter row (pN_in) passes when the tool translates the file and its check returns 0 (the interpreter gives the book's value).
import pathlib, re
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
F = root / "dev/k3-work/mac-haiku/forms224/f5"
RUNS = root / "build/mac-haiku/f5-rows"
rows = [l.split("\t") for l in (F / "ACCEPTANCE-ROWS.tsv").read_text(encoding="utf-8").splitlines()[1:]]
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
    tw = re.search(r"^tool: -?\d+\s*(.*)$", t, re.M)
    tool_words = tw.group(1) if tw else ""
    if exp == "11":
        ok = tool == "11" and "that has no value y" in tool_words
    else:
        ok = tool == "0" and prog == exp
    passed += ok
    out.append("\t".join([case, fil, entry, exp, tool, prog, words, "PASS" if ok else "FAIL"]))
(F / "RESULTS-a705c.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"f5 passed {passed} of {len(rows)}")

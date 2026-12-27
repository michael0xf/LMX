#!/usr/bin/env python3
# summarize_part2.py (mac-haiku, 26 December 2026): the verdicts of the part-2 rows over a705e6c4e, from build/mac-haiku/a705-part2-rows.
# pN_tr passes when the translator refuses with code 11 and names the bare name value in the refusal words (the rule's closing parenthesis is
# followed by value). pN_in passes when the tool translates the file, the check returns 0 and the program output names the const rule.
import pathlib, re
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
P = root / "dev/k3-work/mac-haiku/catch-223/item10/part2"
RUNS = root / "build/mac-haiku/a705-part2-rows"
rows = [l.split("\t") for l in (P / "ACCEPTANCE-ROWS.tsv").read_text(encoding="utf-8").splitlines()[1:]]
out = ["case\ttest file\tentry\texpected exit\ttool\tprogram exit\tname or words\tverdict"]
passed = 0
for case, fil, entry, exp, note in rows:
    log = RUNS / f"{case}.log"
    if not log.exists():
        out.append("\t".join([case, fil, entry, exp, "-", "-", "-", "NOT RUN"]))
        continue
    t = log.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^tool: (-?\d+)\s*(.*)$", t, re.M)
    tool, tool_words = (m.group(1), m.group(2)) if m else ("none", "")
    e = re.search(r"^program exit: (-?\d+)", t, re.M)
    prog = e.group(1) if e else "none"
    if case.endswith("_tr"):
        name = re.search(r"\(LMX_semantics :1648\)\s+(\S+)", tool_words)
        got = name.group(1) if name else "-"
        ok = tool == "11" and got == "value"
        shown = f"name {got}"
    else:
        po = RUNS / case / "program.out"
        text = po.read_text(encoding="utf-8", errors="replace") if po.exists() else ""
        ok = tool == "0" and prog == "0" and "nothing writes it by name" in text
        shown = " | ".join(x.strip() for x in text.strip().splitlines()[-2:])[:200]
    passed += ok
    out.append("\t".join([case, fil, entry, exp, tool, prog, shown, "PASS" if ok else "FAIL"]))
(P / "RESULTS-a705-part2.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"part 2 passed {passed} of {len(rows)}")

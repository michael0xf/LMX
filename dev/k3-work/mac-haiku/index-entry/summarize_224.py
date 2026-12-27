#!/usr/bin/env python3
# summarize_224.py (mac-haiku, 26 December 2026): what the kernel 224 says for each index-entry row, both roads. The translator road (tr):
# the tool's answer. The interpreter road (in): the translator's answer for the file, then the check's exit and the words the program printed.
# A refusal row (`refuses`) that exits 0 is a refusal only when its words are the book's; the words "not interpreted yet" are a gap of
# the interpreter, not a refusal by the rule, and the verdict says so.
import pathlib, re
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
I = root / "dev/k3-work/mac-haiku/index-entry"
R = root / "build/mac-haiku/ie224-rows"
rows = (I / "ACCEPTANCE-ROWS.tsv").read_text(encoding="utf-8").splitlines()[1:]
out = ["case\troad\tbook expects\ttool code\tprogram exit\twords\tverdict\tquestion"]
for line in rows:
    case, fil, entry, exp, note, question = line.split("\t")
    road = case.rsplit("_", 1)[1]
    text = (R / f"{case}.log").read_text(encoding="utf-8", errors="replace") if (R / f"{case}.log").exists() else ""
    tool = re.search(r"^tool: (-?\d+)\s*(.*)$", text, re.M)
    code = tool.group(1) if tool else "none"
    pe = re.search(r"^program exit: (-?\d+)", text, re.M)
    prog = pe.group(1) if pe else "-"
    po = R / case / "program.out"
    pwords = ""
    if po.exists():
        lines = [x.strip() for x in po.read_text(encoding="utf-8", errors="replace").splitlines() if x.strip()]
        pwords = " | ".join(lines[-2:])[:220]
    value = re.search(r"expected value (\d+)", note)
    book = f"value {value.group(1)}" if value else ("refusal" if "refusal" in note else (f"value {exp}" if exp != "?" else "refusal"))
    if road == "tr":
        got, words = code, (tool.group(2)[:150] if tool else "")
        verdict = "red: the translator answers %s" % code if code != "0" else "translates"
    else:
        got, words = prog, pwords
        if code != "0":
            verdict = "red: the translator answers %s" % code
        elif book == "refusal":
            verdict = ("gap, not a refusal: the interpreter does not interpret it yet" if "not interpreted yet" in pwords
                       else "refused with the kernel's own words: compare with the book")
        else:
            verdict = "pass" if prog == "0" else "red: no value %s: %s" % (value.group(1) if value else "?", pwords[:90])
    out.append("\t".join([case, road, book, code, got, words, verdict, question]))
(I / "RESULTS-224.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(l.split("\t")[0] + "  " + l.split("\t")[1] + "  " + l.split("\t")[6][:95] for l in out[1:]))

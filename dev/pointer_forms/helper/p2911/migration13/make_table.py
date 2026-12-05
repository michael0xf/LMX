#!/usr/bin/env python3
"""Render the per-program migration table (task -13) from /tmp/mig13-summary.tsv."""
import re

CLASS_EN = {
    "выбор цели": "choice of the target (17)",
    "раскрытие актуала": "actual opening (4)",
    "форма печати": "print form (11)",
    "подача чужих данных": "foreign DATA supply",
    "снятая форма указателя": "removed pointer form (rewrite)",
    "запись в CODE-позиции": "CODE-position record",
    "снятый ресивер": "removed receiver (rewrite)",
    "повтор переменной": "variable repeat",
    "RED-CHANGED (refusal-print drift)": "RED-CHANGED drift",
}

# The class-level findings of this run, keyed by program (D-numbers of the report's disagreement section).
NOTES = {
    "declared_model_missing": "migrated; note D1 (observed run 3, K4 says admission refusal)",
    "declsel_b10direct": "migrated; note D2 (call(@...) translates, run refuses 5, seen 0)",
    "declaration_site_overlap": "migrated; note D3 (answer 2 at the run stage, dump present)",
    "construction_shape_controls": "migrated; note D4 (refuses at the first refusing line, :1587)",
    "whole_empty": "migrated; note D5 (no root initializer executes)",
    "declsel_g01": "migrated; note A1 (the stage tool agrees: success, seen 1)",
}

out = []
for line in open("/tmp/mig13-summary.tsv", encoding="utf-8").read().splitlines()[1:]:
    f = line.split("\t")
    name, cls, ext, edited, receipt, answer, hashok, bea, esrc, pin, frc, fans, side, written, verdict, tsvnew, flags = f
    part = re.search(r"graph-part(\d)", receipt or "")
    if esrc.startswith("receipt"):
        eshort = "receipt part%s GRAPH-AFTER" % (part.group(1) if part else "?")
    elif esrc.startswith("fresh"):
        eshort = "fresh stage-tool run on the migrated text"
    else:
        eshort = esrc
    fl = flags
    if fl.startswith("[") and fl.endswith("]"):
        fl = fl[1:-1].strip("'")
    verd = NOTES.get(name)
    if verd is None:
        verd = "migrated" if (not fl or fl.startswith("side-copy")) else "FLAGGED: " + fl
    shown_answer = fans if (fans and fans not in ("", "-")) else (answer or "-")
    out.append("| %s | %s | .%s | %s | %s | %s |" % (name, CLASS_EN.get(cls, cls), ext, eshort, shown_answer, verd))

with open("/tmp/mig13-table.md", "w", encoding="utf-8", newline="\n") as h:
    h.write("\n".join(out) + "\n")
print("rows: %d; flagged: %d" % (len(out), sum(1 for r in out if "FLAGGED" in r)))

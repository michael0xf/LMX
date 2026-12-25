"""callee_table.py CLASSIFIED POPULATION RUNS OUT (haiku, 24 December 2026, for mac-opus).

One line per row of the count: the case, its entry, its kind, the first refusal in full (the words the rule printed), the word that the
refusal names after its colon (a callee such as `sys.alignof` or `Platform\\text_code\\line`, or a type such as `@KernelLmx`), the line the
run printed for the row (verbatim, from the run's own output), and NOCALL = Y where that line is the refusal of a call of what is not one
method of the program. A row that was not finished (hang) has no printed line.

CLASSIFIED: classified-f15eab394-pass2.tsv (columns case, entry, expected, run outcome, value, kind, words).
POPULATION: the pass's population.tsv (the row index is the order of its data rows, the first column is the case).
RUNS: the pass's full/runs folder (process-NNN-01.out, NNN the row index).
"""
import csv
import io
import os
import re
import sys

NOCALL_WORDS = "a call of what is not one method of the program is not interpreted yet"


def printed_line(runs, index):
    path = os.path.join(runs, "r%d" % index, "process-%03d-01.out" % index)
    if not os.path.exists(path):
        return ""
    text = io.open(path, encoding="utf-8", errors="replace").read()
    for line in text.splitlines():
        if line.startswith("RESULT ") and " refused " in line:
            return line
        if line.startswith("RESULT ") or line.startswith("NOT-RUN "):
            return line
    return ""


def main(classified, population, runs, out):
    pop = [r for r in csv.reader(io.open(population, encoding="utf-8"), delimiter="\t") if r and not r[0].startswith("#")]
    index_of = {r[0]: i for i, r in enumerate(pop)}
    rows = list(csv.reader(io.open(classified, encoding="utf-8"), delimiter="\t"))
    head = rows[0]
    col = {name: head.index(name) for name in head}
    lines = ["case\tentry\tkind\tfirst_refusal\tnamed_word\tnocall\tprinted_line\trow_index"]
    counts = {"nocall": 0, "named": 0, "rows": 0}
    for r in rows[1:]:
        if len(r) <= col["kind"]:
            continue
        case = r[col["case"]]
        entry = r[col["entry"]]
        kind = r[col["kind"]]
        words = r[col["words"]].strip() if len(r) > col["words"] else ""
        index = index_of.get(case, -1)
        line = printed_line(runs, index) if index >= 0 else ""
        # the first cause in full is the table's own words: the driver names the callee of a call refusal from the case's text (call_names),
        # which the printed line does not carry; the printed line is kept verbatim beside it
        refusal = words if kind == "note" else ""
        named = ""
        if ": " in refusal:
            named = refusal.rsplit(": ", 1)[1].strip()
        nocall = "Y" if refusal.startswith(NOCALL_WORDS) else "N"
        if nocall == "Y":
            counts["nocall"] += 1
        if named:
            counts["named"] += 1
        counts["rows"] += 1
        lines.append("\t".join([case, entry, kind, refusal, named, nocall, line, str(index)]))
    io.open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("rows", counts["rows"], "nocall", counts["nocall"], "with a named word", counts["named"], "->", out)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit("usage: callee_table.py CLASSIFIED POPULATION RUNS OUT")
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])

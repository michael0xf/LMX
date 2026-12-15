import csv
from pathlib import Path
path = Path("decision.tsv")
rows = list(csv.reader(path.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
C = {
 "scan_unknown_after_effect.lm3": ("control scan_unknown_after_effect.control.lm3 exits 0; cause: unknown name nosuch(1) after effect", "line 11: t := nosuch(1)"),
 "scan_variable_below_read.lm3": ("control scan_variable_below_read.control.lm3 exits 0; cause: read of later before its declaration", "line 11: int: a later"),
 "select_computed_opened.lm3": ("control select_computed_opened.control.lm3 (f(1; 2)) exits 0; cause: merge operand", "line 18: f(merge(A; B))"),
 "select_form_before_effect.lm3": ("control select_form_before_effect.control.lm3 exits 0; cause: unknown name z before the effect", "line 22: f(tick(); z := 3)"),
 "select_operator_long.lm3": ("control select_operator_long.control.lm3 (int formal, operator kept) exits 0; cause: long formal admission", "line 17: fn f (long: a)"),
}
for r in body:
    if r[1] in C and r[5] == "C":
        r[4] = "control exits 0"
        r[6], r[7] = C[r[1]]
    elif r[5] == "C":
        print("C without control entry:", r[1])
with path.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("C rows updated")
for r in body:
    if r[5] == "B":
        print("B", r[1], "|", r[6][:110])
PY

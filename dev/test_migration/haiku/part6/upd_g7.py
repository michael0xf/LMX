import csv
from pathlib import Path
path = Path("attempts/g7/decision.tsv")
rows = list(csv.reader(path.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
upd = {
 "select_operator_u8.lm3": ("C", "control select_operator_u8.control.lm3 (u8 formal replaced by int) exits 0; cause: u8 formal admission", "line 15: fn f (u8: a)"),
 "select_sub_two_decls.lm3": ("C", "control select_sub_two_decls.control.lm3 (sub actual replaced by 1, both descriptions kept) exits 0; cause: sub without value as actual", "line 20: f(s())"),
 "selector_root.lm3": ("B", "rule 9/22: names in backquotes (R\Q) not converted; code 3 not localized", "line 8: @: backquoted R\Q record"),
}
for r in body:
    if r[1] in upd:
        cls, route, example = upd[r[1]]
        r[5], r[6], r[7] = cls, route, example
        r[4] = "control exits 0" if cls == "C" else r[4]
with path.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g7 decisions updated")

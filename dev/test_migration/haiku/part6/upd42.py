import csv
import os
from pathlib import Path

def update(batch, name, cls, route, example, values):
    path = Path(batch) / "decision.tsv"
    rows = list(csv.reader(path.open(encoding="utf-8"), delimiter="\t"))
    hdr, body = rows[0], rows[1:]
    hit = False
    for r in body:
        if r[1] == name:
            r[4], r[5], r[6], r[7] = values, cls, route, example
            hit = True
    assert hit, (batch, name)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for r in [hdr] + body:
            f.write("\t".join(r) + "\n")

update("g4", "received_field_read_refused.lm3", "C",
       "control received_field_read_refused.control.lm3 (field read replaced by literal) exits 0; cause: read line 21",
       "line 21: int: observed length(Holder p) (read of field p, declared by call touch())",
       "control PASS exit 0")
update("g4", "reference_number_refused.lm3", "C",
       "control reference_number_refused.control.lm3 (merge replaced by plain call) exits 0; cause: merge in numeric context",
       "line 10: dest := merge(A; tap_case tap())",
       "control PASS exit 0")
update("g4", "receiving_group_roles.lm2", "B",
       "rule 16: name effects taken twice (Observed field and root counter); without duplicate answer 5 differs from base 3",
       "line 7: int: effects 0 (duplicate after rule 16)",
       "answer 5 after duplicate removed, base 3")
update("g5", "retained_declaration_rhs_write.lm3", "B",
       "rules 22 and 9: entry record Main and separator not converted; answer 3 not localized (removing the data line keeps 3)",
       "line of Main: record (unconverted)",
       "answer 3 unchanged after removing data line")
update("g5", "sc_result_as_actual.lm3", "B",
       "rules 22 and 9: entry record Main and separator not converted; answer 3 not localized (removing separator keeps 3)",
       "line of Main: record (unconverted)",
       "answer 3 unchanged after removing separator")
for f in ["g4/reference_number_refused.va.lm3", "g4/reference_number_refused.vb.lm3", "g4/receiving_group_roles.v1.lm2",
          "g4/receiving_group_roles.v2.lm2", "g5/retained_declaration_rhs_write.control.lm3", "g5/sc_result_as_actual.v.lm3"]:
    if os.path.exists(f):
        os.remove(f)
print("decisions updated, scratch removed")

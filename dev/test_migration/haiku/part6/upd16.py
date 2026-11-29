import csv
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, ".")
import decide6

RUN = decide6.RUN


def run_answer(p):
    out = subprocess.run(["python", "-I", "-B", str(RUN), "--exit", "0", str(p)],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    m = re.search(r"(build|run) answered [0-9]+", out)
    if m:
        return m.group(0)
    return "PASS" if " PASS " in out.split("\n")[0] else "none"


SAME = {"received_field_read_refused.lm3", "receiver_actual_order.lm3", "receiving_group_roles.lm2",
        "reference_number_refused.lm3", "retained_declaration_rhs_write.lm3", "root_computed_early_refused.lm3",
        "sc_nested_emitted_body.lm3", "sc_result_as_actual.lm3"}
BATCH = {
    "received_assignment_preflight_refused.lm3": "g3",
    "received_field_read_refused.lm3": "g4", "receiver_actual_order.lm3": "g4", "receiving_bare_read.lm3": "g4",
    "receiving_group_roles.lm2": "g4", "receiving_whole_read.lm3": "g4", "receiving_whole_read_list.lm3": "g4",
    "reference_number_refused.lm3": "g4",
    "retained_declaration_rhs_write.lm3": "g5", "root_computed_early_refused.lm3": "g5", "root_frame_snapshots.lm3": "g5",
    "sc_nested_emitted_body.lm3": "g5", "sc_result_as_actual.lm3": "g5", "scan_free_name_held.lm3": "g5",
    "scan_free_name_held_argument.lm3": "g5",
}
RULE16_PATH = "Observed path (rule 16)"

for name, b in BATCH.items():
    att = Path("attempts") / b / name
    new_ans = run_answer(att)
    forms = decide6.old_forms(att.read_text(encoding="utf-8"))
    path = Path("attempts") / b / "decision.tsv"
    rows = list(csv.reader(path.open(encoding="utf-8"), delimiter="\t"))
    hdr, body = rows[0], rows[1:]
    for r in body:
        if r[1] != name:
            continue
        r[3] = new_ans
        r[4] = "after rule 16: " + new_ans
        if name in SAME and not forms:
            r[5] = "C"
            r[6] = RULE16_PATH + "; code equal to base, control not written (C open)"
            r[7] = "-"
        else:
            first = forms[0] if forms else None
            r[5] = "B"
            r[6] = "rule 16 applied; " + (first[1] if first else "code changed: base " + r[2] + ", attempt " + new_ans)
            r[7] = ("line " + str(first[2]) + ": " + first[3]) if first else "not localized after rule 16"
        print(b, name, "base", r[2], "new", new_ans, "->", r[5])
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for r in [hdr] + body:
            f.write("\t".join(r) + "\n")

path = Path("attempts/g4/decision.tsv")
rows = list(csv.reader(path.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
for r in body:
    if r[1] == "receiving_unknown_door.lm2":
        r[5] = "B"
        r[6] = "pair: c.Custom: p (prior local p) changed to c.Custom: p_case p (other declaration); no observation"
        r[7] = "line 4: c.Custom: p_case p"
        r[4] = "control (call from root) refuses 3; declaration pair not kept"
with path.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("receiving_unknown_door -> B")

"""Acceptance item 3 (SONNET-HAIKU-TESTMIG-20261129-28): run the runnable batch texts with their expected value.

The expected exit code of each text is the number in tests/l2/suite.tsv or smoke*.tsv (base 2b3f59f0a), or 7 for the
unit twins that have no row (the twin's expected value, rule 34). There are no .expected files for these texts
(tests/l2 and selfbuild/tests/{bits,cdoor,os,os_twins,suite} have none), so the value is compared with the number of the
registration only. Texts with os:, a scalar reference or define: are not run (audit_classify.py).
Writes audit_run.tsv. Usage: python -I -B audit_run.py
"""
import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = Path("C:/Nyasha_Planet/LMX/dev/test_migration/sonnet/run_texts.py")

RUNS = [
    # batch file (relative to haiku), expected exit, card class, note
    ("batches/01/tests/l2/bits/bit_mixed_refused.lm2", None, "C", "refusal: bit_mixed_refused.lm2:5:9 (suite refuses); control below"),
    ("batches/01/tests/l2/bits/bit_values.lm2", 7, "A", "suite runs 7"),
    ("batches/01/tests/l2/os_twins/sub_call_unit.lm2", 7, "A", "unit twin, no registration row; expected 7 by rule 34"),
    ("batches/01/tests/l2/rr2/unit_rr2_qualified_merge_root.lm2", 7, "B", "smoke-kernel225 runs 7; class B (S1 hold)"),
    ("batches/02/tests/l2/os_twins/hidden_input_unit.lm2", 7, "A", "unit twin, no row; expected 7 by rule 34"),
    ("batches/02/tests/l2/os_twins/recursion_unit.lm2", 7, "A", "unit twin, no row; expected 7 by rule 34"),
    ("batches/02/tests/l2/os_twins/root_path_read_unit.lm2", 7, "A", "unit twin, no row; expected 7 by rule 34"),
    ("batches/02/tests/l2/rr2/unit_rr2_qualified_merge_immutable.lm2", 7, "B", "smoke-kernel225 runs 7; class B (S1 hold)"),
    ("batches/02/tests/l2/suite/entry_large.lm2", 1011, "A", "suite runs 1011"),
    ("batches/02/tests/l2/suite/entry_negative.lm2", -12, "A", "suite runs -12"),
    ("batches/06/selfbuild/tests/bits/bit_mixed_refused.lm2", None, "C", "copy of bit_mixed_refused; control below"),
    ("batches/06/selfbuild/tests/bits/bit_values.lm2", 7, "A", "copy of bit_values"),
    ("batches/06/selfbuild/tests/os_twins/hidden_input_unit.lm2", 7, "A", "copy; unit twin"),
    ("batches/06/selfbuild/tests/os_twins/recursion_unit.lm2", 7, "A", "copy; unit twin"),
    ("batches/06/selfbuild/tests/os_twins/sub_call_unit.lm2", 7, "A", "copy; unit twin"),
    ("batches/06/selfbuild/tests/suite/entry_large.lm2", 1011, "A", "copy of entry_large"),
    ("batches/06/selfbuild/tests/suite/entry_negative.lm2", -12, "A", "copy of entry_negative"),
    ("controls/bit_mixed_control.lm2", 7, "control", "corrected mixed types: unsigned 12U and unsigned 10U; value 7"),
]


def run_one(rel, expected):
    path = HERE / rel
    cmd = [sys.executable, "-I", "-B", str(RUNNER)]
    if expected is None:
        cmd += ["--exit", "0"]
    else:
        cmd += ["--exit", str(expected)]
    cmd.append(str(path))
    p = subprocess.run(cmd, capture_output=True, timeout=900)
    out = p.stdout.decode("utf-8", "replace").splitlines()
    line = next((l for l in out if path.name in l and (" PASS " in l or " FAIL " in l)), "")
    answer = next((l.split("run answered ")[-1].strip() for l in out if "run answered" in l), "")
    message = next((l for l in out if ": " in l and "graph:" in l and "answered" not in l), "")
    return {
        "status": "PASS" if " PASS " in line else ("FAIL" if " FAIL " in line else "NO-LINE"),
        "answer": answer,
        "line": line[-220:],
        "refusal_message": message[-200:],
        "returncode": p.returncode,
    }


def main():
    rows = []
    for rel, expected, cls, note in RUNS:
        r = run_one(rel, expected)
        rows.append((rel, expected, cls, r["status"], r["answer"], r["returncode"], note, r["refusal_message"]))
        print(f"{r['status']:8} {rel} expected={expected} answer={r['answer']!r} rc={r['returncode']}")
    with (HERE / "audit_run.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["file", "expected", "class", "status", "answer", "returncode", "note", "message"])
        w.writerows(rows)


if __name__ == "__main__":
    main()

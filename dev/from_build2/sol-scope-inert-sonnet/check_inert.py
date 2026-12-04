"""SOL-SONNET-INERT-20261203-03: the two inert inputs of 29.11.1 on a built candidate of inert.patch.

    python -I -B build2/sol-scope-inert-sonnet/check_inert.py GRAPH NEW_OUTPUT_DIR     # from the LMX root

For each source: `check` keeps the written record; `Case\\keep` writes 42 in run, and native/forced emit L1. The negative
uses are the pairs of dev/pointer_forms/codex/p2911/check_selected_admission.py -- run it too (run-4/emit-4 for the
typed reference of the selected CODE, run-5/emit-5 for a call of the fn with an extra part).
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / "dev/pointer_forms/codex/p2911"
sys.path.insert(0, str(KIT))
from check_scope import observe

CASES = {"inert_stored_typed": ("char: missing", "(@ held FactModel FactValue)"),
         "inert_unused_fn_description": ("(extra ())", "fn bad ")}


def main():
    graph = Path(sys.argv[1]).resolve(strict=True)
    folder = Path(sys.argv[2]).resolve()
    folder.mkdir(parents=True, exist_ok=False)
    failures = total = 0
    with (folder / "results.tsv").open("w", encoding="utf-8", newline="") as file:
        rows = csv.writer(file, delimiter="\t", lineterminator="\n")
        rows.writerow(["source", "operation", "expected", "phase", "stored_or_seen", "has_L1", "verdict"])
        for name, stored in CASES.items():
            source = KIT / (name + ".lm3")
            for op in ("check", "run", "native", "forced"):
                entry = "" if op == "check" else "Case\\keep"
                phase, _, lines, emitted = observe(graph, folder, source, entry, op)
                if op == "check":
                    present = all(any(part in line for line in lines) for part in stored)
                elif op == "run":
                    present = "int: seen 42" in lines
                else:
                    present = emitted
                passed = phase == "ok" and present
                rows.writerow([name, op, "ok", phase, int(present), int(emitted), "PASS" if passed else "FAIL"])
                failures += int(not passed)
                total += 1
    print(f"{total - failures}/{total} passed, {folder / 'results.tsv'}")
    return int(failures != 0)


if __name__ == "__main__":
    raise SystemExit(main())

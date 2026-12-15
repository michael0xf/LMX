"""Copy the evidence of the acceptance of the two small fixes into the acceptance folder (text files only: no image,
object or generated file).

    python sf12_evidence.py

    <accept>/runs/reg/{baseline,candidate}/...   verdicts and logs of the 272 rows on both sets, compare.tsv, the .out files
    <accept>/runs/selftests01/...                the kernel self-tests
    <accept>/runs/newrows/                       the three control rows as they were made, their runs on six sets
    <accept>/runs/locate*/                       the search for the stopping launch of call_named and call_receivers
    <accept>/runs/bisect/                        k3_reference_places on the sets W3, K3n, K3n part 2, K5a and the candidate
    <accept>/runs/mutant-<name>/                 build logs, verdicts; the logs of every row whose verdict differs from
                                                 the candidate's
    <accept>/runs/scripts/                       the scripts of the slice
    <accept>/runs/mutants-summary.out, compare-272.out
"""
import io
import os
import shutil
import sys
from pathlib import Path

TMP = Path("C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
A = TMP / "sf12-accept01"
ACCEPT = (Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121")
          / "w21-7-smallfix-12-accept-20261125")
KEEP = (".verdict", ".log", ".txt", ".tsv", ".out", ".guard", ".sha256", ".failures", ".lm3", ".expected", ".json", ".py", ".sh")
SCRIPTS = ["sf12_regress.py", "sf12_regress_list.py", "sf12_supplement_list.py", "sf12_selftests.sh", "sf12_mutant.py", "sf12_mutant.sh",
           "sf12_mutant_graph.sh", "sf12_mutant_cmp.py", "rows_set.py", "sf12_locate.py", "sf12_evidence.py", "assemble_sf12.py",
           "prepare_sf12_pkg.py", "patch_sf12.py", "k3n_chain.sh", "k3n_compare.py", "row_on_set.py"]


def copy_tree(source, target, only=None, count=None):
    """Copy the text files of source into target; only(path) selects the files of a subtree."""
    made = 0
    for folder, _, files in os.walk(source):
        for name in files:
            path = Path(folder) / name
            if not name.endswith(KEEP) or "__pycache__" in folder:
                continue
            if only is not None and not only(path):
                continue
            rel = path.relative_to(source)
            (target / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(str(path), str(target / rel))
            made += 1
    if count is not None:
        count.append(made)
    return made


def differs(candidate_root, verdict):
    """Does the verdict file differ from the candidate's verdict of the same row (in the format of rows_set.py)?"""
    name = verdict.name
    mine = io.open(verdict, encoding="utf-8").read().strip().split(" | ")
    path = candidate_root / name
    if not path.is_file():
        return True
    theirs = io.open(path, encoding="utf-8").read().strip().split(" | ")
    return mine[1:] != theirs[1:]


def main():
    runs = ACCEPT / "runs"
    if runs.exists():
        raise SystemExit("the runs folder exists: " + str(runs))
    runs.mkdir(parents=True)
    total = []
    copy_tree(A / "reg", runs / "reg", count=total)
    copy_tree(A / "selftests01", runs / "selftests01", count=total)
    for name in ("selftests01.log", "compare-272.out", "mutants01.out", "mutants02.out", "mutants-summary.out"):
        shutil.copy2(str(A / name), str(runs / name))
        total.append(1)
    for name in ("newrows", "newrows-run1", "newrows-sets", "locate", "locate2", "locate3", "locate4", "bisect"):
        if (A / name).is_dir():
            copy_tree(A / name, runs / name, count=total)
        for extra in A.glob(name + "-*.out"):
            shutil.copy2(str(extra), str(runs / extra.name))
            total.append(1)
    for name in ("reg-baseline.out", "reg-candidate.out", "reg-supplement-baseline.out", "reg-supplement-candidate.out"):
        if (A / name).is_file():
            shutil.copy2(str(A / name), str(runs / name))
            total.append(1)
    for mutant in sorted(A.glob("mutant-*")):
        target = runs / mutant.name
        target.mkdir()
        for path in sorted(mutant.iterdir()):
            if path.is_file() and path.name.endswith(KEEP):
                shutil.copy2(str(path), str(target / path.name))
                total.append(1)
        for rows in sorted(mutant.glob("rows*")):
            if not rows.is_dir():
                continue
            # every verdict; the logs of the rows whose verdict differs from the candidate's
            for verdict in sorted(rows.glob("*.verdict")):
                (target / rows.name).mkdir(exist_ok=True)
                shutil.copy2(str(verdict), str(target / rows.name / verdict.name))
                total.append(1)
                row = rows / verdict.stem
                if row.is_dir() and differs(A / "reg/candidate-v2", verdict):
                    copy_tree(row, target / rows.name / verdict.stem, count=total)
                    log = Path(str(row) + ".log")
                    if log.is_file():
                        shutil.copy2(str(log), str(target / rows.name / log.name))
                        total.append(1)
    (runs / "scripts").mkdir()
    for name in SCRIPTS:
        if (TMP / name).is_file():
            shutil.copy2(str(TMP / name), str(runs / "scripts" / name))
            total.append(1)
    print("files copied: %d into %s" % (sum(total), runs))


if __name__ == "__main__":
    main()

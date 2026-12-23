#!/usr/bin/env python3
# dev/k3-work/mac-haiku/census-array-pointer/census.py (mac-haiku, 23 December 2026, for mac; on genA, commit 88cadc805): the census of the refusal "an Array is no
# pointer to its element" by the translator build/mac/genA/3/lmx. The translator and its sources are pinned first (copied to
# build/mac-haiku/genA-tool/, so a rebuild of build/mac/genA does not change the run). Every item is translated ALONE, prepared the way
# the acceptance prepares a case (tools/lmx_dev/prepare_case.sh takes the modules that a file names beside it), so no unit of another
# file can stand in for it. Items: the 399 rows of tools/lmx_dev/acceptance_cases.tsv (its test file and entry) and the 114 example
# programs of dev/k3-work/examples/programs (entry: the program's own unit, UPPER\run). The probe program (probe_array.lm2) must give
# the refusal first; otherwise nothing is translated. Raw outputs: build/mac-haiku/census/<id>/ (prepare.out, tool.out, sources of the
# case); the summary of every item: build/mac-haiku/census/status.tsv.
#   python3 -B dev/k3-work/mac-haiku/census-array-pointer/census.py all    (run it as one window job: pin, probe, translate)
import csv
import hashlib
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ACC = ROOT / "tools/lmx_dev/acceptance_cases.tsv"
PREPARE = ROOT / "tools/lmx_dev/prepare_case.sh"
TESTS = ROOT / "lmx-dev/kernel-3/tests"
EXAMPLES = ROOT / "dev/k3-work/examples/programs"
SOURCE_TOOL = ROOT / "build/mac/genA"
PIN = ROOT / "build/mac-haiku/genA-tool"
OUT = ROOT / "build/mac-haiku/census"
PROBE = HERE / "probe_array.lm2"
PROBE_ENTRY = "ProbeArray\\run"
REFUSAL = "an Array is no pointer to its element"
PREP_TIMEOUT = 120
TOOL_TIMEOUT = 300


def pin():
    if not (PIN / "3" / "lmx").exists():
        PIN.mkdir(parents=True, exist_ok=True)
        shutil.copytree(SOURCE_TOOL / "3", PIN / "3")
        shutil.copytree(SOURCE_TOOL / "sources", PIN / "sources")
    tool = PIN / "3" / "lmx"
    digest = hashlib.sha256(tool.read_bytes()).hexdigest()[:16]
    print(f"tool: {tool.relative_to(ROOT)} sha256 {digest}; sources: {(PIN / 'sources').relative_to(ROOT)}", flush=True)
    return tool, PIN / "sources"


def run_case(case_dir, entry, source, kernel, tool):
    """Prepare one file with one entry and translate it. Returns (status, output text or None)."""
    shutil.rmtree(case_dir, ignore_errors=True)
    (case_dir / "sources").mkdir(parents=True)
    (case_dir / "product").mkdir()
    prep = subprocess.run(["sh", str(PREPARE), str(kernel), str(case_dir / "sources"), str(source), entry],
                          cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=PREP_TIMEOUT)
    (case_dir / "prepare.out").write_text(prep.stdout, encoding="utf-8")
    if prep.returncode != 0:
        return f"prepare {prep.returncode}", None
    translated = subprocess.run(
        [str(tool), str(case_dir / "sources" / "recipe.lm2"), str(case_dir / "sources"),
         str(case_dir / "sources" / "program.lm2"), str(case_dir / "product")],
        cwd=case_dir / "product", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=TOOL_TIMEOUT)
    text = translated.stdout
    (case_dir / "tool.out").write_text(text, encoding="utf-8")
    shutil.rmtree(case_dir / "product", ignore_errors=True)
    return f"tool {translated.returncode}", text


def items():
    rows = []
    for number, line in enumerate(ACC.read_text(encoding="utf-8").splitlines(), 1):
        parts = line.split("\t")
        if line.startswith("#") or len(parts) < 4:
            continue
        case, name, entry, expected = parts[0], parts[1], parts[2], parts[3]
        note = parts[4] if len(parts) > 4 else ""
        rows.append({"id": f"a{number:04d}", "kind": "acceptance", "item": case, "file": TESTS / name,
                     "entry": entry, "expected": expected, "note": note})
    for path in sorted(EXAMPLES.glob("*.lm2")):
        rows.append({"id": "e_" + path.stem, "kind": "example", "item": path.stem, "file": path,
                     "entry": path.stem.upper() + "\\run", "expected": "", "note": "a program of the books"})
    return rows


def probe(tool, kernel):
    status, text = run_case(OUT / "probe", PROBE_ENTRY, PROBE, kernel, tool)
    ok = text is not None and REFUSAL in text  # the code may be 11 or 15; the text is the refusal
    print(f"probe: {status}; the refusal is given: {ok}", flush=True)
    return ok


def translate(tool, kernel):
    rows = items()
    OUT.mkdir(parents=True, exist_ok=True)
    counts = {}
    with (OUT / "status.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["id", "kind", "item", "file", "entry", "expected", "note", "status", "array_pointer"])
        for index, row in enumerate(rows, 1):
            if not row["file"].exists():
                status, text = "missing file", None
            else:
                try:
                    status, text = run_case(OUT / row["id"], row["entry"], row["file"], kernel, tool)
                except subprocess.TimeoutExpired:
                    status, text = "timeout", None
            array_pointer = "yes" if text is not None and REFUSAL in text else "no"
            counts[status] = counts.get(status, 0) + 1
            writer.writerow([row["id"], row["kind"], row["item"], str(row["file"].relative_to(ROOT)), row["entry"],
                             row["expected"], row["note"], status, array_pointer])
            if index % 25 == 0 or index == len(rows):
                print(f"{index}/{len(rows)} done", flush=True)
    print("statuses:", "; ".join(f"{k}: {v}" for k, v in sorted(counts.items())), flush=True)


def main():
    if len(sys.argv) != 2 or sys.argv[1] != "all":
        sys.exit(__doc__)
    tool, kernel = pin()
    if not probe(tool, kernel):
        sys.exit("the probe does not give the refusal; nothing was translated")
    translate(tool, kernel)


if __name__ == "__main__":
    main()

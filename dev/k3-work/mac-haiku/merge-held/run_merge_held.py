#!/usr/bin/env python3
# run_merge_held.py (mac-haiku, 27 December 2026): the merge-held rows on kernel 225, on both roads. Road A: the programs of programs/
# through the tool of 225 (run_case_full.py: translation, clang, the program; its exit code is the answer, a number up to 125).
# Road B: the interpreter twins of twins/ through the LM3 runner of 225 (the first line of its output is the answer).
# Output: one row per program: the expected answer, road A (tool words or the exit code), road B (words or the answer), verdict.
#   python3 -B dev/k3-work/mac-haiku/merge-held/run_merge_held.py KERNEL225 TOOL225 RUNNER225 > ROWS.tsv
# Run from the repository root. Every run's folder is under build/mac-haiku/merge-held/.
import pathlib
import re
import subprocess
import sys

KERNEL, TOOL, RUNNER = (pathlib.Path(p).resolve() for p in sys.argv[1:4])
HERE = pathlib.Path("dev/k3-work/mac-haiku/merge-held").resolve()
LABEL = sys.argv[4] if len(sys.argv) > 4 else "k225"
OUT = pathlib.Path("build/mac-haiku/merge-held", LABEL).resolve()
EXPECTED = {"r5x_neighbour_outside": 7, "r6bx_control_outside": 7,
    "r1a_read_store_read": 55, "r1b_store_first": 7, "r2_store_combined_y": 39, "r3_method_inside": 7,
    "r4_root_calls_twice": 79, "r5_neighbour_writes": 7, "r6a_control_row4_k": 79, "r6b_control_row5_k": 7,
    "r7_two_letters": 57,
}
ENTRY = "Probe\\run"


def road_a(name):
    folder = OUT / "A" / name
    folder.mkdir(parents=True, exist_ok=True)
    run = subprocess.run(
        [sys.executable, "-B", "dev/k3-work/mac-haiku/block-l2/run_case_full.py", str(KERNEL), str(TOOL),
         str(HERE / "programs" / f"{name}.lm2"), ENTRY, str(folder)],
        cwd=pathlib.Path(".").resolve(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=1800)
    text = run.stdout
    tool = re.search(r"^tool: (\d+) (.*)$", text, re.M)
    if tool and tool.group(1) != "0":
        return "refused", tool.group(2)[:400]
    exit_ = re.search(r"^program exit: (-?\d+)", text, re.M)
    if exit_:
        return "answer", exit_.group(1)
    return "error", text.strip().splitlines()[-1][:400] if text.strip() else "no output"


def road_b(name):
    folder = OUT / "B" / name
    folder.mkdir(parents=True, exist_ok=True)
    script = HERE / "twins" / f"{name}.lm3"
    run = subprocess.run([str(RUNNER)], cwd=folder, input=f"{script}\n", stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True, timeout=600)
    lines = [l.strip() for l in run.stdout.splitlines() if l.strip()]
    if not lines:
        return "error", "no output"
    first = lines[0]
    return ("answer" if re.fullmatch(r"-?\d+", first) else "refused"), first[:400]


def verdict(name, a, b):
    exp = str(EXPECTED[name])
    if a[0] == "answer" and b[0] == "answer" and a[1] == exp and b[1] == exp:
        return "green"
    if a[0] == "refused" or b[0] == "refused":
        return "refusal"
    return "red"


print("\t".join(["program", "expected", "A tool road: kind", "A tool road: answer or words", "B interpreter road: kind",
                 "B interpreter road: answer or words", "verdict"]))
for name in sorted(EXPECTED):
    a = road_a(name)
    b = road_b(name)
    print("\t".join([name, str(EXPECTED[name]), a[0], a[1], b[0], b[1], verdict(name, a, b)]), flush=True)

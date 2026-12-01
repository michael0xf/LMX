"""Route B on the hosted-style `.lm2` programs: the same text, the clean graph.

For every program: `run` (interpreter); then the ordinary `emit` (not emit-check), l1trans, gcc, link, run.
The observable is the exit code the program sends: the expected code is taken from the program's rows.tsv.
Compile and link commands are those lmxtool graph-check records for a graph row.
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SOURCE = (HERE / "run_forms.py").read_text(encoding="utf-8")
exec(SOURCE.split("sys.path.insert(0, str(HERE))")[0])

CFLAGS = ["-pipe", "-std=c99", "-O0", "-DLMX_OBSERVE_WALK=0", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
          "-Werror=implicit-int", "-Werror=incompatible-pointer-types", "-Werror=discarded-qualifiers",
          "-I", STAGE / "headers", "--param", "ggc-min-heapsize=16384", "--param", "ggc-min-expand=20",
          "-Dmain=l2_generated_main", "-Dlmx_root_launch=l2_driver_root_launch",
          "-Dlmx_root_launch_tapped=l2_driver_root_launch_tapped", "-Dlmx_merge_owned=l2_driver_merge_owned",
          "-Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned", "-Dlmx_merge_used_owned=l2_driver_merge_used_owned",
          "-Dlmx_service_post=l2_driver_service_post"]
FEH = ACCEPTED / "coder-p0a2f02-feh01"


def said(text):
    return " | ".join(line for line in text.splitlines()
                      if line.startswith(("graph:", "lmx:")) or "l2_eternal_driver: exit" in line)[-260:]


# the hosted programs of the earlier runs: name -> (path, expected exit code)
programs = {}
for rows in [Path(a) for a in sys.argv[2:]] or [HERE / "hosted/rows.tsv", HERE / "parent-hosted/rows.tsv", OUT / "run05/hosted-src/rows.tsv"]:
    for line in rows.read_text(encoding="utf-8").splitlines():
        if line.startswith("runs\t"):
            _, path, code, _ = line.split("\t")
            source = Path(path) if Path(path).is_absolute() else rows.parent / path
            programs[source.stem] = (source, int(code))

report = {}
for name, (source, code) in sorted(programs.items()):
    case = RUN / name
    case.mkdir()
    record = {"expected": code}
    entry = ["1", "Main"] if "_entry_" in name else []
    status, text = run([GRAPH, "0", "entry", str(code), "--", "run", source] + entry, STAGE, case / "interp.log", 120)
    record["interp"] = {"exit": status, "said": said(text)}
    lm1, c, obj, exe = case / "p.lm1", case / "p.c", case / "p.o", case / "p-prod.exe"
    steps = [
        ("emit", STAGE, [GRAPH, "0", "entry", "0", "--", "emit", source, lm1, "native"] + entry),
        ("L1", STAGE / "src", [BACK, lm1, c]),
        ("CC", case, [GCC] + CFLAGS + ["-c", c, "-o", obj]),
        ("LD", case, [GCC, obj, RT / "driver.o", FEH / "l2_libc.o", "-Wl,--strip-debug", "-o", exe]),
        ("run", case, [exe, "0", "entry", str(code)]),
    ]
    for phase, cwd, argv in steps:
        status, text = run(argv, cwd, case / (phase + ".log"), 600)
        record[phase] = status
        if phase == "run":
            record["run_said"] = said(text)
        elif status != 0:
            record["said"] = said(text) or " | ".join(text.splitlines()[-3:])[-260:]
            break
    # the same program linked without the harness renames of the launch and the runtime calls: only main is renamed
    if record.get("LD") == 0:
        plain_obj, plain_exe = case / "q.o", case / "q-prod.exe"
        kept = [f for f in CFLAGS if not (str(f).startswith("-Dlmx_"))]
        for phase, argv in (("CCq", [GCC] + kept + ["-c", c, "-o", plain_obj]),
                            ("LDq", [GCC, plain_obj, RT / "driver.o", FEH / "l2_libc.o", "-Wl,--strip-debug", "-o", plain_exe]),
                            ("runq", [plain_exe, "0", "entry", str(code)])):
            status, text = run(argv, case, case / (phase + ".log"), 600)
            record[phase] = status
            if phase == "runq" or status != 0:
                record["runq_said"] = said(text) or " | ".join(text.splitlines()[-2:])[-200:]
                break
        print(name, "plain link: CC", record.get("CCq"), "LD", record.get("LDq"), "run", record.get("runq"), record.get("runq_said", "")[-160:], flush=True)
    report[name] = record
    print(name, "expected", code, "| interp", record["interp"]["exit"], record["interp"]["said"][-90:],
          "| emit", record.get("emit"), "L1", record.get("L1"), "CC", record.get("CC"), "LD", record.get("LD"),
          "run", record.get("run"), (record.get("said") or record.get("run_said") or "")[-130:], flush=True)
(RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

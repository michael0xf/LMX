#!/usr/bin/env python3
"""Step 5 of the acceptance-speed project: compile and run the translated cases with each flag combination.

For each case of a checker run folder (build2/kernel-draft/verification-...), it takes the verified translated.c
and measures, one measurement at a time and with no parallel work:
- the compile of that C with -O0 and -O1, each with ASan+UBSan, with ASan only, and with no sanitizer (six
  combinations), with the wall time, CPU time and peak RSS from /usr/bin/time -v;
- for the cases in RUN_CASES (binding_draft, expression_draft), the run of each compiled executable with the
  checker's environment and the expected exit code of the case, the wrong exits marked.

One CSV row per measurement. Build outputs go to RUN/step5, never to dev/. Runs on WSL Ubuntu only (it needs
/usr/bin/time and GCC with the sanitizer runtimes); see README.md next to this file.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "lmx-dev" / "bootstrap"))
import check_kernel_draft as checker  # noqa: E402  (the checker's own flags, environment and case rules)

TIME = "/usr/bin/time"
CASES = ("base", "binding_draft", "expression_draft", "lower")
RUN_CASES = ("binding_draft", "expression_draft")
OPTIMISATIONS = ("-O0", "-O1")
SANITIZERS = {
    "asan-ubsan": ["-fsanitize=address,undefined", "-fno-sanitize-recover=all", "-fno-omit-frame-pointer"],
    "asan": ["-fsanitize=address", "-fno-omit-frame-pointer"],
    "none": [],
}
# the checker's flags, without its optimisation level and sanitizers (those vary here)
BASE_FLAGS = ["-std=c99", "-g0", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
              "-Wno-unused-function", "-Wno-unused-variable", "-Wno-unused-parameter",
              "-Wno-unused-but-set-variable", "-pthread"]
CSV_FIELDS = ["run", "case", "phase", "optimisation", "sanitizers", "started_utc", "wall_s", "user_s", "sys_s",
              "max_rss_kb", "exit_code", "signal", "expected_exit", "verdict", "timed_out", "c_bytes", "exe_bytes",
              "directory"]
TIME_NUMBER = {
    "user_s": re.compile(r"User time \(seconds\): ([0-9.]+)"),
    "sys_s": re.compile(r"System time \(seconds\): ([0-9.]+)"),
    "max_rss_kb": re.compile(r"Maximum resident set size \(kbytes\): (\d+)"),
    "exit_code": re.compile(r"Exit status: (\d+)"),
    "signal": re.compile(r"Command terminated by signal (\d+)"),
}
ELAPSED = re.compile(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): ([0-9:.]+)")


def utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def available_kb() -> int:
    for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1])
    raise RuntimeError("MemAvailable is not in /proc/meminfo")


def wall_seconds(text: str) -> float:
    seconds = 0.0
    for part in text.split(":"):
        seconds = seconds * 60 + float(part)
    return round(seconds, 3)


def parse_time(text: str) -> dict:
    """The fields of GNU time -v; a field the text does not hold is None."""
    result: dict = {}
    for key, pattern in TIME_NUMBER.items():
        match = pattern.search(text)
        if match is None:
            result[key] = None
        elif key in ("user_s", "sys_s"):
            result[key] = float(match.group(1))
        else:
            result[key] = int(match.group(1))
    elapsed = ELAPSED.search(text)
    result["wall_s"] = wall_seconds(elapsed.group(1)) if elapsed else None
    return result


def verify_c(run: Path, case: str, record: dict) -> Path:
    """The translated C of the case, and only if it is the one the checker verified (its SHA-256 in the report)."""
    path = run / case / "translated.c"
    expected = ((record.get("artifacts") or {}).get("c") or {}).get("sha256")
    if expected is None or not path.is_file():
        raise ValueError(f"{case}: no verified translated.c in {run / case}")
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"{case}: translated.c differs from the checker's verified copy")
    return path


def compile_argv(cc: str, optimisation: str, sanitizers: str, c_file: Path, exe: Path) -> list[str]:
    return [cc, *BASE_FLAGS, optimisation, *SANITIZERS[sanitizers], str(c_file), "-o", str(exe)]


def run_env(case: str, record: dict, sanitizers: str) -> dict:
    """The checker's environment for the case, on this checkout: its root is this repository, not the report's path."""
    env = dict(os.environ)
    env["LMX_KERNEL_TEST_CASE"] = case
    env["LMX_KERNEL_TEST_ROOT"] = str(checker.ROOT)
    env["LMX_KERNEL_TEST_MODULES"] = checker.draft_modules()
    if sanitizers != "none":
        asan = ["detect_leaks=" + ("1" if case in checker.LEAK_CHECKED else "0")]
        if case in checker.REFUSED_ALLOCATION:
            asan.append("allocator_may_return_null=1")
        env["ASAN_OPTIONS"] = ":".join(asan)
        if sanitizers == "asan-ubsan":
            env["UBSAN_OPTIONS"] = "halt_on_error=1:print_stacktrace=1"
    return env


def timed(argv: list[str], cwd: Path, env: dict, stdout: Path, stderr: Path, timeout: float, time_file: Path) -> dict:
    """Run argv under /usr/bin/time -v, one process group, killed as a whole on timeout."""
    started = utc()
    with stdout.open("wb") as out, stderr.open("wb") as err:
        process = subprocess.Popen([TIME, "-v", "-o", str(time_file), *argv], cwd=str(cwd), env=env,
                                   stdout=out, stderr=err, start_new_session=True)
        timed_out = False
        try:
            process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
    measured = parse_time(time_file.read_text(encoding="utf-8", errors="replace") if time_file.exists() else "")
    measured.update(started_utc=started, timed_out=timed_out)
    return measured


def verdict(measured: dict, phase: str, expected: int | None) -> str:
    if measured["timed_out"]:
        return "timeout"
    if phase == "compile":
        return "ok" if measured["exit_code"] == 0 and measured["signal"] is None else "compile-failed"
    if measured["signal"] is not None or measured["exit_code"] != expected:
        return "wrong-exit"
    return "ok"


def plan(cases: list[str]) -> list[tuple]:
    """Every measurement in order: (case, phase, optimisation, sanitizers)."""
    items = []
    for case in cases:
        for optimisation in OPTIMISATIONS:
            for sanitizers in SANITIZERS:
                items.append((case, "compile", optimisation, sanitizers))
                if case in RUN_CASES:
                    items.append((case, "run", optimisation, sanitizers))
    return items


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run", type=Path, help="a checker run folder, e.g. build2/kernel-draft/verification-...")
    parser.add_argument("--cases", default=",".join(CASES), help="comma-separated case names")
    parser.add_argument("--cc", default="gcc", help="C compiler (GCC with the sanitizer runtimes)")
    parser.add_argument("--timeout", type=float, default=3600.0, help="seconds per run of one executable")
    parser.add_argument("--min-free-mb", type=int, default=4096,
                        help="stop before a measurement when MemAvailable is below this (default 4096)")
    parser.add_argument("--out", type=Path, help="output folder (default RUN/step5); must not hold a CSV yet")
    parser.add_argument("--dry-run", action="store_true", help="print the plan and check the inputs; run nothing")
    args = parser.parse_args(argv)
    if not args.dry_run and not Path(TIME).is_file():
        parser.error(f"{TIME} is missing: install the 'time' package")
    cases = [name.strip() for name in args.cases.split(",") if name.strip()]
    unknown = [name for name in cases if name not in CASES]
    if unknown:
        parser.error(f"not a case of this study: {', '.join(unknown)}")
    report = json.loads((args.run / "report.json").read_text(encoding="utf-8"))
    records = {record["case"]: record for record in report["cases"]}
    missing = [name for name in cases if name not in records]
    if missing:
        parser.error(f"not in the run folder's report: {', '.join(missing)}")
    c_files = {name: verify_c(args.run, name, records[name]) for name in cases}
    items = plan(cases)
    if args.dry_run:
        for case, phase, optimisation, sanitizers in items:
            print(f"{case:18} {phase:8} {optimisation} {sanitizers}")
        print(f"{len(items)} measurements; C inputs verified: " + ", ".join(f"{n} ({c_files[n].stat().st_size} B)"
                                                                    for n in cases))
        return 0
    out = args.out or (args.run / "step5")
    out.mkdir(parents=True, exist_ok=True)
    csv_path = out / "step5.csv"
    if csv_path.exists():
        parser.error(f"{csv_path} exists: move it away first, the study does not append to a result")
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=CSV_FIELDS)
        writer.writeheader()
        stream.flush()
        for case, phase, optimisation, sanitizers in items:
            if available_kb() < args.min_free_mb * 1024:
                print(f"stopped before {case} {phase} {optimisation} {sanitizers}: MemAvailable below the guard",
                      file=sys.stderr)
                return 3
            record = records[case]
            directory = out / case / f"{optimisation[1:]}-{sanitizers}"
            directory.mkdir(parents=True, exist_ok=True)
            exe = directory / "program"
            row = {"run": args.run.name, "case": case, "phase": phase, "optimisation": optimisation,
                   "sanitizers": sanitizers, "directory": str(directory.relative_to(out))}
            if phase == "run" and not exe.is_file():
                # the compile of this combination did not produce an executable: nothing to run
                row.update(verdict="not-run", expected_exit=record.get("expectedExitCode", 0), c_bytes="", exe_bytes="")
                writer.writerow({**{field: "" for field in CSV_FIELDS}, **row})
                stream.flush()
                print(f"{case} run {optimisation} {sanitizers}: not-run (no executable)", flush=True)
                continue
            if phase == "compile":
                measured = timed(compile_argv(args.cc, optimisation, sanitizers, c_files[case], exe),
                                 directory, dict(os.environ), directory / "compile.out", directory / "compile.log",
                                 args.timeout, directory / "time-compile.txt")
                row.update(verdict=verdict(measured, "compile", 0), expected_exit=0)
                row["c_bytes"] = c_files[case].stat().st_size
                row["exe_bytes"] = exe.stat().st_size if exe.is_file() else ""
            else:
                expected = record.get("expectedExitCode", 0)
                measured = timed([str(exe)], directory, run_env(case, record, sanitizers),
                                 directory / "run.out", directory / "run.err", args.timeout,
                                 directory / "time-run.txt")
                row.update(verdict=verdict(measured, "run", expected), expected_exit=expected)
                row["c_bytes"] = ""
                row["exe_bytes"] = exe.stat().st_size if exe.is_file() else ""
            row.update({key: measured[key] for key in ("started_utc", "wall_s", "user_s", "sys_s", "max_rss_kb",
                                                        "exit_code", "signal", "timed_out")})
            writer.writerow(row)
            stream.flush()
            print(f"{case} {phase} {optimisation} {sanitizers}: {row['verdict']} wall {row['wall_s']} s, "
                  f"RSS {row['max_rss_kb']} kB", flush=True)
    print(f"CSV: {csv_path}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

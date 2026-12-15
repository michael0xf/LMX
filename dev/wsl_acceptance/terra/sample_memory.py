"""Sample Linux process memory during one already-running draft check.

This observer starts no build or test and stops with the observed checker.
Each round measures every live descendant, including unfamiliar executables.
RSS/PSS are sampled; VmHWM is a lifetime mark observed while a process is alive.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
import time


MEMORY = {"MemTotal", "MemFree", "MemAvailable", "Cached", "SReclaimable", "SwapTotal", "SwapFree"}
STATUS = {"VmHWM", "VmRSS", "VmSize", "VmSwap", "Threads"}
ROLLUP = {"Rss", "Pss", "Pss_Anon", "Pss_File", "Private_Clean", "Private_Dirty",
          "Private_Hugetlb", "Anonymous", "Swap", "SwapPss"}
COMPILERS = {"cc1", "gcc", "clang", "tcc", "compiler"}
BUILD_PSS_LIMIT = 1_000_000_000
DEFAULT_TREE = "lmx-dev/kernel-draft"


def selected_tree(root: Path, tree_root: str):
    # This script is also used through stdin with an explicit checkout root.
    # Select the shared policy from that checkout after the root is known.
    if __file__ != "<stdin>":
        repository = Path(__file__).resolve().parents[3]
    else:
        repository = root.resolve()
    if str(repository) not in sys.path:
        sys.path.insert(0, str(repository))
    from tools.lmx_dev.tree_selection import select_tree
    return select_tree(root, tree_root, require_exists=False)


def numeric_fields(text: str, names: set[str]) -> dict[str, int]:
    result = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) > 1 and parts[0].endswith(":") and parts[0][:-1] in names and parts[1].isdigit():
            result[parts[0][:-1]] = int(parts[1])
    return result


def proc_stat(path: Path) -> tuple[int, str, int]:
    text = (path / "stat").read_text()
    fields = text[text.rindex(")") + 2:].split()
    return int(fields[1]), fields[0], int(fields[19])


def process_table(proc: Path) -> dict[int, tuple[int, str, int]]:
    result = {}
    for path in proc.iterdir():
        if not path.name.isdigit():
            continue
        try:
            result[int(path.name)] = proc_stat(path)
        except (OSError, ValueError, IndexError):
            continue
    return result


def descendants(checker: int, parent: dict[int, int]) -> set[int]:
    found = {checker}
    while True:
        children = {pid for pid, ppid in parent.items() if ppid in found}
        if children <= found:
            return found
        found.update(children)


def classify(args: list[str], run_root: Path | None, compiler: Path | None) -> tuple[str, str | None]:
    if not args:
        return "other", None
    name, command = Path(args[0]).name, " ".join(args)
    case = None
    if run_root is not None:
        prefix = str(run_root).replace("\\", "/").rstrip("/") + "/"
        for arg in args:
            normalized = arg.replace("\\", "/")
            if normalized.startswith(prefix) and "/" in normalized[len(prefix):]:
                case = normalized[len(prefix):].split("/", 1)[0]
                break
    if name in {"cc1", "cc1plus"}:
        return "cc1", case
    if name == "gcc" or re.fullmatch(r".*-gcc(?:-[0-9.]+)?", name):
        return "gcc", case
    if re.fullmatch(r"(?:.*-)?clang(?:-[0-9.]+)?", name):
        return "clang", case
    if re.fullmatch(r"(?:.*-)?tcc(?:-[0-9.]+)?", name):
        return "tcc", case
    if compiler is not None and Path(args[0]) == compiler:
        return "compiler", case
    if name == "program" or name == "program.exe":
        return "test", case
    if name.startswith("python"):
        if any(Path(arg).name in {"bootstrap.py", "bootstrap_worker.py"} for arg in args[1:]):
            return "bootstrap", case
        if "check_kernel_draft.py" in command:
            return "checker", case
        return "python", case
    return "other", case


def report_run(log: Path, root: Path, tree_root: str = DEFAULT_TREE) -> Path | None:
    try:
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    for line in lines:
        if line.startswith("Report: "):
            tree = selected_tree(root, tree_root)
            allowed = tree.output
            report = Path(os.path.abspath(line.removeprefix("Report: ")))
            if (allowed.resolve() != allowed or report.resolve() != report or report.name != "report.json"
                    or not report.parent.is_relative_to(allowed)):
                raise ValueError(f"Report path outside the selected run directory: {report}")
            return report.parent
    return None


def sample(proc: Path, checker: int, root: Path, report_log: Path,
           compiler: Path | None = None, checker_start: int | None = None,
           tree_root: str = DEFAULT_TREE) -> dict:
    started = time.monotonic_ns()
    table = process_table(proc)
    identity = table.get(checker)
    live = identity is not None and identity[1] not in {"Z", "X"} and (
        checker_start is None or identity[2] == checker_start
    )
    row = {"utc": datetime.now(timezone.utc).isoformat(), "treeRoot": tree_root, "checkerAlive": live,
           "checkerStartTicks": identity[2] if live else None,
           "memoryKiB": numeric_fields((proc / "meminfo").read_text(), MEMORY), "processes": [],
           "missingPssPids": [], "treePssBytes": 0, "compilerTreePssBytes": 0}
    run_root = report_run(report_log, root, tree_root)
    row["runDirectory"] = str(run_root) if run_root else None
    if not live:
        return row
    parents = {pid: info[0] for pid, info in table.items()}
    live_pids = {pid for pid in descendants(checker, parents) if table[pid][1] not in {"Z", "X"}}
    for pid in sorted(live_pids):
        path = proc / str(pid)
        item = {"pid": pid, "role": "other", "case": None}
        try:
            args = [os.fsdecode(arg) for arg in (path / "cmdline").read_bytes().split(b"\0") if arg]
            item["role"], item["case"] = classify(args, run_root, compiler)
            if item["role"] == "test" and item["case"] == "lower_case":
                if any(entry.startswith(b"LMX_LOWER_OUT=") for entry in (path / "environ").read_bytes().split(b"\0")):
                    item["role"] = "p5"
        except OSError:
            pass
        status, memory = {}, {}
        try:
            status = numeric_fields((path / "status").read_text(), STATUS)
        except OSError:
            pass
        try:
            memory = numeric_fields((path / "smaps_rollup").read_text(), ROLLUP)
        except OSError:
            pass
        try:
            if proc_stat(path)[2] == table[pid][2]:
                item.update(status)
                item.update(memory)
        except (OSError, ValueError, IndexError):
            pass
        if "Pss" not in item:
            item["smapsUnavailable"] = True
            row["missingPssPids"].append(pid)
        if item["case"] and run_root is not None:
            for source_name in ("translated.c", "program.c"):
                source = run_root / item["case"] / source_name
                try:
                    item["cBytes"] = source.stat().st_size
                except OSError:
                    continue
                break
        row["processes"].append(item)
    compiler_tree = set()
    for item in row["processes"]:
        if item["role"] in COMPILERS:
            compiler_tree.update(descendants(item["pid"], parents))
    for item in row["processes"]:
        item["compilerTree"] = item["pid"] in compiler_tree
        pss_bytes = item.get("Pss", 0) * 1024
        row["treePssBytes"] += pss_bytes
        if item["compilerTree"]:
            row["compilerTreePssBytes"] += pss_bytes
    row["captureMilliseconds"] = (time.monotonic_ns() - started) / 1_000_000
    return row


def record_sample(summary: dict, row: dict) -> None:
    if row.get("runDirectory") is not None:
        summary["runDirectory"] = row["runDirectory"]
    if not row["checkerAlive"]:
        summary["checkerExitObserved"] = summary["samples"] != 0
        return
    summary["samples"] += 1
    if row["missingPssPids"]:
        summary["incompleteSamples"] += 1
    summary["checkerStartTicks"] = row["checkerStartTicks"]
    if summary["firstSampleUtc"] is None:
        summary["firstSampleUtc"] = row["utc"]
    summary["lastSampleUtc"] = row["utc"]
    summary["maxCaptureMilliseconds"] = max(summary["maxCaptureMilliseconds"], row["captureMilliseconds"])
    for field, key in (("treePssBytes", "treePeakPss"), ("compilerTreePssBytes", "compilerTreePeakPss")):
        if summary[key]["utc"] is None or row[field] > summary[key]["bytes"]:
            summary[key] = {"bytes": row[field], "utc": row["utc"], "missingPssPids": row["missingPssPids"]}
    for item in row["processes"]:
        phase = "compiler" if item["compilerTree"] else item["role"]
        peaks = summary["processPeakRssBytes"]
        if phase in peaks and "VmHWM" in item:
            peaks[phase] = max(peaks[phase], item["VmHWM"] * 1024)


def new_summary(interval: float, output: Path, checker: int, compiler: Path | None,
                tree_root: str = DEFAULT_TREE) -> dict:
    return {
        "intervalSeconds": interval, "sampleLog": str(output), "checkerPid": checker, "treeRoot": tree_root,
        "compilerPath": str(compiler) if compiler is not None else None,
        "checkerStartTicks": None, "checkerExitObserved": False, "samples": 0, "runDirectory": None,
        "incompleteSamples": 0, "firstSampleUtc": None, "lastSampleUtc": None,
        "maxCaptureMilliseconds": 0,
        "treePeakPss": {"bytes": 0, "utc": None, "missingPssPids": []},
        "compilerTreePeakPss": {"bytes": 0, "utc": None, "missingPssPids": []},
        "processPeakRssBytes": {"compiler": 0, "bootstrap": 0, "p5": 0, "test": 0},
        "pssLimitBytes": BUILD_PSS_LIMIT,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, help="Checkout root, required when reading this script from stdin.")
    parser.add_argument("--tree-root", default=DEFAULT_TREE,
                        help="Repository-relative kernel tree whose report is sampled.")
    parser.add_argument("--checker-pid", type=int, required=True)
    parser.add_argument("--report-log", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--summary", type=Path, help="Write sampled peaks and coverage to this JSON file.")
    parser.add_argument("--compiler", type=Path, help="Invoked compiler path for drivers with a custom name.")
    parser.add_argument("--interval", type=float, default=10.0)
    args = parser.parse_args()
    if args.checker_pid < 1 or not 0.1 <= args.interval <= 300:
        parser.error("checker-pid must be positive and interval between 0.1 and 300 seconds")
    if args.root is not None:
        root = args.root.resolve()
    elif __file__ == "<stdin>":
        parser.error("--root is required when reading the script from stdin")
    else:
        root = Path(__file__).resolve().parents[3]
    try:
        tree = selected_tree(root, args.tree_root)
    except ValueError as error:
        parser.error(str(error))
    output = args.output.resolve()
    summary_path = args.summary.resolve() if args.summary is not None else None
    for path in (output, summary_path):
        if path is not None and not path.is_relative_to((root / "build").resolve()):
            parser.error("generated reports must be under this checkout's build/")
    if summary_path == output or summary_path is not None and summary_path.exists():
        parser.error("the summary must be a new file distinct from the sample log")
    compiler = args.compiler.absolute() if args.compiler is not None else None
    summary = new_summary(args.interval, output, args.checker_pid, compiler, tree.name)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8", buffering=1) as stream:
        while True:
            row = sample(Path("/proc"), args.checker_pid, root, args.report_log,
                         compiler, summary["checkerStartTicks"], tree.name)
            stream.write(json.dumps(row, separators=(",", ":")) + "\n")
            record_sample(summary, row)
            if not row["checkerAlive"]:
                break
            time.sleep(args.interval)
    if summary_path is not None:
        summary_path.parent.mkdir(parents=True, exist_ok=True)
        with summary_path.open("x", encoding="utf-8") as stream:
            json.dump(summary, stream, indent=2)
            stream.write("\n")
    return 0 if summary["samples"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

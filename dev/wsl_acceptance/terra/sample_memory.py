"""Sample Linux process memory during one already-running draft check.

This observer starts no build or test and stops when the checker exits. RSS/PSS
are instantaneous; VmHWM is a process lifetime high-water mark observed while
the process is alive. Short-lived processes may be missed between samples.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import time


MEMORY = {"MemTotal", "MemFree", "MemAvailable", "Cached", "SReclaimable", "SwapTotal", "SwapFree"}
STATUS = {"VmHWM", "VmRSS", "VmSize", "VmSwap", "Threads"}
ROLLUP = {"Rss", "Pss", "Pss_Anon", "Pss_File", "Private_Clean", "Private_Dirty",
          "Private_Hugetlb", "Anonymous", "Swap", "SwapPss"}


def numeric_fields(text: str, names: set[str]) -> dict[str, int]:
    result = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) > 1 and parts[0].endswith(":") and parts[0][:-1] in names and parts[1].isdigit():
            result[parts[0][:-1]] = int(parts[1])
    return result


def parents(proc: Path) -> tuple[dict[int, int], set[int]]:
    result, zombies = {}, set()
    for path in proc.iterdir():
        if not path.name.isdigit():
            continue
        try:
            text = (path / "stat").read_text()
            fields = text[text.rindex(")") + 2:].split()
            pid = int(path.name)
            result[pid] = int(fields[1])
            if fields[0] == "Z":
                zombies.add(pid)
        except (OSError, ValueError, IndexError):
            continue
    return result, zombies


def descendants(checker: int, parent: dict[int, int]) -> set[int]:
    found = {checker}
    while True:
        children = {pid for pid, ppid in parent.items() if ppid in found}
        if children <= found:
            return found
        found.update(children)


def classify(args: list[str], run_root: Path) -> tuple[str | None, str | None]:
    if not args:
        return None, None
    name, command = Path(args[0]).name, " ".join(args)
    prefix = str(run_root).replace("\\", "/").rstrip("/") + "/"
    case = None
    for arg in args:
        normalized = arg.replace("\\", "/")
        if normalized.startswith(prefix) and "/" in normalized[len(prefix):]:
            case = normalized[len(prefix):].split("/", 1)[0]
            break
    if name == "cc1":
        return "cc1", case
    if name == "gcc" or re.fullmatch(r".*-gcc(?:-[0-9.]+)?", name):
        return "gcc", case
    if name == "program" or name == "program.exe":
        return "test", case
    if name.startswith("python"):
        if "bootstrap_worker.py" in command:
            return "bootstrap", case
        if "check_kernel_draft.py" in command:
            return "checker", case
        return "python", case
    return None, case


def report_run(log: Path, root: Path) -> Path | None:
    try:
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    for line in lines:
        if line.startswith("Report: "):
            report = Path(line.removeprefix("Report: ")).resolve()
            allowed = (root / "build/kernel-draft").resolve()
            if report.name != "report.json" or not report.parent.is_relative_to(allowed):
                raise ValueError(f"Report path outside the draft run directory: {report}")
            return report.parent
    return None


def sample(proc: Path, checker: int, root: Path, report_log: Path) -> dict:
    parent, zombies = parents(proc)
    live = checker in parent and checker not in zombies
    row = {"utc": datetime.now(timezone.utc).isoformat(), "checkerAlive": live,
           "memoryKiB": numeric_fields((proc / "meminfo").read_text(), MEMORY), "processes": []}
    run_root = report_run(report_log, root)
    row["runDirectory"] = str(run_root) if run_root else None
    if not live or run_root is None:
        return row
    for pid in sorted(descendants(checker, parent)):
        path = proc / str(pid)
        try:
            args = [os.fsdecode(arg) for arg in (path / "cmdline").read_bytes().split(b"\0") if arg]
            role, case = classify(args, run_root)
            if role is None:
                continue
            item = {"pid": pid, "role": role, "case": case}
            item.update(numeric_fields((path / "status").read_text(), STATUS))
            try:
                item.update(numeric_fields((path / "smaps_rollup").read_text(), ROLLUP))
            except OSError:
                item["smapsUnavailable"] = True
            if case:
                source = run_root / case / "translated.c"
                if source.is_file():
                    item["cBytes"] = source.stat().st_size
            row["processes"].append(item)
        except (OSError, ValueError, ProcessLookupError):
            continue
    return row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, help="Checkout root, required when reading this script from stdin.")
    parser.add_argument("--checker-pid", type=int, required=True)
    parser.add_argument("--report-log", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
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
    output = args.output.resolve()
    if not output.is_relative_to((root / "build").resolve()):
        parser.error("the generated sample log must be under this checkout's build/")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8", buffering=1) as stream:
        while True:
            row = sample(Path("/proc"), args.checker_pid, root, args.report_log)
            stream.write(json.dumps(row, separators=(",", ":")) + "\n")
            if not row["checkerAlive"]:
                break
            time.sleep(args.interval)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

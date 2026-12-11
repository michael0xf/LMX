#!/usr/bin/env python3
"""Compare two checker reports (report.json): the base run and the new run of the acceptance.

Prints, for the cases of both runs:
- the verdicts, each case with every difference marked (result, exit code, a case missing on one side);
- the stage seconds per case (translate, compile, execute), their totals, and the wall time from the first start to
  the last finish of the cases;
- the C bytes and the composition of the C (cComposition), when a report has them;
- the peak memory per stage, when a report has it.

Exit status 1 when any verdict differs (a result, an exit code, or a case missing on one side); 0 otherwise.
Standard library only; it reads the reports and writes nothing.

Usage: compare_reports.py BASE NEW   (each a report.json or the folder that holds it)
"""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import sys

MISSING = "-"


def load(path: Path) -> dict:
    target = path / "report.json" if path.is_dir() else path
    return json.loads(target.read_text(encoding="utf-8"))


def by_case(report: dict) -> dict[str, dict]:
    return {case["case"]: case for case in report.get("cases", [])}


def exit_of(case: dict) -> int | None:
    """The exit code that decides the verdict: the run's, else the compile's when there was no run."""
    execution = case.get("execution") or {}
    if execution.get("exitCode") is not None:
        return execution["exitCode"]
    return (case.get("compilation") or {}).get("exitCode")


def stage_seconds(case: dict) -> dict[str, float | None]:
    return {"translate": (case.get("translation") or {}).get("seconds"),
            "compile": (case.get("compilation") or {}).get("durationSeconds"),
            "execute": (case.get("execution") or {}).get("durationSeconds")}


def peaks(case: dict) -> dict[str, float | None]:
    """Peak memory per stage in MB: the translator's own peak, the compiler's and the program's when measured."""
    translation = case.get("translation") or {}
    compilation = (case.get("compilation") or {}).get("memory") or {}
    execution = (case.get("execution") or {}).get("memory") or {}
    return {"translate": translation.get("processPeakRssMb"),
            "compile": compilation.get("peakRssMb"),
            "execute": execution.get("peakRssMb")}


def composition(case: dict) -> dict[str, int | None]:
    kinds = case.get("cComposition") or {}
    c_bytes = ((case.get("artifacts") or {}).get("c") or {}).get("bytes")
    return {"bytes": c_bytes if c_bytes is not None else kinds.get("totalBytes"),
            "body": kinds.get("bodyBytes"), "numeric": kinds.get("numericArrayBytes"), "rest": kinds.get("restBytes")}


def wall_seconds(report: dict) -> float | None:
    """From the first start to the last finish of the cases; the report's own times when the cases have none."""
    starts, finishes = [], []
    for case in report.get("cases", []):
        if case.get("startedUtc"):
            starts.append(datetime.fromisoformat(case["startedUtc"]))
        if case.get("finishedUtc"):
            finishes.append(datetime.fromisoformat(case["finishedUtc"]))
    if not starts or not finishes:
        if report.get("startedUtc") and report.get("finishedUtc"):
            return round((datetime.fromisoformat(report["finishedUtc"])
                          - datetime.fromisoformat(report["startedUtc"])).total_seconds(), 3)
        return None
    return round((max(finishes) - min(starts)).total_seconds(), 3)


def verdict_differences(base: dict[str, dict], new: dict[str, dict]) -> list[tuple[str, str, str]]:
    """(case, what differs, detail) for every difference; a case on one side only is a difference."""
    differences = []
    for name in sorted(set(base) | set(new)):
        if name not in new:
            differences.append((name, "missing", "in the base run only"))
            continue
        if name not in base:
            differences.append((name, "missing", "in the new run only"))
            continue
        if base[name].get("result") != new[name].get("result"):
            differences.append((name, "result", f"{base[name].get('result')} -> {new[name].get('result')}"))
        if exit_of(base[name]) != exit_of(new[name]):
            differences.append((name, "exit code", f"{exit_of(base[name])} -> {exit_of(new[name])}"))
    return differences


def fmt(value) -> str:
    if value is None:
        return MISSING
    if isinstance(value, float):
        return f"{value:.2f}"
    return str(value)


def table(header: list[str], rows: list[list[str]]) -> str:
    widths = [max(len(header[i]), *(len(row[i]) for row in rows)) if rows else len(header[i])
              for i in range(len(header))]
    lines = ["  ".join(text.ljust(widths[i]) for i, text in enumerate(header))]
    lines += ["  ".join(text.ljust(widths[i]) for i, text in enumerate(row)) for row in rows]
    return "\n".join(lines)


def compare(base_report: dict, new_report: dict) -> tuple[str, int]:
    base, new = by_case(base_report), by_case(new_report)
    names = sorted(set(base) | set(new))
    out = []
    differences = verdict_differences(base, new)
    out.append("VERDICTS")
    rows = []
    for name in names:
        b = base.get(name, {})
        n = new.get(name, {})
        marks = [f"{what}: {detail}" for case, what, detail in differences if case == name]
        rows.append([name, fmt(b.get("result")) if b else MISSING, fmt(n.get("result")) if n else MISSING,
                     fmt(exit_of(b)) if b else MISSING, fmt(exit_of(n)) if n else MISSING,
                     "; ".join(marks) if marks else "same"])
    out.append(table(["case", "base", "new", "base exit", "new exit", "difference"], rows))
    out.append(f"{len(differences)} difference(s)")
    out.append("")
    out.append("STAGE SECONDS (base / new)")
    stage_rows, totals = [], {"base": {k: 0.0 for k in ("translate", "compile", "execute")},
                              "new": {k: 0.0 for k in ("translate", "compile", "execute")}}
    for name in names:
        bs = stage_seconds(base[name]) if name in base else {}
        ns = stage_seconds(new[name]) if name in new else {}
        row = [name]
        for stage in ("translate", "compile", "execute"):
            row.append(f"{fmt(bs.get(stage))} / {fmt(ns.get(stage))}")
            totals["base"][stage] += bs.get(stage) or 0.0
            totals["new"][stage] += ns.get(stage) or 0.0
        stage_rows.append(row)
    stage_rows.append(["TOTAL"] + [f"{totals['base'][s]:.2f} / {totals['new'][s]:.2f}"
                                   for s in ("translate", "compile", "execute")])
    out.append(table(["case", "translate", "compile", "execute"], stage_rows))
    base_wall, new_wall = wall_seconds(base_report), wall_seconds(new_report)
    out.append(f"wall time, first start to last finish: base {fmt(base_wall)} s, new {fmt(new_wall)} s")
    out.append("")
    out.append("C BYTES AND COMPOSITION (base / new)")
    comp_rows = []
    for name in names:
        bc = composition(base[name]) if name in base else {}
        nc = composition(new[name]) if name in new else {}
        if not any(bc.values()) and not any(nc.values()):
            continue
        comp_rows.append([name] + [f"{fmt(bc.get(k))} / {fmt(nc.get(k))}" for k in ("bytes", "body", "numeric", "rest")])
    if comp_rows:
        out.append(table(["case", "C bytes", "bodies", "numeric arrays", "rest"], comp_rows))
    else:
        out.append("no C bytes or composition in these reports")
    out.append("")
    out.append("PEAK MEMORY, MB (base / new)")
    peak_rows = []
    for name in names:
        bp = peaks(base[name]) if name in base else {}
        np_ = peaks(new[name]) if name in new else {}
        if all(v is None for v in list(bp.values()) + list(np_.values())):
            continue
        peak_rows.append([name] + [f"{fmt(bp.get(s))} / {fmt(np_.get(s))}" for s in ("translate", "compile", "execute")])
    if peak_rows:
        out.append(table(["case", "translate", "compile", "execute"], peak_rows))
    else:
        out.append("no peak memory in these reports")
    return "\n".join(out) + "\n", (1 if differences else 0)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("base", type=Path, help="report.json of the base run, or its folder")
    parser.add_argument("new", type=Path, help="report.json of the new run, or its folder")
    args = parser.parse_args(argv)
    text, status = compare(load(args.base), load(args.new))
    sys.stdout.write(text)
    return status


if __name__ == "__main__":
    sys.exit(main())

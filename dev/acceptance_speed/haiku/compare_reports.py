#!/usr/bin/env python3
"""Compare two checker reports (report.json): the base run and the new run of the acceptance.

Prints, for the cases of both runs:
- the verdicts, each case with every difference marked (result, exit code, a case missing on one side);
- the stage seconds per case (translate, compile, execute), their totals, and elapsed time for the whole checker run;
- the C bytes and the composition of the C (cComposition), when a report has them;
- the peak memory per stage, when a report has it.

Exit status 1 for a difference in verdicts or coverage, or a stale or cancelled report.
With --same-outputs, also require equal C and, for ordinary cases, closure-manifest SHA-256.
With --toolchain-control, compare checked GCC with fast TinyCC on the same inputs.
Standard library only; it reads the reports and writes nothing.

Usage: compare_reports.py [--same-outputs] [--toolchain-control] BASE NEW
"""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import sys

MISSING = "-"


def load(path: Path) -> dict:
    target = path / "report.json" if path.is_dir() else path
    return json.loads(target.read_text(encoding="utf-8"))


def by_case(report: dict) -> dict[str, dict]:
    if not report["cases"]:
        raise ValueError("report has no ordinary cases")
    cases = {}
    for prefix, group in (("", report["cases"]), ("lowered ", report.get("lowered", []))):
        for case in group:
            name = prefix + case["case"]
            if name in cases:
                raise ValueError(f"duplicate case {name!r} in {report.get('runId', 'report')}")
            cases[name] = case
    return cases


def exit_of(case: dict) -> int | None:
    """Exit code from the last recorded stage that returned one."""
    for stage in ("execution", "compilation", "lowering", "service"):
        code = (case.get(stage) or {}).get("exitCode")
        if code is not None:
            return code
    return None


def stage_seconds(case: dict) -> dict[str, float | None]:
    translate = (case.get("lowering") or {}).get("durationSeconds")
    if translate is None:
        translate = (case.get("translation") or {}).get("seconds")
    return {"translate": translate,
            "compile": (case.get("compilation") or {}).get("durationSeconds"),
            "execute": (case.get("execution") or {}).get("durationSeconds")}


def peaks(case: dict) -> dict[str, float | None]:
    """Peak memory per stage in MB: the translator's own peak, the compiler's and the program's when measured."""
    translation = (case.get("translation") or {}).get("processPeakRssMb")
    if translation is None:
        translation = ((case.get("lowering") or {}).get("memory") or {}).get("peakRssMb")
    compilation = (case.get("compilation") or {}).get("memory") or {}
    execution = (case.get("execution") or {}).get("memory") or {}
    return {"translate": translation,
            "compile": compilation.get("peakRssMb"),
            "execute": execution.get("peakRssMb")}


def composition(case: dict) -> dict[str, int | None]:
    kinds = case.get("cComposition") or {}
    c_bytes = ((case.get("artifacts") or {}).get("c") or {}).get("bytes")
    return {"bytes": c_bytes if c_bytes is not None else kinds.get("totalBytes"),
            "body": kinds.get("bodyBytes"), "numeric": kinds.get("numericArrayBytes"), "rest": kinds.get("restBytes")}


def wall_seconds(report: dict) -> float | None:
    """The batch is translated before the first per-case clock starts."""
    if not report.get("startedUtc") or not report.get("finishedUtc"):
        return None
    return round((datetime.fromisoformat(report["finishedUtc"])
                  - datetime.fromisoformat(report["startedUtc"])).total_seconds(), 3)


def valid_sha256(value: object) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def verdict_differences(base: dict[str, dict], new: dict[str, dict],
                        same_outputs: bool = False) -> list[tuple[str, str, str]]:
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
        elif bool(base[name].get("execution")) != bool(new[name].get("execution")):
            differences.append((name, "native execution", "only one run reached the program"))
        for field in ("entry", "expectedExitCode"):
            if base[name].get(field) != new[name].get(field):
                differences.append((name, field, f"{base[name].get(field)} -> {new[name].get(field)}"))
        if name.startswith("lowered "):
            for stage in ("lowering", "compilation", "execution"):
                left = base[name].get(stage) or {}
                right = new[name].get(stage) or {}
                if (left.get("execution"), left.get("exitCode")) != (right.get("execution"), right.get("exitCode")):
                    differences.append((name, stage, "stage state or exit code differs"))
        if same_outputs:
            kinds = ("c",) if name.startswith("lowered ") else ("c", "manifest")
            for kind in kinds:
                left = base[name].get("artifacts", {}).get(kind, {}).get("sha256")
                right = new[name].get("artifacts", {}).get(kind, {}).get("sha256")
                if not all(valid_sha256(h) for h in (left, right)):
                    differences.append((name, kind, "missing or invalid SHA-256"))
                elif left != right:
                    differences.append((name, kind, f"{left} -> {right}"))
    return differences


def control_differences(base: dict, new: dict) -> list[str]:
    differences = []
    left_hash = base.get("inputsBeforeSha256")
    right_hash = new.get("inputsBeforeSha256")
    if not valid_sha256(left_hash) or left_hash != right_hash:
        differences.append("input snapshot SHA-256 is missing or differs")
    for label, report, family, profile, sanitizers in (
        ("base", base, "gcc", "checked", {"address", "undefined"}),
        ("new", new, "tcc", "fast", set()),
    ):
        compiler = report.get("compiler") or {}
        if compiler.get("family") != family or compiler.get("profile") != profile:
            differences.append(f"{label} report must use {family} with profile {profile}")
        if not valid_sha256((compiler.get("underlying") or {}).get("sha256")):
            differences.append(f"{label} report has no compiler SHA-256")
        coverage = report.get("sanitizers") or {}
        if coverage.get("enabled") is not bool(sanitizers) or set(coverage.get("options", ())) != sanitizers:
            differences.append(f"{label} report has unexpected sanitizer coverage")
        if report.get("result") != "passed" or report.get("stale") is not False or not report.get("finishedUtc"):
            differences.append(f"{label} report does not establish a fresh completed pass")
        for name, case in by_case(report).items():
            if case.get("result") != "passed" or case.get("stale") is not False:
                differences.append(f"{label} {name}: no fresh case pass")
            generator = "lowering" if name.startswith("lowered ") else "service"
            exits = ((generator, 0), ("compilation", 0), ("execution", case.get("expectedExitCode")))
            for stage, expected in exits:
                process = case.get(stage) or {}
                if expected is None or process.get("execution") != "completed" or process.get("exitCode") != expected:
                    differences.append(f"{label} {name}: {stage} did not complete with its expected exit code")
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


def compare(base_report: dict, new_report: dict, same_outputs: bool = False,
            toolchain_control: bool = False) -> tuple[str, int]:
    base, new = by_case(base_report), by_case(new_report)
    names = sorted(set(base) | set(new))
    out = []
    differences = verdict_differences(base, new, same_outputs)
    report_differences = []
    for label, report in (("base", base_report), ("new", new_report)):
        for field in ("stale", "cancelled"):
            if report.get(field):
                report_differences.append(f"{label} report is {field}")
    for field in ("result", "target"):
        if base_report.get(field) != new_report.get(field):
            report_differences.append(f"report {field}: {base_report.get(field)} -> {new_report.get(field)}")
    if toolchain_control:
        report_differences.extend(control_differences(base_report, new_report))
    else:
        for field in ("enabled", "options", "leakCheck", "refusedAllocation"):
            if base_report.get("sanitizers", {}).get(field) != new_report.get("sanitizers", {}).get(field):
                report_differences.append(f"sanitizer coverage differs: {field}")
    if base.keys() == new.keys() and list(base) != list(new):
        report_differences.append("case order differs")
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
    out.extend(report_differences)
    out.append(f"{len(differences) + len(report_differences)} difference(s)")
    if toolchain_control:
        out.append("Checked the input snapshot, GCC ASan/UBSan baseline and fast TinyCC result.")
    if same_outputs:
        out.append("Compared all recorded C hashes and the closure manifests of the ordinary cases.")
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
    out.append(f"wall time, whole report: base {fmt(base_wall)} s, new {fmt(new_wall)} s")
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
    return "\n".join(out) + "\n", int(bool(differences or report_differences))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("base", type=Path, help="report.json of the base run, or its folder")
    parser.add_argument("new", type=Path, help="report.json of the new run, or its folder")
    parser.add_argument("--same-outputs", action="store_true",
                        help="require matching C hashes and ordinary closure-manifest hashes")
    parser.add_argument("--toolchain-control", action="store_true",
                        help="require a checked GCC baseline and a fast TinyCC run on matching inputs")
    args = parser.parse_args(argv)
    try:
        text, status = compare(load(args.base), load(args.new), args.same_outputs, args.toolchain_control)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
    sys.stdout.write(text)
    return status


if __name__ == "__main__":
    sys.exit(main())

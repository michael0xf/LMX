"""Compare one completed six-entry native report to the pinned D1 baseline."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
REFERENCE_HEADER = re.compile(rb"== ([^\s]+) (\d+) (\d+)\n")


def lower_run_sections(text: str) -> list[str]:
    """Case names of the `=== run` sections of a native lower_run log, in order."""
    parts = re.split(r"(?m)^=== run[ \t]*\r?\n", text)
    names = []
    for part in parts[1:]:
        lines = part.splitlines()
        if not lines or not lines[0].strip():
            raise ValueError("lower_run section has no case name")
        names.append(lines[0].strip())
    return names


def lower_run_reference(path: Path) -> tuple[list[str], str]:
    """Case names of the lower_run reference, tiled by byte counts, and the SHA-256 of the file.

    Each case is `== NAME A B` followed by a newline and B bytes of body; the next case begins right after.
    """
    raw = path.read_bytes()
    pos, names = 0, []
    while pos < len(raw):
        match = REFERENCE_HEADER.match(raw, pos)
        if match is None:
            raise ValueError(f"lower_run reference does not tile at byte {pos}")
        names.append(match.group(1).decode("ascii"))
        pos = match.end() + int(match.group(3))
    if pos != len(raw):
        raise ValueError("lower_run reference ends inside a body")
    if len(set(names)) != len(names):
        raise ValueError("lower_run reference has a duplicate case name")
    return names, hashlib.sha256(raw).hexdigest()


def failures(case: str, text: str) -> list[str]:
    if case == "lower_run":
        parts = re.split(r"(?m)^=== run[ \t]*\r?\n", text)
        if len(parts) < 2:
            raise ValueError("lower_run has no case sections")
        found = []
        for part in parts[1:]:
            lines = part.splitlines()
            if not lines or not lines[0].strip():
                raise ValueError("lower_run section has no case name")
            if any(line.strip() == "not lowered" for line in lines[1:]):
                found.append(lines[0].strip())
        return found
    if case == "lower":
        marker = "failed to lower the selected call tree"
        names = re.findall(r"(?m)^failed case:[ \t]*\r?\n([^\r\n]+)", text)
        if marker in text:
            names.append(marker)
        return [name.strip() for name in names]
    return [name.strip() for name in re.findall(r"(?m)^failed case:[ \t]*\r?\n([^\r\n]+)", text)]


def compare(report: dict, baseline: dict, expected_head: str) -> dict:
    if not re.fullmatch(r"[0-9a-fA-F]{40}", expected_head):
        raise ValueError("expected head must be a full 40-digit commit SHA")
    for phase in ("gitBefore", "gitAfter"):
        state = report.get(phase) or {}
        head = state.get("head") or {}
        changes = state.get("changes") or {}
        if head.get("exitCode") != 0 or head.get("stdout", "").lower() != expected_head.lower():
            raise ValueError(f"{phase}: head does not match the requested pin")
        if changes.get("exitCode") != 0 or changes.get("stdout", "").strip():
            raise ValueError(f"{phase}: tracked files were changed or could not be checked")
    if report.get("stale") is not False:
        raise ValueError("report is stale or has no completed staleness check")
    if report.get("cancelled") is not False:
        raise ValueError("report was cancelled or has no completed cancellation check")
    cases = report.get("cases")
    if not isinstance(cases, list):
        raise ValueError("report has no case list")
    by_name = {case.get("case"): case for case in cases}
    expected = baseline["cases"]
    if len(by_name) != len(cases) or set(by_name) != set(expected):
        raise ValueError("report must contain exactly the six distinct requested entries")
    result = {}
    lower_reference = None
    for name, want in expected.items():
        case = by_name[name]
        if case.get("stale") is True:
            raise ValueError(f"{name}: stale inputs")
        compilation = case.get("compilation") or {}
        execution = case.get("execution") or {}
        if compilation.get("execution") != "completed" or compilation.get("exitCode") != 0:
            raise ValueError(f"{name}: native compilation did not complete successfully")
        if execution.get("execution") != "completed" or not execution.get("log"):
            raise ValueError(f"{name}: native execution did not complete")
        raw = Path(execution["log"]).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if execution.get("logSha256") != digest:
            raise ValueError(f"{name}: native execution log is missing or changed")
        text = raw.decode("utf-8", errors="replace")
        got = failures(name, text)
        if len(got) != len(set(got)):
            raise ValueError(f"{name}: duplicate failure name in native log")
        if name == "lower_run":
            reference_names, reference_sha = lower_run_reference(REPO_ROOT / baseline["lowerRunReference"]["path"])
            if reference_sha != baseline["lowerRunReference"]["sha256"]:
                raise ValueError("lower_run: reference SHA-256 differs from the pinned baseline")
            lines = text.rstrip().splitlines()
            if not lines or lines[-1].strip() != "=== end":
                raise ValueError("lower_run: native log has no end marker, so the run did not complete")
            ran = lower_run_sections(text)
            if len(ran) != len(set(ran)) or sorted(ran) != sorted(reference_names):
                raise ValueError("lower_run: the executed sections are not exactly the reference cases")
            if not set(got) <= set(reference_names):
                raise ValueError("lower_run: a failure name is not a reference case")
            lower_reference = {"cases": len(reference_names), "sha256": reference_sha}
        extra = sorted(set(got) - set(want["failures"]))
        missing = sorted(set(want["failures"]) - set(got))
        code = execution.get("exitCode")
        result[name] = {"exit": code, "expectedExit": want["exit"], "failures": sorted(got),
                        "added": extra, "disappeared": missing, "log": execution["log"],
                        "logSha256": digest,
                        "same": code == want["exit"] and not extra and not missing}
    return {"baselineMain": baseline["main"], "candidateHead": expected_head.lower(),
            "runId": report.get("runId"), "cases": result, "lowerRunReference": lower_reference,
            "same": all(case["same"] for case in result.values())}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--expected-head", required=True, help="Full SHA of the candidate that ran")
    parser.add_argument("--baseline", type=Path, default=Path(__file__).with_name("d1-part1-baseline.json"))
    args = parser.parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8-sig"))
    baseline = json.loads(args.baseline.read_text(encoding="utf-8-sig"))
    result = compare(report, baseline, args.expected_head)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["same"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

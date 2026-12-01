#!/usr/bin/env python3
"""Check history bytes, complete mapping and current source selection; never parse LMX."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(root):
    issues = []
    def verify_file(relative, expected, kind):
        path = root / relative
        if not path.is_file() or sha(path.read_bytes()) != expected:
            issues.append({"kind": kind, "path": relative})
    history = json.loads((root / "tests/l2/history/call_data_revision_2026-11-30/manifest.json").read_text())
    originals = {row["original_path"]: row for row in history["sources"] if row["original_path"].endswith(".lm2")}
    for row in history["sources"]:
        verify_file(row["historical_path"], row["sha256"], "changed_l2_history")
        if (root / row["original_path"]).exists():
            issues.append({"kind": "legacy_l2_path_still_active", "path": row["original_path"]})
    migration = json.loads((root / "tests/l2/current/migration.json").read_text())
    seen, selected = set(), set()
    for source in migration["inputs"]:
        verify_file(source["source"], source["sha256"], "changed_migration_group")
    for row in migration["cases"]:
        name = row["original"]
        if name in seen or name not in originals:
            issues.append({"kind": "duplicate_or_unknown_original", "path": name})
        seen.add(name)
        if name in originals and row["original_sha256"] != originals[name]["sha256"]:
            issues.append({"kind": "incorrect_original_hash", "path": name})
        for field in ("parser", "compiler", "runtime"):
            if row.get(field) != "NOT_RUN":
                issues.append({"kind": "unobserved_execution_claim", "path": name, "field": field})
        current = row.get("current")
        if current:
            selected.add(current)
            verify_file(current, row["current_sha256"], "changed_current_source")
            if row.get("source_role") not in ("DATA_FRAGMENT", "R0_CODE", "P0_GRAPH_INPUT", "PURE_GRAPH"):
                issues.append({"kind": "missing_source_role", "path": current})
        elif not row.get("blocker") and not row.get("limitations"):
            issues.append({"kind": "unexplained_missing_counterpart", "path": name})
    if seen != set(originals):
        issues.append({"kind": "incomplete_l2_mapping", "missing": sorted(set(originals)-seen)})
    actual = {path.relative_to(root).as_posix() for path in (root / "tests/l2/current").rglob("*.lm2")}
    if actual != selected:
        issues.append({"kind": "current_l2_selection_mismatch", "unlisted": sorted(actual-selected), "missing": sorted(selected-actual)})
    ph = root / "tests/parser/history/call_data_revision_2026-11-30"
    pm = json.loads((ph / "manifest.json").read_text())
    for row in pm["sources"]:
        verify_file(row["historical_path"], row["sha256"], "changed_parser_history")
        if (root / row["original_path"]).exists():
            issues.append({"kind": "legacy_parser_wrapper_still_active", "path": row["original_path"]})
    original = pm["original_expectations"]
    verify_file(original["historical_path"], original["sha256"], "changed_original_parser_expectations")
    before = json.loads((ph / "expectations.full.before.json").read_text())
    retired = json.loads((ph / "expectations.retired.json").read_text())
    retired_paths = {row["original_path"] for row in pm["sources"]}
    current = json.loads((root / "tests/parser/current/expectations.json").read_text())
    if current != [row for row in before if row["path"] not in retired_paths]:
        issues.append({"kind": "unreviewed_change_to_remaining_parser_expectations"})
    if retired != [row for row in before if row["path"] in retired_paths]:
        issues.append({"kind": "changed_retired_parser_expectations"})
    pending = json.loads((root / "tests/parser/current/call_data_revision/pending.json").read_text())
    if {row["original_source"] for row in pending["cases"]} != retired_paths:
        issues.append({"kind": "incomplete_parser_mapping"})
    for row in pending["cases"]:
        verify_file(row["historical_source"], row["historical_source_sha256"], "changed_parser_history_in_mapping")
        if row.get("current_source"):
            verify_file(row["current_source"], row["current_source_sha256"], "changed_parser_counterpart")
        elif not row.get("blocker"):
            issues.append({"kind": "unexplained_retired_parser_case", "path": row["original_source"]})
    allowed_raw = {row["current_source"] for row in pending["additional_cases"] if row["source_role"] == "PURE_GRAPH"}
    for row in pending["additional_cases"]:
        verify_file(row["current_source"], row["source_sha256"], "changed_raw_graph_case")
    obsolete = re.compile(r"^\s*(?:fn|sub|sendMessage)\s*:", re.MULTILINE)
    for directory in ("tests/l2/current", "tests/parser/current", "docs/spec/examples"):
        for path in (root / directory).rglob("*"):
            if path.suffix not in (".lm2", ".lm3", ".lmx"):
                continue
            relative = path.relative_to(root).as_posix()
            if obsolete.search(path.read_text(encoding="utf-8")) and relative not in allowed_raw:
                issues.append({"kind": "unreviewed_obsolete_executable_wrapper", "path": relative})
    return {"schema": "lmx-current-migration-static-check-v1", "status": "FAIL" if issues else "STATIC_MAPPING_PASS",
            "l2_original_sources": len(originals), "l2_current_sources": len(selected),
            "l2_without_current_source": len(originals)-len(selected), "parser_original_expectations": len(before),
            "parser_retired_expectations": len(retired), "parser_remaining_expectations": len(current),
            "parser_counterparts": sum(bool(row.get("current_source")) for row in pending["cases"]),
            "explicit_raw_name_cases": len(allowed_raw), "issues": issues,
            "parser_execution": "NOT_RUN", "build_execution": "NOT_RUN", "runtime_execution": "NOT_RUN"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = check(args.root.resolve())
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    return int(bool(result["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())

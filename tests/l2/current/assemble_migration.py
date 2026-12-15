#!/usr/bin/env python3
"""Combine reviewed migration maps. Does not translate, parse or execute LMX."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    groups = ["os_migration.pending.json", "os_twins_migration.pending.json", "other_migration.pending.json"]
    records, inputs = [], []
    for name in groups:
        path = HERE / name
        data = path.read_bytes()
        inputs.append({"source": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(data).hexdigest()})
        for row in json.loads(data)["cases"]:
            records.append(row)
    records.sort(key=lambda row: row["original"])
    if len(records) != 67 or len({row["original"] for row in records}) != 67:
        raise ValueError("Every one of the 67 incoming L2 sources must have exactly one migration record")
    current = [row for row in records if row.get("current")]
    absent = [row for row in records if not row.get("current")]
    value = {
        "schema": "lmx-current-l2-migration-v1", "revision": "2026-12-14",
        "source_profile": "repair-2026-12-14",
        "input_archive": "LMX-30-Nov-2026-2.tar.gz", "inputs": inputs,
        "source_count": len(records), "current_counterparts": len(current),
        "without_current_source": len(absent), "parser_execution": "NOT_RUN",
        "build_execution": "NOT_RUN", "runtime_execution": "NOT_RUN",
        "selection": "Only explicitly listed non-blocked current source paths are current L2 candidates. BLOCKED_CURRENT_ABI entries retain legacy native integration scenarios and are not current language-conformance tests. Retired hashes and TSV lists are not a current runner selection. Pending DATA fragments require ordinary R0/setup and their recorded ordinary call.",
        "review_archive": "LMX-2-Dec-2026-5.tar.gz",
        "review_lineage": "tests/l2/history/array_link_revision_2026-12-02/manifest.json",
        "retired_source_registry": "tests/retired_source_files.json",
        "blocked_current_abi": sum(row.get("migration_status") == "BLOCKED_CURRENT_ABI" for row in current),
        "history_manifest": "tests/l2/history/call_data_revision_2026-11-30/manifest.json",
        "new_data_frame_cohort": "tests/l2/current/data_frames/expectations.pending.json",
        "existing_dynamic_cohort": "tests/l2/dynamic_binding/expectations.pending.json",
        "negative_rule": "Preserve the intended ordinary refusal, or explicitly retire an obsolete implementation restriction. Crash, timeout and unrelated syntax failures are not passes.",
        "cases": records,
    }
    target = HERE / "migration.json"
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "MAPPING_ASSEMBLED", "sources": len(records),
                      "current_counterparts": len(current), "without_current_source": len(absent),
                      "production_execution": "NOT_RUN"}))


if __name__ == "__main__":
    main()

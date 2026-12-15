"""Merge per-entry sibling-frame candidate reports without losing coverage gaps.

This reads finished JSON reports; it does not run the reporter, translate, or
execute a kernel. Candidate and unresolved records are deduplicated by their
complete source facts while retaining the entries that reached each record.
"""
from __future__ import annotations

import argparse
import ast
from collections import defaultdict
import hashlib
import json
from pathlib import Path


def cases_from(path):
    module = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in module.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "CASES" for t in node.targets):
            value = ast.literal_eval(node.value)
            if isinstance(value, dict) and all(isinstance(k, str) and isinstance(v, str) for k, v in value.items()):
                return value
    raise ValueError("no literal CASES mapping in the given driver")


def merge(paths, cases):
    expected = set(cases.values())
    entries, candidates, unresolved, incomplete, inputs, opaque, opaque_missing = {}, {}, {}, {}, [], {}, []
    for path in paths:
        raw = path.read_bytes()
        data = json.loads(raw)
        if data.get("format") != "lmx-sibling-frame-candidates-1":
            raise ValueError(f"{path}: unsupported report format")
        entry = data.get("entry")
        if entry not in expected or entry in entries:
            raise ValueError(f"{path}: unknown or duplicate entry {entry!r}")
        entries[entry] = {"candidates": len(data["candidates"]), "unresolved": len(data["unresolved"])}
        inputs.append({"entry": entry, "path": str(path), "sha256": hashlib.sha256(raw).hexdigest()})
        opaque_data = data.get("opaqueDoorCalls")
        if opaque_data is None:
            opaque_missing.append(entry)
        elif (not isinstance(opaque_data, dict) or not isinstance(opaque_data.get("sites"), list)
              or opaque_data.get("count") != len(opaque_data["sites"])):
            raise ValueError(f"{path}: invalid opaque door coverage")
        else:
            for record in opaque_data["sites"]:
                key = json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                if key not in opaque:
                    opaque[key] = {"fact": record, "entries": []}
                if entry not in opaque[key]["entries"]:
                    opaque[key]["entries"].append(entry)
        for category, aggregate in (("candidates", candidates), ("unresolved", unresolved)):
            for record in data[category]:
                key = json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                if key not in aggregate:
                    aggregate[key] = {"fact": record, "entries": []}
                if entry not in aggregate[key]["entries"]:
                    aggregate[key]["entries"].append(entry)
                if category == "unresolved" and "incomplete" in record.get("reason", ""):
                    incomplete.setdefault(entry, []).append(record)
    counts = defaultdict(int)
    for item in candidates.values():
        counts[item["fact"]["call"]["file"]] += 1
    missing = sorted(expected - entries.keys())
    return {"format": "lmx-sibling-frame-merged-1", "sourceEvidence": "per-entry reports; verify their run receipts separately",
            "caseCount": len(cases), "expectedEntries": len(expected), "reports": inputs,
            "entries": entries, "missingEntries": missing, "incompleteEntries": incomplete,
            "opaqueDoorCalls": {"count": len(opaque), "sites": list(opaque.values()),
                                "coverageMissingEntries": sorted(opaque_missing)},
            "countsByCallFile": dict(sorted(counts.items())),
            "candidates": list(candidates.values()), "unresolved": list(unresolved.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases-file", required=True, type=Path, help="check_kernel_draft.py with the intended CASES")
    parser.add_argument("--report", action="append", required=True, type=Path, help="finished per-entry JSON; repeat")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.output.resolve() in {item.resolve() for item in [args.cases_file, *args.report]}:
        parser.error("output must not replace an input")
    result = merge(args.report, cases_from(args.cases_file))
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 1 if (result["missingEntries"] or result["incompleteEntries"]
                 or result["opaqueDoorCalls"]["coverageMissingEntries"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())

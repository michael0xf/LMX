#!/usr/bin/env python3
"""Check bytes, hashes and written anchors; never parse or execute LMX."""

import argparse
import hashlib
import json
from pathlib import Path


EXECUTION = {"production_parser": "NOT_RUN", "type_effect_admission": "NOT_RUN",
             "production_build": "NOT_RUN", "production_runtime": "NOT_RUN"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(project, bundle):
    manifest = json.loads((bundle / "pending.json").read_text())
    errors, fingerprints, sources = [], {}, {}

    def require(condition, message):
        if not condition:
            errors.append(message)

    def read(relative):
        path = (project / relative).resolve()
        if not path.is_relative_to(project.resolve()):
            raise ValueError("path leaves project: " + relative)
        data = path.read_bytes()
        fingerprints[relative] = digest(data)
        return data

    def anchor(source_id, item):
        lines = sources[source_id].decode("utf-8").splitlines()
        number = item["line"]
        require(0 < number <= len(lines) and lines[number - 1] == item["text"],
                "literal source anchor differs: " + source_id + ":" + str(number))

    require(manifest["execution"] == EXECUTION, "production status must be NOT_RUN")
    require(manifest["status"] == "CURRENT_PENDING", "observations must remain pending")
    for item in manifest["sources"]:
        ident = item["id"]
        require(ident not in sources, "duplicate source ID: " + ident)
        data = read(item["source"])
        sources[ident] = data
        require(digest(data) == item["sha256"], "source SHA differs: " + ident)
        require(len(data) == item["bytes"], "source size differs: " + ident)
        require(item["execution"] == EXECUTION, "source status differs: " + ident)
        if "canonical_source" in item:
            require(data == read(item["canonical_source"]), "canonical mirror differs: " + ident)

    handler_count = 0
    for group in manifest["catch_groups"]:
        ident = group["source_id"]
        anchor(ident, group["container_anchor"])
        for item in group["data_anchors"]:
            anchor(ident, item)
        entries = set()
        require(len(group["handlers"]) == 3, "example needs three named CODE anchors")
        for item in group["handlers"]:
            anchor(ident, item["code_anchor"])
            require(item["entry"] not in entries, "duplicate mapped handler")
            entries.add(item["entry"])
            require(item["actual_data_parent"] == group["container"],
                    "handler map has a different DATA parent")
            require(item["entry"].rsplit("\\", 1)[0] == group["container"],
                    "handler map is not an immediate named child")
            handler_count += 1

    cases = set()
    for item in manifest["cases"]:
        require(item["id"] not in cases, "duplicate case ID")
        cases.add(item["id"])
        anchor(item["source_id"], item["entry_anchor"])
        require(item["execution"] == EXECUTION, "case production status differs")
        require(item["status"] == "CURRENT_PENDING", "case is not pending")
        require(not any(k in item for k in ("stdout", "stdout_exact", "exit_code")),
                "pending case contains an invented production receipt")

    for name in ("pending.json", "check_sources.py", "README.md"):
        read((bundle / name).relative_to(project).as_posix())
    for item in manifest["authority"]:
        read(item["source"])
    return {"schema": "lmx-catch-groups-source-check-v1",
            "scope": "Bytes, SHA-256 and literal anchors only; no LMX parser or executor",
            "status": "FAIL" if errors else "PASS", "execution": EXECUTION,
            "sources": len(sources), "groups": len(manifest["catch_groups"]),
            "named_handlers": handler_count, "pending_cases": len(cases),
            "errors": errors, "fingerprints": dict(sorted(fingerprints.items()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    project = args.project.resolve()
    bundle = project / "tests/catch_groups"
    report = check(project, bundle)
    output = args.output or bundle / "validation/source_check.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "fingerprints"}, indent=2))
    raise SystemExit(bool(report["errors"]))


if __name__ == "__main__":
    main()

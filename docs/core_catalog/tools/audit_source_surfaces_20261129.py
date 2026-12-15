#!/usr/bin/env python3
"""Compare the retained API census with the actual current source snapshot.

This verifies component membership, explicit public-surface expansion, and every
retained source fingerprint. It is not a C parser, an ABI check, or a link test.
Implementation-private C functions are not made public by this audit.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import sys

from build_c_catalog import NativeReader, read_source_coverage, unpack
from extract_inventory import SURFACES


def audit(project: Path) -> dict:
    catalog = project / "docs/core_catalog"
    collection = project / "third_party/lmx_c99_compact"
    manifest_path = collection / "SOURCES.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    headers = read_source_coverage(catalog)
    problems: list[dict] = []
    expected: set[tuple[str, str]] = set()
    component_ids = [row["id"] for row in manifest["components"]]
    if len(component_ids) != len(set(component_ids)):
        problems.append({"kind": "duplicate_manifest_component"})
    expanded_components = []
    for component in manifest["components"]:
        cid = component["id"]
        patterns = component.get("public_headers") or SURFACES.get(cid.split(":", 1)[1])
        if isinstance(patterns, str):
            patterns = patterns.split()
        if not patterns:
            problems.append({"kind": "missing_surface_definition", "component": cid})
            continue
        paths: set[str] = set()
        for pattern in patterns:
            found = {
                p.relative_to(project).as_posix()
                for p in collection.glob(pattern)
                if p.is_file()
            }
            if not found:
                problems.append({"kind": "unresolved_surface_pattern", "component": cid, "pattern": pattern})
            paths.update(found)
        expected.update((cid, path) for path in paths)
        expanded_components.append({"component": cid, "patterns": patterns, "source_files": len(paths)})

    observed: set[tuple[str, str]] = set()
    missing_files = changed_files = 0
    for row in headers:
        key = (row["component"], row["path"])
        if key in observed:
            problems.append({"kind": "duplicate_census_source", "component": key[0], "path": key[1]})
        observed.add(key)
        path = project / row["path"]
        if not path.is_file():
            missing_files += 1
            problems.append({"kind": "missing_census_source", "component": key[0], "path": key[1]})
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != row["sha256"] or path.stat().st_size != row["bytes"]:
            changed_files += 1
            problems.append({"kind": "changed_census_source", "component": key[0], "path": key[1],
                             "expected_sha256": row["sha256"], "actual_sha256": digest,
                             "expected_bytes": row["bytes"], "actual_bytes": path.stat().st_size})
    for cid, path in sorted(expected - observed):
        problems.append({"kind": "uncatalogued_declared_surface", "component": cid, "path": path})
    # Preprocessed/isolated generated views may add sources beyond the simple
    # surface patterns. Keep those visible instead of mislabelling them missing.
    additional = [{"component": cid, "path": path} for cid, path in sorted(observed - expected)]

    catalogue_components = []
    for path in sorted((catalog / "bindings/source/catalog").glob("*.lmx")):
        if path.name == "schema.lmx":
            continue
        match = re.search(r"^    @: component (.*)$", path.read_text(encoding="utf-8"), re.M)
        if not match:
            problems.append({"kind": "missing_catalog_component_record", "path": path.relative_to(project).as_posix()})
            continue
        fields = unpack(NativeReader(match[1]).read())
        catalogue_components.append(fields["id"])
    if len(catalogue_components) != len(set(catalogue_components)):
        problems.append({"kind": "duplicate_catalog_component"})
    for cid in sorted(set(component_ids) - set(catalogue_components)):
        problems.append({"kind": "component_missing_catalog", "component": cid})
    for cid in sorted(set(catalogue_components) - set(component_ids)):
        problems.append({"kind": "catalog_component_absent_from_manifest", "component": cid})

    sources = [p for p in collection.rglob("*") if p.is_file()]
    extensions = collections.Counter(p.suffix.lower() for p in sources)
    covered_paths = {path for _, path in observed}
    return {
        "status": "SOURCE_SURFACES_PASS" if not problems else "SOURCE_SURFACES_FAIL",
        "scope": "Current manifest membership, expanded declared API source surfaces, and byte fingerprints",
        "source_manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
        "counts": {
            "manifest_components": len(component_ids), "catalog_components": len(catalogue_components),
            "declared_surface_component_paths": len(expected), "census_surface_component_paths": len(observed),
            "unique_census_source_files": len(covered_paths), "fingerprints_checked": len(headers),
            "changed_files": changed_files, "missing_files": missing_files,
            "uncovered_declared_surfaces": len(expected - observed), "problems": len(problems),
            "retained_collection_files": len(sources),
            "retained_h_files": extensions[".h"], "retained_c_files": extensions[".c"],
        },
        "components": expanded_components,
        "additional_generated_or_isolated_surfaces": additional,
        "problems": problems,
        "limitations": [
            "The source extractor is a balanced-declarator census with selected preprocessing, not a full C compiler AST.",
            "All functions means the declared callable API census; private implementation helpers, tests and examples are not public exports.",
            "A declaration, static helper, macro, callback type or unavailable profile is not evidence of a linkable native function.",
            "No LMX parser, type checker, interpreter, cross-platform build or native ABI is validated here.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    result = audit(args.project.resolve())
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "counts": result["counts"], "problems": result["problems"]}, ensure_ascii=False))
    return int(bool(result["problems"]))


if __name__ == "__main__":
    sys.exit(main())

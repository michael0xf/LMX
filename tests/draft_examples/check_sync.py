#!/usr/bin/env python3
"""Check exact draft-example mirrors and their written DATA mappings.

This is an indentation/manifest check for the eight explicitly listed sources.
It does not parse LMX, perform TYPE/effect admission, call a C gate, or run LMX.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools/astra_mcp'))
from documentation_migration import declaration_items, is_type


BARE = re.compile(r"^( *)([A-Za-z_][A-Za-z_0-9]*):\s*$")
SINGLE = re.compile(r"^(?P<name>[A-Za-z_]\w*) +:(?P<type>\S+)(?:\s+(?P<initializer>.*))?$")
GROUP = re.compile(r"^(?P<type>(?:\[\])*(?:@[A-Za-z_0-9]*|[A-Za-z_][A-Za-z_0-9]*)):\s*(?P<body>.*)$")
NON_FIELD = {"required", "return", "throws", "throw", "catch", "include"}
NOT_RUN = {"production_p0": "NOT_RUN", "type_effect_admission": "NOT_RUN",
           "production_runtime": "NOT_RUN", "native_gate_execution": "NOT_RUN"}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_path(base: Path, relative: str) -> Path:
    part = Path(relative)
    if part.is_absolute() or ".." in part.parts:
        raise ValueError("not a contained relative path: " + relative)
    result = (base / part).resolve()
    if not result.is_relative_to(base.resolve()):
        raise ValueError("path escapes its root: " + relative)
    return result


def outline(data: bytes):
    """Locate literal named colon headers; this is not a grammar parser."""
    lines = data.decode("utf-8").splitlines()
    stack = []
    nodes = {}
    handler_level = None
    for index, line in enumerate(lines):
        stripped = line.strip()
        level = len(line) - len(line.lstrip(' '))
        if handler_level is not None:
            if not stripped or level > handler_level:
                continue
            handler_level = None
        if stripped == 'catch:':
            # This eight-source manifest maps no handler entries. Repeated catch
            # fields are legal; this narrow scanner skips unselected subtrees.
            # Named handler CODE remains ordinarily callable through its path.
            handler_level = level
            continue
        if "\t" in line[:len(line) - len(line.lstrip())]:
            raise ValueError("unsupported tab indentation in structural mapping")
        match = BARE.fullmatch(line)
        if not match:
            continue
        indent, name = len(match[1]), match[2]
        while stack and stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1] if stack else None
        path = parent + "\\" + name if parent else name
        repeated = path in nodes
        nodes[path] = {"line": index + 1, "indent": indent, "parent": parent,
                       "ambiguous": repeated}
        stack.append((indent, path))
    return lines, nodes


def direct_data(lines, nodes, parent):
    node = nodes[parent]
    fields, required, result = [], [], None
    group_type = None
    for line in lines[node["line"]:]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent <= node["indent"]:
            break
        if indent == node["indent"] + 8 and group_type:
            items = declaration_items(stripped)
            if items is None:
                raise ValueError('unsupported grouped DATA declaration: '+stripped)
            fields.extend({'name':name,'type':group_type,'initializer':value or None}
                          for name,value in items)
            continue
        if indent != node["indent"] + 4:
            continue
        group_type = None
        if stripped.startswith("required:"):
            required.extend(stripped.split(":", 1)[1].split())
        elif stripped.startswith("return:"):
            result = stripped.split(":", 1)[1].strip()
        else:
            match = SINGLE.fullmatch(stripped)
            if match:
                fields.append({'name':match['name'],'type':match['type'],
                               'initializer':match['initializer'] or None})
                continue
            match = GROUP.fullmatch(stripped)
            type_variables = {field['name'] for field in fields if field['type'] == 'lmx'}
            if (match and match['type'] not in NON_FIELD
                    and is_type(match['type'], type_variables)):
                if not match['body']:
                    group_type = match['type']
                    continue
                items = declaration_items(match['body'])
                if items is not None:
                    fields.extend({'name':name,'type':match['type'],'initializer':value or None}
                                  for name,value in items)
    return {"declared_inputs": fields, "declared_arity": len(fields),
            "required_inputs": required, "declared_return": result}


def written_signature(data: bytes, entry: str):
    lines, nodes = outline(data)
    node = nodes[entry]
    if node.get('ambiguous'):
        raise ValueError('selected callable needs an explicit occurrence: '+entry)
    if node["parent"] is None:
        raise ValueError("callable must have a recorded DATA parent: " + entry)
    return {"entry": entry, "data_parent": node["parent"],
            **direct_data(lines, nodes, node["parent"])}


def json_pointer(value, pointer):
    if not pointer:
        return value
    if not pointer.startswith("/"):
        raise ValueError("invalid JSON pointer: " + pointer)
    for token in pointer[1:].split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def check(project: Path, bundle: Path):
    manifest_path = bundle / "cases.json"
    manifest = json.loads(manifest_path.read_text())
    errors = []
    fingerprints = {manifest_path.relative_to(project).as_posix(): digest(manifest_path.read_bytes())}
    for support in (bundle / "check_sync.py", bundle / "README.md"):
        fingerprints[support.relative_to(project).as_posix()] = digest(support.read_bytes())

    def require(condition, message):
        if not condition:
            errors.append(message)

    require(manifest.get("execution") == NOT_RUN, "top-level execution must remain NOT_RUN")
    require(manifest.get("status") == "DRAFT_PENDING_PRODUCTION", "wrong manifest status")
    source_ids, expected_mirrors, signature_maps = set(), set(), {}
    canonical_set = set()
    signature_count = alias_count = 0
    for source in manifest["sources"]:
        ident = source["id"]
        require(ident not in source_ids, "duplicate source ID: " + ident)
        source_ids.add(ident)
        canonical = safe_path(project, source["canonical"])
        mirror = safe_path(bundle, source["mirror"])
        require(source["canonical"] not in canonical_set, "duplicate canonical source")
        canonical_set.add(source["canonical"])
        expected_mirrors.add(source["mirror"])
        require(mirror.suffix in {".lmx", ".lm2", ".lm3"}, "mirror must contain LMX source")
        raw, mirrored = canonical.read_bytes(), mirror.read_bytes()
        require(raw == mirrored, "mirror differs byte-for-byte: " + ident)
        require(digest(raw) == source["sha256"], "canonical SHA mismatch: " + ident)
        require(len(raw) == source["bytes"], "canonical size mismatch: " + ident)
        require(source.get("execution") == NOT_RUN, "source execution must remain NOT_RUN: " + ident)
        for path in (canonical, mirror):
            fingerprints[path.relative_to(project).as_posix()] = digest(path.read_bytes())
        signatures = {}
        for signature in source["callables"]:
            entry = signature["entry"]
            require(entry not in signatures, "duplicate callable mapping: " + entry)
            actual = written_signature(raw, entry)
            require(actual == signature, "written DATA/arity mapping changed: " + entry)
            signatures[entry] = actual
            signature_count += 1
        lines, nodes = outline(raw)
        for alias in source.get("aliases", []):
            parent, field = alias["entry"].rsplit("\\", 1)
            declarations = direct_data(lines, nodes, parent)["declared_inputs"]
            matches = [v for v in declarations if v["name"] == field]
            require(len(matches) == 1 and matches[0]["initializer"] == alias["written_target"],
                    "alias declaration changed: " + alias["entry"])
            written_target = alias["written_target"]
            if alias.get("address_of_named_code"):
                require(written_target.startswith("@"),
                        "named CODE pointer alias must take its target address: " + alias["entry"])
                written_target = written_target[1:]
                if written_target.startswith('(') and written_target.endswith(')'):
                    written_target = written_target[1:-1]
            require(parent + "\\" + written_target == alias["target"],
                    "alias target path does not match the written relative path")
            require(alias["target"] in signatures, "alias has no callable mapping")
            if alias["target"] in signatures:
                signatures[alias["entry"]] = signatures[alias["target"]]
            alias_count += 1
        signature_maps[ident] = signatures
        for dependency in source["load_dependencies"]:
            require(safe_path(project, dependency).exists(), "missing load dependency: " + dependency)
        for authority in source["authorities"]:
            require(authority in manifest["authorities"], "unknown source authority: " + authority)
    actual_mirrors = {p.relative_to(bundle).as_posix() for p in (bundle / "src").rglob("*") if p.is_file()}
    require(actual_mirrors == expected_mirrors, "mirror file set differs from explicit source list")
    require(canonical_set == set(manifest["canonical_scope"]), "canonical scope list differs")
    for ident, authority in manifest["authorities"].items():
        path = safe_path(project, authority["path"])
        raw = path.read_bytes()
        fingerprints[path.relative_to(project).as_posix()] = digest(raw)
        if authority.get("fragment"):
            require('id="' + authority["fragment"] + '"' in raw.decode("utf-8"),
                    "missing explicit authority anchor: " + ident)
    for ident, gate in manifest["gates"].items():
        require(gate["status"] == "NOT_RUN", "gate may not claim execution: " + ident)
        for authority in gate["authorities"]:
            require(authority in manifest["authorities"], "unknown gate authority")
    cases_per_source = collections.Counter()
    case_ids = set()
    for case in manifest["cases"]:
        ident = case["id"]
        require(ident not in case_ids, "duplicate case ID: " + ident)
        case_ids.add(ident)
        source_id = case["source_id"]
        require(source_id in source_ids, "unknown case source: " + ident)
        cases_per_source[source_id] += 1
        signatures = signature_maps.get(source_id, {})
        require(case["entry"] in signatures, "entry has no written mapping: " + ident)
        if case["entry"] in signatures:
            fields = {f["name"] for f in signatures[case["entry"]]["declared_inputs"]}
            require(set(case["arguments"]).issubset(fields), "unknown named argument: " + ident)
        for entry in case.get("related_entries", []):
            require(entry in signatures, "related entry has no written mapping: " + ident)
        require(case["execution"] == NOT_RUN, "case may not claim execution: " + ident)
        require(case["expected"]["status"] == "PENDING_PRODUCTION_OBSERVATION",
                "expected result is not a recorded observation: " + ident)
        require(bool(case["expected"]["observations"]), "case needs a concrete expected observation: " + ident)
        for gate in case["requires"]:
            require(gate in manifest["gates"], "unknown required gate: " + ident)
        require("production_lmx" in case["requires"], "missing production gate: " + ident)
        for authority in case["authorities"]:
            require(authority in manifest["authorities"], "unknown case authority: " + ident)
        for link in case.get("expectation_links", []):
            authority = manifest["authorities"][link["authority"]]
            value = json.loads(safe_path(project, authority["path"]).read_text())
            require(json_pointer(value, link["pointer"]) == link["equals"],
                    "existing acceptance expectation differs: " + ident)
    require(set(cases_per_source) == source_ids, "each mirrored source needs at least one pending case")
    return {
        "schema": "lmx-draft-examples-static-sync-v1",
        "status": "STATIC_SYNC_PASS" if not errors else "STATIC_SYNC_FAIL",
        "scope": "exact byte mirrors, explicit source set, literal DATA declarations/arity, aliases, authority links, and NOT_RUN markers only",
        "execution": NOT_RUN,
        "canonical_sources": len(source_ids), "byte_mirrors": len(expected_mirrors),
        "written_callable_mappings": signature_count, "alias_mappings": alias_count,
        "pending_cases": len(case_ids), "cases_per_source": dict(sorted(cases_per_source.items())),
        "errors": errors, "input_sha256": dict(sorted(fingerprints.items())),
        "limitations": [
            "The outline scanner is not P0 and does not decide LMX validity, TYPE, effects, ownership, or callback admission.",
            "Declared arity counts written immediate DATA fields. It is not the number of mandatory actuals; ordinary defaults/lexical DATA binding and explicit-actual provenance for required remain production-language work.",
            "All expected observations are pending. No LMX/native test harness or passing production receipt is supplied."
        ]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    project = args.project.resolve()
    bundle = project / "tests/draft_examples"
    try:
        report = check(project, bundle)
    except (OSError, ValueError, KeyError, TypeError) as error:
        report = {"status": "STATIC_SYNC_FAIL", "execution": NOT_RUN, "errors": [str(error)]}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in report.items() if k != "input_sha256"}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if report["status"] == "STATIC_SYNC_PASS" else 1)


if __name__ == "__main__":
    main()

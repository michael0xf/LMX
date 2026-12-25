#!/usr/bin/env python3
"""Refresh public aliases from retained native bindings, without a header scan.

Only package-level references, defaults.lmx, index coordinates/routes and the
alias report are written. Every other byte of the adapter sources is preserved.
Help/native files are inputs of later independent generators, not outputs here.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path

import build_adapter_drafts as adapters
from build_method_help import write_changed


INDEX = "bindings/index.json.gz"
POLICY = "bindings/defaults.lmx"
REPORT = "bindings/verification/aliases.json"


def digest(value):
    return hashlib.sha256(value).hexdigest()


def json_bytes(value, pretty=False):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True,
                       **({"indent": 2} if pretty else {"separators": (",", ":")}))
            + ("\n" if pretty else "")).encode("utf-8")


def semantic_digest(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def managed_aliases(entries):
    aliases = {}
    for row in entries.values():
        for field in ("prefixed_path", "default_path"):
            path = row.get(field)
            if not path:
                continue
            if path in aliases:
                raise ValueError("Duplicate indexed public alias: " + path)
            aliases[path] = {"id": row["id"], "signature": row["signature_path"],
                             "target": row.get("default_target_path", row["body_path"])
                             if field == "default_path" else row["body_path"],
                             "target_kind": "reference" if field == "default_path"
                             and row.get("default_target_path", row["body_path"]) != row["body_path"]
                             else "body"}
    return aliases


def alias_positions(text, lines, locations, aliases):
    """Own the shared TYPE head only when every member belongs to the index."""
    rows = list(adapters.alias_rows(text))
    positions, packages = set(), defaultdict(list)
    for path, alias in aliases.items():
        position = locations.get(path, 0) - 1
        expected = adapters.alias_source_line(path, alias)
        # The index coordinate uses backslashes. The source line uses one dot
        # at the package root. Both spellings name the same reference.
        from package_notation import published_text
        found = published_text(rows[position].strip()) if position >= 0 else ""
        accepted = {published_text(expected), published_text(expected.replace(" := ", " ", 1))}
        if position < 0 or found not in accepted:
            raise ValueError("Indexed alias does not match its source: " + path)
        positions.add(position)
        packages[path.rsplit("\\", 1)[0]].append(position)
    for package, members in packages.items():
        for position in sorted(members):
            if rows[position].strip() == lines[position].strip() or position - 1 in positions:
                continue
            head = position - 1
            if head < 0 or rows[head] or not lines[head].lstrip().startswith("@"):
                raise ValueError("Partly indexed alias group in " + package)
            prefix = lines[position][:len(lines[position]) - len(lines[position].lstrip(" "))]
            end = position
            while end < len(lines) and lines[end].startswith(prefix):
                if end not in positions:
                    raise ValueError("Partly indexed alias group in " + package)
                end += 1
            positions.add(head)
            members.append(head)
    return positions, packages


def rewrite_aliases(text, previous, current, filename=None):
    """Replace only owned reference lines, retaining the remaining source."""
    lines = text.splitlines(keepends=True)
    locations = adapters.source_locations(text, filename)
    old_positions, packages = alias_positions(text, lines, locations, previous)
    new_groups = defaultdict(list)
    for path, alias in sorted(current.items()):
        package = path.rsplit("\\", 1)[0]
        new_groups[package].append(adapters.alias_source_line(path, alias))
    insertions = defaultdict(list)
    for package, new_lines in sorted(new_groups.items()):
        if packages[package]:
            position = min(packages[package])
        elif filename and package == Path(filename).stem:
            position = len(lines)
        else:
            start = locations.get(package, 0) - 1
            if start < 0:
                raise ValueError("Alias group has no source structure: " + package)
            indent = len(lines[start]) - len(lines[start].lstrip(" "))
            position = start + 1
            while position < len(lines):
                line = lines[position]
                if not line.strip():
                    break
                if not line.lstrip().startswith("#") and len(line) - len(line.lstrip(" ")) <= indent:
                    break
                position += 1
        prefix = "    " * (package.count("\\") + (0 if filename else 1))
        insertions[position].extend(prefix + line + "\n" for line in adapters.compact_aliases(new_lines))
    output = []
    for position in range(len(lines) + 1):
        output.extend(insertions.get(position, []))
        if position < len(lines) and position not in old_positions:
            output.append(lines[position])
    rendered = "".join(output)
    new_locations = adapters.source_locations(rendered, filename)
    new_positions, _ = alias_positions(rendered, output, new_locations, current)
    unchanged = "".join(line for position, line in enumerate(lines) if position not in old_positions)
    remaining = "".join(line for position, line in enumerate(output)
                        if position not in new_positions)
    if remaining != unchanged:
        raise ValueError("Alias refresh changed source outside its reference lines")
    return rendered, new_locations, digest(unchanged.encode("utf-8"))


def prepared_outputs(root):
    root = Path(root).resolve()
    index_bytes = (root / INDEX).read_bytes()
    original = json.loads(gzip.decompress(index_bytes))
    projection = deepcopy(original)
    entries, unavailable = projection["entries"], projection.get("unavailable", {})
    policy_bytes = (root / POLICY).read_bytes()
    choices, priorities = adapters.read_binding_policy(policy_bytes.decode("utf-8"))
    previous = managed_aliases(original["entries"])
    files = {row["adapter_file"] for row in entries.values()}
    inputs = {name: (root / name).read_bytes() for name in sorted(files)}
    source_locations = {}
    for name, data in inputs.items():
        if original["generated_files"].get(name) != digest(data):
            raise ValueError("Native adapter differs from its recorded hash: " + name)
        source_locations[name] = adapters.source_locations(data.decode("utf-8"), name)
    for row in entries.values():
        if source_locations[row["adapter_file"]].get(row["body_path"]) != row["body_line"]:
            raise ValueError("Binding index does not locate its native body: " + row["id"])
    occupied = set().union(*(set(locations) for locations in source_locations.values())) - previous.keys()
    current, policy_rows = adapters.public_aliases(entries, unavailable, choices, priorities, occupied)
    projection["old_routes"], projection["legacy_paths"] = adapters.binding_routes(entries, unavailable)
    outputs, preserved = {}, {}
    for name, data in inputs.items():
        old = {path: alias for path, alias in previous.items() if entries[alias["id"]]["adapter_file"] == name}
        new = {path: alias for path, alias in current.items() if entries[alias["id"]]["adapter_file"] == name}
        rendered, locations, preserved[name] = rewrite_aliases(data.decode("utf-8"), old, new, name)
        outputs[name] = rendered.encode("utf-8")
        for row in entries.values():
            if row["adapter_file"] != name:
                continue
            for field, path_key in (("body_line", "body_path"), ("data_line", "data_path"),
                                    ("alias_line", "alias_path"), ("public_line", "public_path"),
                                    ("library_line", "library_path"), ("prepared_line", "prepared_binding_path"),
                                    ("prefixed_line", "prefixed_path")):
                if row.get(path_key):
                    row[field] = locations[row[path_key]]
    outputs[POLICY] = adapters.binding_policy_text(policy_rows, priorities).encode("utf-8")
    projection["counts"]["default_choices"] = len(policy_rows)
    projection["counts"]["prefixed_aliases"] = sum(alias["kind"] == "prefixed" for alias in current.values())
    projection["generated_files"].update({name: digest(data) for name, data in outputs.items()})
    outputs[INDEX] = gzip.compress(json_bytes(projection), mtime=0)
    tools = {Path(__file__).resolve(), Path(adapters.__file__).resolve()}
    report = {
        "format": "lmx.binding-alias-refresh.v1", "status": "ALIASES_MATCH_RETAINED_CONTRACTS",
        "counts": {"native_methods": len(entries), "unavailable": len(unavailable),
                   "public_references": len(current), "prefixed_references": projection["counts"]["prefixed_aliases"]},
        "group_library_priorities": {path: list(names) for path, names in sorted(priorities.items())},
        "tools": {path.name: digest(path.read_bytes()) for path in sorted(tools)},
        "preserved_source_without_public_references": preserved,
        "binding_projection_sha256": semantic_digest({key: value for key, value in projection.items() if key != "generated_files"}),
        "outputs": {name: digest(data) for name, data in outputs.items() if name != INDEX},
        "scope": {"native_bodies_and_data": "BYTE_IDENTICAL", "native_files": "UNCHANGED",
                  "method_help": "UNCHANGED", "header_scan": "NOT_RUN", "runtime": "NOT_RUN"},
    }
    outputs[REPORT] = json_bytes(report, pretty=True)
    snapshots = {root / name: data for name, data in inputs.items()}
    snapshots.update({root / INDEX: index_bytes, root / POLICY: policy_bytes})
    snapshots.update({path: path.read_bytes() for path in tools})
    return outputs, snapshots, report


def run(root, generate=False):
    root = Path(root).resolve()
    outputs, snapshots, report = prepared_outputs(root)
    if changed := [str(path) for path, data in snapshots.items() if path.read_bytes() != data]:
        raise ValueError("Alias inputs changed during rendering:\n  " + "\n  ".join(changed))
    if not generate:
        stale = [name for name, data in outputs.items() if not (root / name).is_file() or (root / name).read_bytes() != data]
        if stale:
            raise ValueError("Binding aliases need regeneration:\n  " + "\n  ".join(stale[:20]))
        return report, 0
    order = [name for name in outputs if name not in (INDEX, REPORT)] + [INDEX, REPORT]
    return report, sum(write_changed(root / name, outputs[name]) for name in order)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    try:
        report, changed = run(args.catalog_root, generate=args.generate)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, str(error) + "\n")
    print(f"PASS: {report['counts']['prefixed_references']} library-prefixed aliases; "
          f"native DATA/bodies preserved; {changed} files updated")


if __name__ == "__main__":
    main()

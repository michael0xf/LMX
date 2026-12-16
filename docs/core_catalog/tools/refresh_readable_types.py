#!/usr/bin/env python3
"""Apply editable LMX type settings to retained native bindings and help.

No C header scan or admission decision is made here. Exact native TYPEs remain
registered on each field, while ordinary DATA and neighbouring type descriptors
use readable names. Existing C facts, calls, conditions and build targets remain
unchanged. Run build_method_help.py afterwards to refresh the two help editions.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path
import re

import argument_help
import build_adapter_drafts as adapters
from package_notation import package_path
import build_c_catalog as catalog
import method_help
import native_bindings as native
from build_method_help import write_changed


INDEX = "bindings/index.json.gz"
HELP_INDEX = "bindings/help/index.json.gz"
REPORT = "bindings/verification/readable_types.json"
POLICY = "bindings/defaults.lmx"
TABLE = "types/type_table.lmx"
NATIVE_KEYS = (
    "id", "component", "symbol", "source", "source_signature", "conditions", "targets",
    "availability", "native_gate", "native_symbol", "native_header", "native_status",
    "native_prototype", "native_resolution", "native_return_source", "native_implementation",
    "native_build_requirements", "native_aliases", "native_facts", "requirements", "mode",
    "parameter_mapping", "type_resolution",
)


def digest(value):
    return hashlib.sha256(value).hexdigest()


def packed(value, pretty=False):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True,
                       **({"indent": 2} if pretty else {"separators": (",", ":")}))
            + ("\n" if pretty else "")).encode()


def native_projection(record):
    """Public naming and file coordinates are outside the native contract."""
    result = {key: record.get(key) for key in NATIVE_KEYS}
    registration = record.get("native_types", {})
    result["data"] = [dict(field, type=registration.get("parameters", {}).get(field["name"], {})
                           .get("native_type", field["type"])) for field in record["data"]]
    result["return"] = registration.get("return", {}).get("native_type", record.get("return"))
    return result


def render_retained(projection, helps, choices, priorities):
    """Render the already admitted records, retaining every admission boundary."""
    def node():
        return {"children": {}, "data": None, "code": None, "before": [], "after": []}

    tree, shapes, signatures = node(), {}, defaultdict(dict)
    headers, aliases = defaultdict(set), defaultdict(dict)

    def at(path):
        current = tree
        for name in path.split("\\"):
            current = current["children"].setdefault(name, node())
        return current

    entries, unavailable = projection["entries"], projection["unavailable"]
    for row in entries.values():
        # Standard LMX forms are not an ABI key: distinct C contracts may now
        # have the same public spelling. Keep the retained DATA/body identity.
        body_path, data_path = row["body_path"], row["data_path"]
        body_parent, operation = body_path.rsplit("\\", 1)
        library_path = row["library_path"]
        if body_parent != data_path or not data_path.startswith(library_path + "\\"):
            raise ValueError("Retained DATA/body route differs: " + row["id"])
        fields = [(field["type"], field["name"]) for field in row["data"]]
        shape = (tuple(fields), row["return"], adapters.native_data_contract(row))
        if shapes.setdefault(data_path, shape) != shape:
            raise ValueError("Readable DATA groups collide: " + data_path)
        at(data_path)["data"] = [typ + ": " + name for typ, name in fields]
        if row["return"]:
            at(data_path)["data"].append("return: " + row["return"])
        body = at(body_path)
        if body["code"] is not None:
            raise ValueError("Readable method paths collide: " + body_path)
        body["code"] = [native.native_call_text(row)]
        body["before"] = method_help.source_comment_lines(helps[row["id"]])
        signature_path = row["signature_path"]
        if signature_path.rsplit("\\", 1)[0] != library_path:
            raise ValueError("Retained signature leaves its library: " + row["id"])
        if signatures[library_path].setdefault(signature_path, data_path) != data_path:
            raise ValueError("Readable signature paths collide: " + signature_path)
        alias_path = library_path + "\\" + operation
        if alias_path != row["alias_path"] or operation in aliases[library_path]:
            raise ValueError("Library method identity changed: " + row["id"])
        aliases[library_path][operation] = (signature_path, body_path)
        row.update(body_path=body_path, data_path=data_path, signature_path=signature_path,
                   prepared_binding_path=body_path)
        headers[row["package"].split("\\")[0]].add("lmx_native/" + catalog.ident(row["component"]) + ".h")

    definitions = native.library_type_definitions([*entries.values(), *unavailable.values()])
    for library_path, declared in sorted(definitions.items()):
        for name, declaration in sorted(declared.items()):
            target = at(library_path + "\\" + name)
            if target["data"] is not None or target["code"] is not None or target["children"]:
                raise ValueError("Type declaration shadows a DATA group: " + library_path + "\\" + name)
            target["data"] = native.type_declaration_fields(declaration)

    for library_path, methods in sorted(aliases.items()):
        target = at(library_path)
        for signature_path, data_path in sorted(signatures[library_path].items()):
            if signature_path.rsplit("\\", 1)[-1] in target["children"]:
                raise ValueError("Signature shadows a type: " + signature_path)
            target["after"].append(signature_path.rsplit("\\", 1)[-1] + " :: " + package_path(data_path))
        for name, (signature_path, body_path) in sorted(methods.items()):
            if name in target["children"]:
                raise ValueError("Method alias shadows a type or group: " + library_path + "\\" + name)
            target["after"].append(adapters.single(name, "@" + signature_path.rsplit("\\", 1)[-1],
                                                    "@(" + package_path(body_path) + ")"))

    occupied = adapters.native_graph_paths(entries) | {
        path + "\\" + name for path, declared in definitions.items() for name in declared}
    package_aliases, policy_rows = adapters.public_aliases(entries, unavailable, choices, priorities, occupied)
    for path, alias in package_aliases.items():
        at(path.rsplit("\\", 1)[0])["after"].append(adapters.alias_source_line(path, alias))
    projection["old_routes"], projection["legacy_paths"] = adapters.binding_routes(entries, unavailable)

    def render(name, current, depth, lines):
        indent = "    " * depth
        lines.extend(indent + value for value in current["before"])
        lines.append(indent + name + ":")
        lines.extend(indent + "    " + value for value in adapters.grouped_fields(current["data"] or []))
        lines.extend(indent + "    " + value for value in (current["code"] or []))
        for child, value in sorted(current["children"].items()):
            render(child, value, depth + 1, lines)
        lines.extend(indent + "    " + value for value in adapters.compact_aliases(current["after"]))

    outputs = {}
    for top, value in sorted(tree["children"].items()):
        lines = ["include: " + catalog.q(header) for header in sorted(headers[top])] + [""]
        render(top, value, 0, lines)
        content = catalog.explicit_cuts("\n".join(lines) + "\n")
        name = "bindings/" + top + ".lm2"
        outputs[name] = content.encode()
        locations = adapters.source_locations(content)
        for row in entries.values():
            if row["adapter_file"] != name:
                continue
            for field, key in (("body_line", "body_path"), ("data_line", "data_path"),
                               ("alias_line", "alias_path"), ("public_line", "public_path"),
                               ("library_line", "library_path"), ("prepared_line", "prepared_binding_path"),
                               ("prefixed_line", "prefixed_path")):
                if row.get(key):
                    row[field] = locations[row[key]]
    outputs[POLICY] = adapters.binding_policy_text(policy_rows, priorities).encode()
    projection["counts"].update(data_groups=len(shapes), package_files=len(tree["children"]),
                                default_choices=len(policy_rows),
                                prefixed_aliases=sum(alias["kind"] == "prefixed" for alias in package_aliases.values()))
    return outputs, definitions


def prepare(root):
    root = Path(root).resolve()
    names = [INDEX, HELP_INDEX, POLICY, TABLE]
    if (root / argument_help.SUPPLEMENT).is_file():
        names.append(argument_help.SUPPLEMENT.as_posix())
    inputs = {name: (root / name).read_bytes() for name in names}
    original = json.loads(gzip.decompress(inputs[INDEX]))
    help_index = json.loads(gzip.decompress(inputs[HELP_INDEX]))
    before_rows = {**original["entries"], **original["unavailable"]}
    for name in sorted({row["adapter_file"] for row in original["entries"].values()}):
        data = inputs[name] = (root / name).read_bytes()
        if original["generated_files"].get(name) != digest(data):
            raise ValueError("Native source differs from its retained hash: " + name)
        lines = data.decode().splitlines()
        locations = adapters.source_locations(data.decode())
        for row in original["entries"].values():
            if row["adapter_file"] != name:
                continue
            if locations.get(row["body_path"]) != row["body_line"]:
                raise ValueError("Native body coordinate differs: " + row["id"])
            expected_data = [field["type"] + ": " + field["name"] for field in row["data"]]
            if row["return"]:
                expected_data.append("return: " + row["return"])
            start = locations.get(row["data_path"], 0)
            if not start or not any([line.strip() for line in lines[start:start + len(fields)]] == fields
                                    for fields in (adapters.grouped_fields(expected_data), expected_data)):
                raise ValueError("Native DATA differs from its retained fields: " + row["id"])
            expected = native.native_call_text(row)
            if lines[row["body_line"]].strip() != expected:
                raise ValueError("Native method is not its retained forwarding call: " + row["id"])
    projection = deepcopy(original)
    table = native.type_table.load_table(root / TABLE)
    for section in ("entries", "unavailable"):
        projection[section] = {eid: native.readable_record(row, table=table)
                               for eid, row in original[section].items()}
    helps = argument_help.enrich_argument_meanings(help_index["entries"], argument_help.load_argument_help(root))
    choices, priorities = adapters.read_binding_policy(inputs[POLICY].decode())
    outputs, definitions = render_retained(projection, helps, choices, priorities)
    after_rows = {**projection["entries"], **projection["unavailable"]}
    before_contracts = {eid: native_projection(row) for eid, row in before_rows.items()}
    after_contracts = {eid: native_projection(row) for eid, row in after_rows.items()}
    if before_contracts != after_contracts:
        raise ValueError("Readable naming changed a native contract")
    help_index["entries"] = method_help.enrich_binding_contracts(help_index["entries"], projection)
    outputs[HELP_INDEX] = gzip.compress(packed(help_index), mtime=0)
    native_files = {}
    for name in sorted({row["native_facts"] for row in after_rows.values()}):
        inputs[name] = (root / name).read_bytes()
        native_files[name] = digest(inputs[name])
        if original["generated_files"].get(name) != native_files[name]:
            raise ValueError("Native facts differ from their retained hash: " + name)
    registry = {"format": "lmx.readable-type-registry.v1", "path": TABLE,
                "sha256": digest(inputs[TABLE]), "rows": len(table.rows),
                "public_forms": len(table.by_name),
                "local_declarations": sum(map(len, definitions.values())),
                "native_contracts_sha256": digest(packed(after_contracts))}
    projection["type_registry"] = registry
    projection["generated_files"].update({name: digest(data) for name, data in outputs.items()})
    outputs[INDEX] = gzip.compress(packed(projection), mtime=0)
    public_types = [field["type"] for row in after_rows.values() for field in row["data"]]
    public_types += [row["return"] for row in after_rows.values() if row["return"]]
    if any("c." in typ or "lmx_" in typ and re.search(r"_[0-9a-f]{10}$", typ) for typ in public_types):
        raise ValueError("Public DATA still contains an encoded native type")
    report = {
        "format": "lmx.readable-type-refresh.v1", "status": "EXACT_NATIVE_CONTRACTS_PRESERVED",
        "registry": registry,
        "counts": {"available": len(projection["entries"]), "unavailable": len(projection["unavailable"]),
                   "library_scopes": len(definitions), "public_type_slots": len(public_types),
                   "distinct_public_types": len(set(public_types)),
                   "renamed_type_slots": sum(field["lmx_type"] != field["native_type"]
                       for row in after_rows.values()
                       for field in [*row["native_types"]["parameters"].values(), row["native_types"]["return"]]),
                   "legacy_routes": len(projection["old_routes"])},
        "native_files_unchanged": native_files,
        "scope": {"admission": "UNCHANGED", "native_calls": "UNCHANGED", "source_declarations": "UNCHANGED",
                  "header_scan": "NOT_RUN", "kernel_runtime": "NOT_MODIFIED", "native_execution": "NOT_RUN"},
        "tools": {path.name: digest(path.read_bytes()) for path in (
            Path(__file__).resolve(), Path(adapters.__file__).resolve(), Path(native.__file__).resolve(),
            Path(native.type_table.__file__).resolve(), Path(method_help.__file__).resolve())},
        "binding_projection_sha256": digest(packed({key: value for key, value in projection.items()
                                                     if key != "generated_files"})),
        "outputs": {name: digest(data) for name, data in outputs.items() if name != INDEX},
    }
    outputs[REPORT] = packed(report, pretty=True)
    return outputs, {root / name: data for name, data in inputs.items()}, report


def run(root, generate=False):
    root = Path(root).resolve()
    outputs, snapshots, report = prepare(root)
    if any(path.read_bytes() != data for path, data in snapshots.items()):
        raise ValueError("Readable type inputs changed during rendering")
    if not generate:
        stale = [name for name, data in outputs.items() if not (root / name).is_file() or (root / name).read_bytes() != data]
        if stale:
            raise ValueError("Readable type outputs need regeneration:\n  " + "\n  ".join(stale[:20]))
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
        report, changed = run(args.catalog_root, args.generate)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, str(error) + "\n")
    print(f"PASS: {report['registry']['rows']} shared types; "
          f"{report['registry']['local_declarations']} colocated declarations; {changed} files updated")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Resolve missing retained argument types without rebuilding native bodies.

Only unavailable methods are migrated. The common source resolver supplies
exact C declarations; an ordinary []lmx argument carries a variadic array.
Native admission is unchanged. --check recomputes the migration in memory.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path
import re

import build_adapter_drafts as adapters
import build_c_catalog as catalog
import build_signatures as signatures
import check_signatures
import extract_inventory as census
import native_bindings as native
import native_type_resolution as resolution


REPORT = "bindings/verification/argument_types.json"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def packed(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def gz(value):
    return gzip.compress(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(), mtime=0)


def _blocks(text):
    """Exact native fact blocks, excluding shared table headings."""
    return {match[1]: match[0] for match in re.finditer(r"(?m)^        ([A-Za-z_]\w*):\n(?:(?: {12}[^\n]*|)\n)*", text)}


def update_facts(text, component, records, migrations):
    blocks = _blocks(text)
    original = dict(blocks)
    additions = {}
    changed_ids = set(records)
    changed_ids.update(old for old, new in migrations.items() if new in records)
    for eid, record in records.items():
        previous = next((old for old, new in migrations.items() if new == eid and old in blocks), eid)
        generated = _blocks(native.facts_text(component, [record]))
        if previous not in blocks:
            raise ValueError("Missing retained native fact: " + previous)
        text = text.replace(blocks[previous], generated[eid], 1)
        for alias in record["native_aliases"]:
            name = alias["name"]
            if name in blocks:
                if blocks[name] != generated[name]:
                    raise ValueError("Existing native typedef changed: " + name)
            else:
                if name in additions and additions[name] != generated[name]:
                    raise ValueError("New typedef collision: " + name)
                additions[name] = generated[name]
    if additions:
        text = text.replace("    Entries:\n", "".join(additions[k] for k in sorted(additions)) + "    Entries:\n", 1)
    after = _blocks(text)
    if any(after.get(key) != value for key, value in original.items() if key not in changed_ids):
        raise ValueError("Unrelated native fact block changed")
    return text


def corrected_entry(entry, project):
    """Reparse the retained declaration; migrate a proved nested callable name."""
    parsed = census.scan_decl(resolution.tokens(entry.get("signature", "")), "", bool(entry.get("body")))
    if (not parsed or parsed["name"] == entry["name"]
            or not re.search(r"\( \* (?:\* )*\) \[", parsed["return_type"])):
        return None
    source = entry["source"]
    actual = [row for row in resolution.declarations(str(project), source["path"])
              if row["name"] == parsed["name"] and row["line"] == source["line"]]
    if len(actual) != 1 or actual[0]["signature"] != entry["signature"]:
        raise ValueError("Changed callable name lacks exact retained source evidence")
    fixed = deepcopy(entry)
    fixed.update(name=parsed["name"], abi_symbol=parsed["name"],
                 return_type_original=parsed["return_type"], return_type=census.clean_return_type(parsed["return_type"]),
                 parameters=parsed["parameters"])
    fixed["id"] = "capi_" + sha((entry["component"] + "|callable|" + parsed["name"]).encode())[:16]
    for variant in fixed.get("declarations", []):
        if variant.get("signature") != entry["signature"]:
            raise ValueError("Name migration needs one compatible declaration")
        variant.update(return_type=parsed["return_type"], parameters=deepcopy(parsed["parameters"]))
    fixed["source_correction"] = {"kind": "function_returning_pointer_to_array", "previous_id": entry["id"],
        "previous_name": entry["name"], "previous_return_type": entry["return_type"],
        "previous_parameters": deepcopy(entry["parameters"]),
        "source": resolution.source_fact(project, source["path"], source["line"])}
    return fixed


def selected_parameters(entry, project):
    selected = {}
    for position, parameter in enumerate(entry["parameters"]):
        if parameter.get("c_type") == "...":
            selected[position] = None
            continue
        if entry.get("source_correction"):
            selected[position] = None
            continue
        try:
            native.type_requirement(parameter.get("c_type"), entry["component"], parameter=True)
        except native.NativeDeclarationError:
            normalized = resolution.resolve_parameter(parameter, entry, project)
            if normalized:
                native.type_requirement(normalized["resolved_c_type"], entry["component"], parameter=True)
                selected[position] = normalized
    return selected


def update_plan(old, entry, placement, selected):
    plan = deepcopy(old)
    corrected = bool(entry.get("source_correction"))
    if corrected:
        plan.update(id=entry["id"], symbol=entry["name"], signature=entry["signature"], source=entry["source"])
        plan.update(adapters.adapter_route(entry))
        plan["profile"].update(adapters.declaration_profile(entry, placement))
    for position, normalized in selected.items():
        source = entry["parameters"][position]
        parameter = plan["parameters"][position]
        abi = adapters.abi_plan(source["c_type"], entry["component"], {}, source, source_entry=entry)
        if source["c_type"] == "..." and abi["lmx_type"] != "[]lmx":
            raise ValueError("The shared ABI classifier must use []lmx before this migration")
        parameter.update(c_name=source["name"], c_type=source["c_type"], declaration=source["declaration"],
            abi=abi, lmx_type=abi["lmx_type"],
            source_flags={key: source[key] for key in adapters.SOURCE_PARAMETER_FLAGS if key in source},
            direction="contract_required" if adapters.pointer_contract(abi) else "value",
            semantic_model={"lmx_type": abi["lmx_type"], "converter": abi["conversion"],
                            "requirement": "exact source-derived type; native body and admission remain separate"})
    if corrected:
        abi = adapters.abi_plan(entry["return_type"], entry["component"], {})
        plan["return"].update(c_type=entry["return_type"], lmx_type=abi["lmx_type"], abi=abi,
            semantic_model={"lmx_type": abi["lmx_type"], "converter": abi["conversion"],
                            "requirement": "preserve the exact pointed-to array type and extent"})
    if corrected or any(selected.values()):
        plan["profile"]["native_body_status"] = "NOT_GENERATED_TYPE_CONTRACT_ONLY"
    plan.update(adapters.grouped_route(entry, placement, plan))
    errors = adapters.plan_contract_errors(plan, entry, placement)
    if errors:
        raise ValueError(entry["id"] + ": " + repr(errors))
    return plan


def update_signatures(path, component, plans, migrations):
    """Change selected source-only shapes; keep every existing facade/body."""
    text = path.read_text()
    data = check_signatures.read_source(path, component.ci)
    shapes = signatures.Shapes(component.ci)
    for eid, plan in plans.items():
        old = next((key for key, value in migrations.items() if value == eid and key in data["entries"]), eid)
        row = list(data["entries"][old])
        if not row[3]:
            continue  # Variadic declarations have no finite native signature.
        if row[2]:
            raise ValueError("Attempt to modify an admitted facade signature")
        old_native = row[3]
        if old != eid:
            row[0] = plan["symbol"]
            row[3] = old_native.rsplit("\\", 1)[0] + "\\" + plan["symbol"]
            row[8] = "C99AdapterPlans_" + component.ci + "\\Entries\\" + eid
        shape = shapes.add(plan)
        declaration = "        " + old_native.rsplit("\\", 1)[1] + " :: " + data["signatures"][old_native]
        replacement = "        " + row[3].rsplit("\\", 1)[1] + " :: " + shape
        if text.count(declaration + "\n") != 1:
            raise ValueError("Ambiguous source signature declaration: " + old_native)
        text = text.replace(declaration + "\n", replacement + "\n", 1)
        oldrow = "        @: " + old + " " + catalog.native(data["entries"][old])
        newrow = "        @: " + eid + " " + catalog.native(tuple(row))
        if text.count(oldrow + "\n") != 1:
            raise ValueError("Ambiguous source signature index row: " + old)
        text = text.replace(oldrow + "\n", newrow + "\n", 1)
    additions = {key: value for key, value in shapes.rows.items()
                 if shapes.root + "\\" + key not in data["shapes"]}
    if additions:
        shapes.rows = additions
        lines = "\n".join(shapes.render()[1:]).rstrip() + "\n"
        marker = shapes.root + ":\n"
        if marker not in text:
            raise ValueError("Missing source signature DATA root")
        text = text.replace(marker, marker + lines, 1)
    return text


def prepare(root):
    root = Path(root).resolve()
    project = root.parents[1]
    components, models = catalog.read_catalog(root)
    outputs = {}
    schema_name = (catalog.CATALOG_PATH / "schema.lmx").as_posix()
    schema = (root / schema_name).read_text()
    for number, value in enumerate(models.rows):
        if value[1:] != ("finite_typed_varargs", "specialize_before_publication"):
            continue
        expected = ("[]lmx", *value[1:])
        if value != expected:
            old = "        @: m" + str(number) + " " + catalog.native(value)
            new = "        @: m" + str(number) + " " + catalog.native(expected)
            if schema.count(old + "\n") != 1:
                raise ValueError("Shared variadic model does not match its canonical source")
            schema = schema.replace(old + "\n", new + "\n", 1)
            models.rows[number] = expected
    if schema.encode() != (root / schema_name).read_bytes():
        outputs[schema_name] = schema.encode()
    # Readers append retained rows without rebuilding the importer's dedup
    # indexes. Reuse those exact table IDs when adding the corrected entry.
    for pool in (models, *(pool for component in components for pool in component.tables.values())):
        for number, value in enumerate(pool.rows):
            pool.lookup.setdefault(catalog.frozen(value), number)
    binding_path, help_path = root / "bindings/index.json.gz", root / "bindings/help/index.json.gz"
    bindings = json.loads(gzip.decompress(binding_path.read_bytes()))
    helps = json.loads(gzip.decompress(help_path.read_bytes()))
    original_bindings = deepcopy(bindings)
    original_helps = deepcopy(helps)
    available_digest = sha(packed(bindings["entries"]))
    body_hashes = {name: sha((root / name).read_bytes()) for name in sorted({row["adapter_file"] for row in bindings["entries"].values()})}
    targets, changed_plans, corrections = {}, {}, {}
    migrations = dict(bindings.get("legacy_ids", {}))
    models_before = len(models.rows)
    for component in components:
        originals = {eid: component.decode_entry(eid, row) for eid, row in component.entries.items()}
        relevant = {eid: pair for eid, pair in originals.items() if eid in bindings["unavailable"]}
        if not relevant:
            continue
        chosen, replacements = {}, {}
        for eid, (entry, placement) in relevant.items():
            fixed = corrected_entry(entry, project)
            if fixed:
                if fixed["id"] in originals or fixed["id"] in bindings["entries"]:
                    raise ValueError("Corrected callable identity already exists")
                replacements[eid] = fixed["id"]
                migrations[eid] = fixed["id"]
                entry = fixed
                component.add_entry(entry, placement)
                corrections[entry["id"]] = entry["source_correction"]
            elif entry.get("source_correction"):
                corrections[eid] = entry["source_correction"]
            selected = selected_parameters(entry, project)
            if selected:
                chosen[eid] = (entry, placement, selected)
        if not chosen:
            continue
        if replacements:
            component.entries = {replacements.get(eid, eid): component.entries[replacements.get(eid, eid)] for eid in originals}
            outputs[(catalog.CATALOG_PATH / (component.ci + ".lmx")).as_posix()] = catalog.explicit_cuts(component.text()).encode()
        plan_file = (catalog.PLANS_PATH / (component.ci + ".lmx")).as_posix()
        before_plans = list(adapters._read_component(root / plan_file))
        plans = []
        component_records, component_plans = {}, {}
        for old_plan in before_plans:
            oldid = old_plan["id"]
            if oldid not in chosen:
                plans.append(old_plan)
                continue
            entry, placement, selected = chosen[oldid]
            eid = entry["id"]
            plan = update_plan(old_plan, entry, placement, selected)
            plans.append(plan)
            component_plans[eid] = plan
            old = bindings["unavailable"].pop(oldid)
            described = native.describe(entry, plan, project)
            if not described["requirements"]:
                raise ValueError("Type migration unexpectedly admitted a native body")
            row = deepcopy(old)
            for key in ("native_gate", "native_symbol", "native_header", "native_prototype", "native_status", "native_resolution", "native_return_source", "native_implementation", "native_build_requirements", "return", "requirements"):
                row[key] = described[key]
            row.update(id=eid, symbol=entry["name"], native_aliases=described["aliases"],
                       native_types=described["native_types"],
                       data=[{key: field[key] for key in ("name", "type")} for field in described["data"]],
                       parameter_mapping=[{key: field[key] for key in ("name", "c_name", "c_type")} for field in described["data"]],
                       type_resolution=described["type_resolution"])
            if entry.get("source_correction"):
                for position in selected:
                    parameter = entry["parameters"][position]
                    field = next(f for f in described["data"] if f["c_name"] == parameter["name"])
                    native_type = native.backend_requirement(described, field["type"], parameter_name=field["name"])
                    row["type_resolution"][parameter["name"]] = resolution.contract(parameter, entry, native_type, project=project)
                    row["type_resolution"][parameter["name"]]["evidence"].append(entry["source_correction"])
                native_return = native.backend_requirement(described, row["return"])
                row["type_resolution"]["return"] = resolution.contract({"name": "return", "c_type": entry["return_type"]}, entry, native_return, project=project)
            if oldid != eid:
                row.update(help_anchor="method-" + eid, public_path=row["library_path"] + "\\" + adapters.operation_name(entry),
                           alias_path=row["library_path"] + "\\" + adapters.operation_name(entry),
                           body_path=plan["binding_path"], prepared_binding_path=plan["prepared_binding_path"])
                row["old_routes"] = sorted(set(row.get("old_routes", [])) | {value for key, value in old.items() if key in ("body_path", "public_path", "alias_path", "prepared_binding_path") and value} | {original_helps["entries"][oldid]["binding_path"]})
            bindings["unavailable"][eid] = row
            component_records[eid] = row
            old_help = helps["entries"].pop(oldid)
            help_row = deepcopy(old_help)
            help_row.update(id=eid, symbol=entry["name"], help_anchor=row["help_anchor"],
                            limitations=row["requirements"],
                            lmx_return_type=row["return"] or ("void" if entry["return_type"] == "void"
                                                             else old_help.get("lmx_return_type")),
                            return_type=entry["return_type"],
                            type_resolution=row["type_resolution"])
            fields = {field["c_name"]: field for field in described["data"]}
            parameters = {parameter["name"]: parameter for parameter in entry["parameters"]}
            for argument in help_row["arguments"]:
                name = argument.get("c_name", argument["name"])
                if name in fields:
                    argument.update(name=fields[name]["name"], type=fields[name]["type"], c_type=parameters[name]["c_type"])
            if oldid != eid:
                help_row["binding_path"] = row["public_path"]
                help_row["legacy_help_anchors"] = sorted(set(help_row.get("legacy_help_anchors", [])) | {old_help["help_anchor"]})
            helps["entries"][eid] = help_row
            targets[eid] = {"component": component.cid, "symbol": entry["name"],
                            "parameters": [entry["parameters"][position]["name"] for position in selected],
                            "types": [fields[entry["parameters"][position]["name"]]["type"] for position in selected]}
        changed_plans.update(component_plans)
        encoded = catalog.explicit_cuts(adapters.encode_component(component, plans)).encode()
        if encoded != (root / plan_file).read_bytes():
            outputs[plan_file] = encoded
        native_file = "bindings/native/" + component.ci + ".lmx"
        updated_native = update_facts((root / native_file).read_text(), component.cid, component_records, migrations).encode()
        if updated_native != (root / native_file).read_bytes():
            outputs[native_file] = updated_native
        signature_file = "signatures/components/" + component.ci + ".lmx"
        updated_signatures = update_signatures(root / signature_file, component, component_plans, migrations).encode()
        if updated_signatures != (root / signature_file).read_bytes():
            outputs[signature_file] = updated_signatures
    if len(models.rows) != models_before:
        raise ValueError("Migration unexpectedly needs a new shared catalogue model")
    if migrations:
        bindings["legacy_ids"] = migrations
    # Rewrite only the selected unavailable routes, leaving existing bodies and
    # all unrelated route choices byte-for-byte equivalent as data.
    for eid in targets:
        row = bindings["unavailable"][eid]
        for path in set(row.get("old_routes", [])) | {row["public_path"], row["body_path"], row["alias_path"]}:
            owner = bindings["legacy_paths"].get(path)
            if owner is not None and owner != eid and migrations.get(owner) != eid:
                raise ValueError("Migrated source route collision: " + path)
            bindings["legacy_paths"][path] = eid
            bindings["old_routes"][path] = row["help_file"] + "#" + row["help_anchor"]
        row["old_routes"] = sorted(set(row.get("old_routes", [])) | {row["public_path"], row["body_path"], row["alias_path"]})
    index_path = root / "catalog_index.json.gz"
    index = json.loads(gzip.decompress(index_path.read_bytes()))
    changed_catalogues = {name: content for name, content in outputs.items() if name.startswith("bindings/source/catalog/")}
    source_lines = {}
    for content in changed_catalogues.values():
        for number, line in enumerate(content.decode().splitlines(), 1):
            match = re.match(r"        @: (capi_\w+) ", line)
            if match:
                source_lines[match[1]] = number
    for row in index["rows"]:
        if row[0] in migrations:
            row[0] = migrations[row[0]]
            row[1] = bindings["unavailable"][row[0]]["symbol"]
        if row[0] in source_lines:
            row[5] = source_lines[row[0]]
    index_bytes = gz(index)
    if index_bytes != index_path.read_bytes():
        outputs["catalog_index.json.gz"] = index_bytes
    if bindings["entries"] != original_bindings["entries"]:
        raise ValueError("An existing available binding changed")
    unrelated = set(original_bindings["unavailable"]) - set(targets) - migrations.keys()
    if any(bindings["unavailable"][eid] != original_bindings["unavailable"][eid] for eid in unrelated):
        raise ValueError("An unrelated unavailable binding changed")
    if any(helps["entries"][eid] != original_helps["entries"][eid] for eid in original_helps["entries"] if eid not in targets and eid not in migrations):
        raise ValueError("An unrelated method description changed")
    for name, content in outputs.items():
        if name in bindings["generated_files"]:
            bindings["generated_files"][name] = sha(content)
    outputs["bindings/help/index.json.gz"] = gz(helps)
    bindings["generated_files"]["bindings/help/index.json.gz"] = sha(outputs["bindings/help/index.json.gz"])
    outputs["bindings/index.json.gz"] = gz(bindings)
    report = {"format": "lmx.argument-types-migration.v1", "status": "SOURCE_TYPE_CONTRACTS_RESOLVED",
              "methods": len(targets), "parameters": sum(len(row["parameters"]) for row in targets.values()),
              "variadic_arrays": sum(typ == "[]lmx" for row in targets.values() for typ in row["types"]),
              "type_contracts": targets, "legacy_ids": migrations,
              "preserved": {"available_bindings": len(bindings["entries"]), "available_bindings_sha256": available_digest,
                            "native_body_files_sha256": body_hashes},
              "native_admission": "UNCHANGED", "native_compilation": "NOT_RUN", "runtime": "NOT_RUN"}
    report["inputs_sha256"] = {"tools/" + name: sha(Path(__file__).with_name(name).read_bytes())
                              for name in (Path(__file__).name, "native_type_resolution.py", "native_bindings.py", "native_type_table.py", "extract_inventory.py", "build_adapter_drafts.py", "build_c_catalog.py")}
    report["inputs_sha256"]["types/type_table.lmx"] = sha((root / "types/type_table.lmx").read_bytes())
    outputs[REPORT] = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True).encode() + b"\n"
    if any(sha((root / name).read_bytes()) != digest for name, digest in body_hashes.items()):
        raise ValueError("Native bodies changed during migration preparation")
    return outputs, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--generate", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs, report = prepare(args.catalog_root)
    pending = [name for name, content in outputs.items() if not (args.catalog_root / name).is_file() or (args.catalog_root / name).read_bytes() != content]
    if args.generate:
        for name in pending:
            path = args.catalog_root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(outputs[name])
    print(json.dumps({key: report[key] for key in ("status", "methods", "parameters", "variadic_arrays", "legacy_ids", "native_admission")}, ensure_ascii=False))
    print(json.dumps({"mode": "GENERATE" if args.generate else "CHECK", "pending_files": pending}, ensure_ascii=False))
    raise SystemExit(bool(pending) and args.check)


if __name__ == "__main__":
    main()

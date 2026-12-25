#!/usr/bin/env python3
"""Check native bindings against their retained declarations and source facts.

This verifies coverage, exact formal order/types, first-declaration links and
single direct C calls. It does not execute LMX or establish a selected C ABI.
"""
from __future__ import annotations
import argparse
import copy
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

import build_c_catalog as census
from build_adapter_drafts import grouped_fields, alias_rows, iterate_adapter_plans, plan_contract_errors, binding_index, source_locations
from check_lmx_sources import check
import native_bindings as native
from lmx_declarations import inspection_line, single

LEGACY_SOURCE_HEAD = re.compile(r"(?m)^[ \t]*(?:fn|sub):[ \t]+(?!#)\S")


def declaration_fixtures():
    """C declarator cases whose wrong spelling changes ABI or mutability."""
    cases = (
        ("const char *", False, "typedef const char * T;"),
        ("char * const", False, "typedef char * const T;"),
        ("struct timeval", False, "typedef struct timeval T;"),
        ("void * ( * ) ( size_t )", False, "typedef void * ( * T ) ( size_t );"),
        ("void ( * * ) ( int )", True, "typedef void ( * * T ) ( int );"),
        ("int [ 7 ]", True, "typedef int * T;"),
        ("int [ 3 ] [ 4 ]", True, "typedef int ( * T ) [ 4 ];"),
        ("int ( * ) [ 4 ]", True, "typedef int ( * T ) [ 4 ];"),
        ("int [ restrict static 5 ]", True, "typedef int * restrict T;"),
    )
    outcomes = [{"source": source, "parameter": parameter,
                 "pass": native.alias_declaration(source, "T", parameter) == expected}
                for source, parameter, expected in cases]
    for source, parameter in (("int [ 5 ]", False), ("int [ 2 ] [ n ]", True),
                              ("int; invalid", False), ("int (*", False), ("void", True)):
        try:
            native.alias_declaration(source, "T", parameter)
        except native.NativeDeclarationError:
            rejected = True
        else:
            rejected = False
        outcomes.append({"source": source, "parameter": parameter, "reject": True, "pass": rejected})
    function_type = {"callback_shape": {"slot_kind": "direct_callback_value", "contracts": [{"pointer_depth": 0}]}}
    pointer_type = {"callback_shape": {"slot_kind": "direct_callback_value", "contracts": [{"pointer_depth": 1}]}}
    for source, abi, expected in (("Callback", function_type, "@c.Callback"),
                                   ("Callback", pointer_type, "c.Callback"),
                                   ("Callback *", pointer_type, "@c.Callback"),
                                   ("LIBSSH2_PUBLICKEY *", None, "@c.LIBSSH2_PUBLICKEY")):
        actual, _ = native.type_requirement(source, "fixture", parameter=True, abi=abi)
        outcomes.append({"source": source, "expected": expected, "pass": actual == expected})
    entry = {"id": "fixture_export", "component": "fixture", "name": "fixture_export",
             "canonical_header": "fixture.h", "return_type": "apr_status_t",
             "return_type_original": "APR_DECLARE ( apr_status_t )", "unresolved": True,
             "parameters": [{"name": "value", "c_type": "int"}]}
    plan = {"profile": {"parameter_contract": "FIXED"}, "parameters": [{"abi": {}}], "return": {"abi": {}}}
    for label, original, argument, accepted in (
            ("resolved_export_annotation", "APR_DECLARE ( apr_status_t )", "int", True),
            ("unknown_return_macro", "UNKNOWN ( apr_status_t )", "int", False),
            ("mismatched_return_macro", "APR_DECLARE ( int )", "int", False),
            ("unresolved_argument_in_export", "APR_DECLARE ( apr_status_t )", "int ( *", False)):
        changed = copy.deepcopy(entry)
        changed["return_type_original"] = original
        changed["parameters"][0]["c_type"] = argument
        actual = not native.describe(changed, plan)["requirements"]
        outcomes.append({"case": label, "expected_available": accepted, "pass": actual == accepted})
    yaml = {**entry, "component": "documents:libyaml", "canonical_header": "yaml.h",
            "return_type_original": "YAML_DECLARE ( int )", "return_type": "( int )"}
    resolved = native.describe(yaml, plan)
    outcomes.append({"case": "yaml_parenthesized_census_return", "pass": not resolved["requirements"] and resolved["return"] == "int"})
    mismatched_yaml = {**yaml, "return_type_original": "YAML_DECLARE ( void )"}
    outcomes.append({"case": "yaml_mismatched_source_return", "pass": bool(native.describe(mismatched_yaml, plan)["requirements"])})
    for name in ("end", "copy", "include", "merge", "lmx", "size_t"):
        named = copy.deepcopy(entry)
        named["parameters"][0]["name"] = name
        data = native.describe(named, plan)["data"]
        outcomes.append({"case": "ordinary_DATA_name_" + name, "pass": data[0]["name"] == name})
    bson = {**entry, "component": "databases:mongo_c_driver", "canonical_header": "bson/bson-version-functions.h",
            "return_type_original": "BSON_BEGIN_DECLS BSON_EXPORT ( int )", "return_type": "int"}
    resolved_bson = native.describe(bson, plan)
    outcomes.append({"case": "bson_pinned_linkage_prefix", "pass": not resolved_bson["requirements"] and resolved_bson["return"] == "int"})
    for label, changed in (
            ("unknown_linkage_prefix", {**bson, "return_type_original": "UNKNOWN_BEGIN_DECLS BSON_EXPORT ( int )"}),
            ("bson_prefix_outside_pinned_component", {**bson, "component": "unrelated:fixture"}),
            ("bson_prefix_return_mismatch", {**bson, "return_type": "double"})):
        outcomes.append({"case": label, "pass": bool(native.describe(changed, plan)["requirements"])})
    for label, source, rejected in (
            ("ordinary_sub_method", "sub:\n    return: c.subtract(a b)\n", False),
            ("ordinary_fn_method", "fn: # ordinary graph name\n    return: c.value()\n", False),
            ("ordinary_required_method", "required:\n    c.value()\n", False),
            ("legacy_sub_declaration", "sub: subtract (int: a; int: b) int\n", True),
            ("legacy_fn_declaration", "fn: compute (int: x) int\n", True),
            ("explicit_required_flag", "required: x\n", False)):
        outcomes.append({"case": label, "pass": bool(LEGACY_SOURCE_HEAD.search(source)) == rejected})
    tensor = {"id": "fixture_tensor", "component": "tensors:mint", "name": "mt_fixture",
              "canonical_header": "mint.h", "availability": "application_implementation_required",
              "return_type": "float", "parameters": [{"name": "x", "c_type": "float"}],
              "declarations": [{"body": True, "return_type": "MTDEF mt_float",
                                "parameters": [{"name": "x", "c_type": "mt_float"}],
                                "signature": "MTDEF mt_float mt_fixture(mt_float x)",
                                "source": {"path": "third_party/lmx_c99_compact/vendor/mint/mint.h", "line": 1},
                                "conditions": ["ifdef MT_IMPLEMENTATION"]}]}
    supplied = native.describe(tensor, plan)
    outcomes.append({"case": "supplied_tensor_header_implementation",
                     "pass": not supplied["requirements"] and bool(supplied["native_implementation"])
                             and bool(supplied["native_build_requirements"])})
    for label, mutate in (
            ("tensor_without_definition", lambda row: row.update(declarations=[])),
            ("tensor_wrong_definition_signature", lambda row: row["declarations"][0].update(return_type="double")),
            ("tensor_disabled_definition", lambda row: row["declarations"][0].update(conditions=["if 0"])),
            ("unimplemented_not_enabled_by_body", lambda row: row.update(ffi_disposition="unimplemented_declaration_contract")),
            ("application_hook_not_enabled_by_body", lambda row: row.update(component="platform_extra:sdl3"))):
        changed = copy.deepcopy(tensor)
        mutate(changed)
        checked = native.describe(changed, plan)
        outcomes.append({"case": label, "pass": bool(checked["requirements"])})
    return outcomes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    root = args.catalog_root.resolve()
    components, _ = census.read_catalog(root)
    decoded = {eid: c.decode_entry(eid, row) for c in components for eid, row in c.entries.items()}
    plans = list(iterate_adapter_plans(root))
    projected = {p["id"]: p for p in plans}
    errors, checks = [], Counter()
    fixtures = declaration_fixtures()
    if not all(row["pass"] for row in fixtures):
        errors.append({"native_declaration_fixtures": fixtures})
    if len(projected) != len(plans) or set(projected) != set(decoded):
        errors.append("Plan identity coverage differs from original C declarations")
    projection = binding_index(root)
    index, unavailable = projection["entries"], projection.get("unavailable", {})
    candidates = {eid for eid, p in projected.items() if p["callable"]}
    if set(index) & set(unavailable) or set(index) | set(unavailable) != candidates:
        errors.append("Native wrappers and source requirements do not partition source candidates")
    by_alias = {row["alias_path"]: row for row in (*index.values(), *unavailable.values())}
    policy_seen = set()
    for line in (root / "bindings/defaults.lmx").read_text(encoding="utf-8").splitlines():
        line = inspection_line(line)
        match = re.fullmatch(r"    @: choice\d+ (?::= )?(.*)", line)
        if not match:
            continue
        public, target = census.NativeReader(match[1]).read()
        if public in policy_seen or target not in by_alias or by_alias[target].get("default_path") != public:
            errors.append("Default policy lost its selected source candidate: " + public)
        policy_seen.add(public)
        checks["retained_default_choices"] += 1
    texts = {name: (root / name).read_text(encoding="utf-8") for name in {r["adapter_file"] for r in index.values()}}
    lines = {name: list(alias_rows(text)) for name, text in texts.items()}
    locations = {name: source_locations(text, name) for name, text in texts.items()}
    help_texts = {}
    facts = {}

    def block(row, field):
        source = lines[row["adapter_file"]]
        start = row[field] - 1
        indent = len(source[start]) - len(source[start].lstrip())
        end = start + 1
        while end < len(source):
            line = source[end]
            if line.strip() and not line.lstrip().startswith("#") and len(line) - len(line.lstrip()) <= indent:
                break
            end += 1
        return [line[indent:] for line in source[start:end]]

    for eid, plan in projected.items():
        if eid not in decoded:
            continue
        entry, placement = decoded[eid]
        errors.extend(eid + ": " + problem for problem in plan_contract_errors(plan, entry, placement, allow_legacy_routes=True))
        checks["unchanged_source_plans"] += 1
        if not plan["callable"]:
            checks["metadata_without_executable_wrapper"] += 1
            continue
        row = index.get(eid, unavailable.get(eid))
        if row is None:
            continue
        expected = native.describe(entry, plan)
        for field in ("native_gate", "native_symbol", "native_header", "native_prototype", "native_status", "native_resolution", "native_return_source", "native_implementation", "native_build_requirements", "return", "requirements"):
            if row.get(field) != expected[field]:
                errors.append(eid + ": mismatched native " + field)
        if row.get("native_aliases") != expected["aliases"]:
            errors.append(eid + ": changed native alias declaration facts")
        if row.get("source") != entry["source"] or row.get("source_signature") != entry.get("signature", ""):
            errors.append(eid + ": lost exact source evidence")
        wanted_data = [{"name": f["name"], "type": f["type"]} for f in expected["data"]]
        if row["data"] != wanted_data:
            errors.append(eid + ": native formals changed order or type")
        help_name = row.get("help_file", "")
        if help_name not in help_texts:
            help_texts[help_name] = (root / help_name).read_text(encoding="utf-8") if help_name and (root / help_name).is_file() else ""
        if 'id="' + row.get("help_anchor", "") + '"' not in help_texts[help_name]:
            errors.append(eid + ": method help anchor missing")
        for old in row.get("old_routes", []):
            if projection.get("legacy_paths", {}).get(old) != eid:
                errors.append(eid + ": old source route lost its identity")
        filename = row["native_facts"]
        if filename not in facts:
            facts[filename] = native.read_facts(root / filename)
        fact = facts[filename]["Entries"].get(eid, {})
        if (fact.get("symbol"), fact.get("header"), fact.get("signature"), fact.get("status")) != (row["native_symbol"], row["native_header"], row["source_signature"], row["native_status"]):
            errors.append(eid + ": native facts differ from wrapper/source requirements")
        if fact.get("Requirements", []) != row["requirements"]:
            errors.append(eid + ": native facts lost source requirements")
        if fact.get("BuildRequirements", []) != row["native_build_requirements"]:
            errors.append(eid + ": native facts lost the selected build profile")
        implementation = row["native_implementation"]
        if implementation and ((fact.get("implementation_source"), fact.get("implementation_line"), fact.get("implementation_signature")) !=
                               (implementation["source"]["path"], str(implementation["source"]["line"]), implementation["signature"]) or
                               fact.get("ImplementationConditions", []) != implementation["conditions"]):
            errors.append(eid + ": native facts lost the supplied definition evidence")
        for alias in row["native_aliases"]:
            if facts[filename]["Types"].get(alias["name"]) != {"source": alias["source"], "role": alias["role"]}:
                errors.append(eid + ": native alias qualifier/declarator changed")
        if expected["requirements"]:
            if eid not in unavailable or "body_line" in row:
                errors.append(eid + ": source-only requirements acquired an executable declaration")
            try:
                native.emit_header(facts[filename], [eid])
            except ValueError:
                pass
            else:
                errors.append(eid + ": source-only entry was admitted to a native prelude")
            checks["explicit_source_requirements"] += 1
            continue
        if eid not in index:
            errors.append(eid + ": fixed native declaration has no wrapper")
            continue
        for line_key, path_key in (("body_line", "body_path"), ("data_line", "data_path"), ("alias_line", "alias_path"), ("public_line", "public_path"), ("prefixed_line", "prefixed_path")):
            if not row.get(path_key):
                continue
            if row[line_key] != locations[row["adapter_file"]].get(row[path_key]):
                errors.append(eid + ": link does not target the first " + path_key)
        data = []
        for line in block(row, "data_line")[1:]:
            if not line.strip() or line.lstrip().startswith(("#", "---")):
                continue
            if not line.startswith("    ") or line.startswith("        ") or line.rstrip().endswith(":"):
                break
            data.append(line)
        wanted = ["    " + f["type"] + ": " + f["name"] for f in expected["data"]]
        if expected["return"]:
            wanted.append("    return: " + expected["return"])
        if data != ["    " + field for field in grouped_fields([item.strip() for item in wanted])]:
            errors.append(eid + ": shared DATA differs from complete native contract")
        code = [line.strip() for line in block(row, "body_line")[1:] if line.strip() and not line.lstrip().startswith(("#", "---"))]
        call = native.native_call_text(expected)
        if code != [call]:
            errors.append(eid + ": body is not the one ordered direct native call")
        for path_key, line_key in (("alias_path", "alias_line"), ("public_path", "public_line"), ("prefixed_path", "prefixed_line")):
            if not row.get(path_key):
                continue
            name = row[path_key].rsplit("\\", 1)[-1]
            line = lines[row["adapter_file"]][row[line_key] - 1].strip()
            target = row["body_path"]
            if path_key == "public_path" and row.get("default_path"):
                target = row.get("default_target_path", target)
                if target != row.get("prefixed_path", row["body_path"]):
                    errors.append(eid + ": default alias does not select its library-prefixed reference")
            signature = (row["signature_path"].rsplit("\\", 1)[-1]
                         if row[path_key] == row["alias_path"] else row["signature_path"])
            reference_value = path_key == "public_path" and target == row.get("prefixed_path")
            value = target if reference_value else "@(" + target + ")"
            from package_notation import published_text
            if published_text(line) != published_text(single(name, "@" + signature, value)):
                errors.append(eid + ": alias does not reference its exact native body")
        if row["body_path"] not in row["old_routes"]:
            errors.append(eid + ": current native route would change the next index projection")
        checks["direct_native_wrappers"] += 1
    forbidden = re.compile(r"BridgeLower|BridgeDraftRequest|BridgeAbi|C99Catalog_")
    for name, text in texts.items():
        code = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))
        if forbidden.search(code) or LEGACY_SOURCE_HEAD.search(code):
            errors.append(name + ": runtime lowering dependency or legacy form")
    static = []
    for name in sorted(projection.get("generated_files", {})):
        path = root / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != projection["generated_files"][name]:
            errors.append(name + ": generated source hash differs")
        if path.suffix in {".lm2", ".lmx"}:
            result = check(path)
            if result["errors"] or result["unsupported"]:
                static.append(result)
            checks["static_sources"] += 1
    if static:
        errors.append({"static_problems": static})
    report = {"status": "ADAPTER_CONSISTENCY_PASS" if not errors else "FAIL", "checks": dict(checks),
              "entries": len(decoded), "plans": len(plans), "native_wrappers": len(index), "source_requirements": len(unavailable),
              "errors": errors, "native_declaration_fixtures": fixtures, "runtime": "NOT_RUN",
              "C_ABI_validation": "NOT_ESTABLISHED_BY_THIS_CHECK",
              "tools_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (Path(__file__), Path(__file__).with_name("build_adapter_drafts.py"), Path(native.__file__))}}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("status", "checks", "entries", "plans", "native_wrappers", "source_requirements")}, ensure_ascii=False))
    if errors:
        print(json.dumps(errors[:10], ensure_ascii=False))
    raise SystemExit(bool(errors))


if __name__ == "__main__":
    main()

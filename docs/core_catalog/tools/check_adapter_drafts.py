#!/usr/bin/env python3
"""Cross-check canonical C facts, typed plans and concrete LMX gate bodies.

This is a source consistency check, not P0 parsing, C ABI acceptance or LMX
execution. It catches omissions, wrong IDs/signatures, wrong native targets,
metadata-only pseudo-gates, absent typed formals and accidental layout damage.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

import build_c_catalog as census
from build_adapter_drafts import iterate_adapter_plans, typed_facades, plan_contract_errors, binding_index, facade_data
from check_lmx_sources import check


def blocks(text, indent):
    pattern = re.compile(r"^" + " " * indent + r"([A-Za-z_][A-Za-z_0-9]*):$", re.M)
    matches = list(pattern.finditer(text))
    return {m[1]: text[m.start():matches[i+1].start() if i+1 < len(matches) else len(text)] for i, m in enumerate(matches)}


def argument_vector_contract(text, names):
    """Recognize the emitted explicit collector, not arbitrary LMX semantics."""
    declarations = re.findall(r"^ +@: ([A-Za-z_]\w*) (\(copy\(\(\)\)(?:; [A-Za-z_]\w*)*\))$", text, re.MULTILINE)
    if len(declarations) != 1:
        return False
    vector, collector = declarations[0]
    expected = "(copy(())" + "".join("; " + name for name in names) + ")"
    return (vector not in set(names) | {"context", "request"}
            and collector == expected
            and "sys\\resize(" + vector not in text
            and vector + "[" not in text
            and "arguments := " + vector + "; expectedArity := " + str(len(names)) in text)


def argument_vector_fixtures():
    """A grouping-only singleton must never stand in for one Array element.

    These are source-contract fixtures, not an LMX execution claim. The exact
    construction uses the common value collector, including zero/one actuals.
    It never writes native scalars directly into Structure address slots or
    mistakes the address of a CODE local for a typed arena record.
    """
    outcomes = []
    cases = (("empty", [], [], "argumentsVector"),
             ("scalar_singleton", ["int"], ["arg_0"], "argumentsVector"),
             ("resource_singleton", ["@BridgeData\\Resource"], ["arg_0"], "argumentsVector"),
             ("mixed", ["int", "@BridgeData\\Resource", "[]char"], ["arg_0", "arg_1", "arg_2"], "argumentsVector"),
             ("formal_name_collision", ["int", "int"], ["argumentsVector", "argumentsVector_"], "argumentsVector__"))
    for name, types, names, vector in cases:
        plan = {"adapter_mode": "typed_prepared_gate", "id": "fixture_" + name,
                "symbol": name, "status": "DRAFT", "prepared_binding_path": "Fixture\\prepared",
                "parameters": [{"lmx_type": typ, "lmx_name": formal} for typ, formal in zip(types, names)]}
        text = typed_facades([plan])
        collector = "(copy(())" + "".join("; " + formal for formal in names) + ")"
        valid = argument_vector_contract(text, names) and "@: " + vector + " " + collector in text
        outcomes.append({"case": name, "arity": len(types), "pass": valid})
        if name == "scalar_singleton":
            mutations = {
                "reject_transparent_singleton": text.replace(collector, "(arg_0)"),
                "reject_native_local_address": text.replace(collector, "(copy(()); @arg_0)"),
                "reject_scalar_physical_store": text.replace(collector, "(copy(()))\n        sys\\resize(argumentsVector; 1)\n        argumentsVector[0] := arg_0"),
            }
            outcomes.extend({"case": label, "arity": 1, "pass": not argument_vector_contract(source, names)}
                            for label, source in mutations.items())
        if name == "mixed":
            wrong_order = text.replace(collector, "(copy(()); arg_1; arg_0; arg_2)")
            outcomes.append({"case": "reject_reordered_actuals", "arity": len(types),
                             "pass": not argument_vector_contract(wrong_order, names)})
    return outcomes


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--catalog-root", type=Path, required=True)
    ap.add_argument("--report", type=Path, required=True)
    args = ap.parse_args()
    root = args.catalog_root.resolve()
    components, _ = census.read_catalog(root)
    decoded = {eid: c.decode_entry(eid, row) for c in components for eid, row in c.entries.items()}
    original = {eid: pair[0] for eid, pair in decoded.items()}
    plans = list(iterate_adapter_plans(root))
    projected = {p["id"]: p for p in plans}
    errors, checks = [], Counter()
    vector_fixtures = argument_vector_fixtures()
    if not all(row["pass"] for row in vector_fixtures):
        errors.append({"argument_vector_fixtures": vector_fixtures})
    if len(projected) != len(plans):
        errors.append("Duplicate typed plan identity")
    missing, extra = sorted(set(original)-set(projected)), sorted(set(projected)-set(original))
    if missing or extra:
        errors.append({"missing_plans": missing, "extra_plans": extra})
    index = binding_index(root)["entries"]
    if set(index) != {eid for eid, p in projected.items() if p["callable"]}:
        errors.append("Binding index coverage differs from callable catalogue")
    texts = {name: (root / name).read_text() for name in {r["adapter_file"] for r in index.values()}}
    lines = {name: text.splitlines() for name, text in texts.items()}

    def source_block(row, field):
        source = lines[row["adapter_file"]]
        start = row[field] - 1
        indent = len(source[start]) - len(source[start].lstrip())
        end = start + 1
        while end < len(source):
            line = source[end]
            if line.strip() and len(line) - len(line.lstrip()) <= indent:
                break
            end += 1
        return "\n".join(line[indent:] for line in source[start:end])

    for eid, plan in projected.items():
        source = original.get(eid)
        if source is None:
            continue
        errors.extend(eid + ": " + problem for problem in plan_contract_errors(plan, source, decoded[eid][1]))
        checks["canonical_route_and_profile"] += 1
        for key, source_key in (("symbol", "name"), ("signature", "signature"), ("source", "source"), ("component", "component")):
            checks["identity_fields"] += 1
            if plan[key] != source.get(source_key, ""):
                errors.append(eid + ": mismatched " + key)
        if plan["callable"] != census.is_callable(source):
            errors.append(eid + ": changed callable classification")
        if len(plan["parameters"]) != len(source.get("parameters", [])):
            errors.append(eid + ": arity changed")
        for parameter, src in zip(plan["parameters"], source.get("parameters", [])):
            checks["parameter_declarations"] += 1
            if parameter["c_type"] != src.get("c_type") or parameter["declaration"] != src.get("declaration", ""):
                errors.append(eid + ": C parameter declaration changed")
            if parameter["abi"].get("pointer_depth") is not None and parameter["abi"]["pointer_depth"] < 0:
                errors.append(eid + ": invalid pointer depth")
            if not parameter["lmx_type"] or not parameter["abi"]["requirements"]:
                errors.append(eid + ": missing type/ABI requirements")
        if plan["return"]["c_type"] != source.get("return_type"):
            errors.append(eid + ": C return declaration changed")
        if not plan["callable"]:
            if plan["c_gate"] or plan["binding_path"] or plan["prepared_binding_path"]:
                errors.append(eid + ": metadata-only record acquired a gate")
            checks["metadata_only_without_gate"] += 1
            continue
        checks["callable_gates"] += 1
        row = index[eid]
        direct = plan["adapter_mode"] == "direct_scalar"
        facade = source_block(row, "body_line")
        data = source_block(row, "data_line")
        fields, result = facade_data(source, plan)
        expected_fields = ["    " + typ + ": " + name for typ, name in fields]
        declared = []
        for line in data.splitlines()[1:]:
            if not line.strip() or line.lstrip().startswith(("#", "---")):
                continue
            if not line.startswith("    ") or line.startswith("        ") or line.rstrip().endswith(":"):
                break
            declared.append(line)
        if declared != expected_fields + (["    return: " + result] if result else []):
            errors.append(eid + ": shared DATA declaration/order/result differs")
        for path_key, line_key in (("alias_path", "alias_line"), ("public_path", "public_line")):
            name = row[path_key].rsplit("\\", 1)[-1]
            line = lines[row["adapter_file"]][row[line_key] - 1].strip()
            if not line.startswith("@") or (": " + name + " " + plan["binding_path"]) not in line:
                errors.append(eid + ": alias does not reference its exact CODE")
            checks["real_aliases"] += 1
        if row["body_path"] != plan["binding_path"] or row["prepared_binding_path"] != plan["prepared_binding_path"]:
            errors.append(eid + ": index route differs from plan")
        if "required:" in data.split("\n    " + facade.splitlines()[0], 1)[0]:
            errors.append(eid + ": redundant required in shared DATA")
        if direct:
            gate_body = facade
            wanted = ("return: " if result else "") + plan["c_gate"] + "(" + ", ".join(name for _, name in fields) + ")"
            if [line.strip() for line in facade.splitlines()[1:] if line.strip() and not line.strip().startswith("#")] != [wanted]:
                errors.append(eid + ": scalar native actuals/body changed")
        else:
            gate_body = source_block(row, "prepared_line")
            names = [p["lmx_name"] for p in plan["parameters"]]
            if not argument_vector_contract(facade, names):
                errors.append(eid + ": arguments are not one fresh exact-arity reference vector")
            if ("return: " + plan["prepared_binding_path"] + "(request := request)") not in facade:
                errors.append(eid + ": typed facade calls wrong prepared gate")
            if re.search(r"\bc\.[A-Za-z_]", facade):
                errors.append(eid + ": typed facade duplicated native implementation")
            catalog_root = "C99Catalog_" + census.ident(plan["component"])
            whole_sources = "BridgeLower\\open(request, @" + catalog_root + ", @" + catalog_root + "\\Entries\\" + eid + ")"
            if whole_sources not in gate_body:
                errors.append(eid + ": catalogue/entry must be passed as whole Structure references")
            if "finally:" not in gate_body or "BridgeLower\\release(f)" not in gate_body or "BridgeLower\\finish(f, s)" not in gate_body:
                errors.append(eid + ": prepared gate lost lifecycle operations")
            checks["typed_facades"] += 1
        calls = re.findall(r"\bc\.[A-Za-z_]\w*\s*\(", gate_body)
        if calls != [plan["c_gate"] + "("]:
            errors.append(eid + ": native target mismatch " + repr(calls))
    static = []
    for directory in (root / "adapter_plans", root / "bindings"):
        for path in sorted(directory.iterdir()):
            if path.suffix in {".lm2", ".lmx"}:
                row = check(path)
                checks["static_files"] += 1
                if row["errors"] or row["unsupported"]:
                    static.append(row)
    request = root / "bridge/typed_request.lm2"
    row = check(request)
    checks["static_files"] += 1
    if row["errors"] or row["unsupported"]:
        static.append(row)
    if static:
        errors.append({"static_problems": static})
    report = {"status": "ADAPTER_CONSISTENCY_PASS" if not errors else "FAIL", "checks": dict(checks),
              "entries": len(original), "plans": len(plans), "errors": errors,
              "argument_vector_fixtures": vector_fixtures,
              "runtime": "NOT_RUN", "C_ABI_validation": "NOT_ESTABLISHED_BY_THIS_CHECK",
              "tools_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (Path(__file__), Path(__file__).with_name("build_adapter_drafts.py"), root / "types/c_abi_types.py")}}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ("status", "checks", "entries", "plans")}, ensure_ascii=False))
    if errors:
        print(json.dumps(errors[:10], ensure_ascii=False))
    raise SystemExit(bool(errors))


if __name__ == "__main__":
    main()

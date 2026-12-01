#!/usr/bin/env python3
"""Correct proved callback pointer/array slots without rebuilding other ABI facts.

Canonical declarations, identities, admission profiles and every unrelated
parameter/result are retained. This is a source/metadata migration, not a C or
LMX ABI execution test. --check reports pending corrections without writing.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path

import build_c_catalog as catalog
import build_adapter_drafts as adapters


REPLACED_KEYS = ("kind", "abi_family", "lmx_type", "pointer_depth", "qualifiers",
                 "pointee", "declarator_status", "conversion", "status", "callback_shape")
OLD_CALLBACK_REQUIREMENTS = {
    "calling convention, result/argument types and userdata lifetime",
    "ordinary C callback uses an admitted ordinary LMX call and typed return to C; owner/context/thread contract must be proved; Message occurs only when explicitly written by the program",
    "a future-result-only asynchronous action lacks this return contract and fails ordinary callable admission; no implicit awaiting or callback stack suspension",
    "nested declarator unresolved; pointer depth and qualifier levels intentionally unknown; source callback flag does not override outer-declarator ambiguity",
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def corrected_parameter(previous, source, component, shape):
    """Change only this proved storage slot; preserve source typedef evidence."""
    value = deepcopy(previous)
    abi = value["abi"]
    spelling = abi.get("resolved_spelling") or source.get("c_type")
    corrected = adapters.classify_c_type(spelling, component=component,
        parameter=source, callback_shape=shape)
    for key in REPLACED_KEYS:
        abi[key] = deepcopy(corrected[key])
    abi["requirements"] = list(dict.fromkeys(
        [r for r in abi.get("requirements", []) if r not in OLD_CALLBACK_REQUIREMENTS]
        + corrected["requirements"]))
    value["lmx_type"] = abi["lmx_type"]
    direct = shape["slot_kind"] == "direct_callback_value"
    value["semantic_model"] = {"lmx_type": abi["lmx_type"], "converter": abi["conversion"],
        "requirement": "source-proved direct callback; exact native signature, convention, owner and retention remain mandatory" if direct else
                       "source-proved callback storage; exact native function-pointer type, owner, extent, direction and publication policy remain mandatory"}
    value["direction"] = "contract_required"
    extra = ("function-type parameters adjust to one function pointer; the callback retains its admitted synchronous return and owner contract" if direct else
             "callback-bearing is not a scalar callable: retain exact function-pointer storage and its owner through the foreign call")
    if extra not in value["requirements"]:
        value["requirements"].append(extra)
    return value


def migrate(project, check=False):
    project = Path(project).resolve()
    root = project / "docs/core_catalog"
    tracked = [Path(__file__).resolve(), *adapters.INPUT_PATHS]
    fingerprints = {str(p): sha256(p) for p in tracked}
    components, _ = catalog.read_catalog(root)
    rows, pending, outputs, counts = [], [], [], Counter()
    for component in components:
        decoded = [component.decode_entry(eid, row) for eid, row in component.entries.items()]
        callback_entries = {e["id"]: (e, place) for e, place in decoded
                            if e["classification"] == "callback"}
        plan_path = root / "adapter_plans" / (component.ci + ".lmx")
        before = list(adapters._read_component(plan_path))
        if [p["id"] for p in before] != [e["id"] for e, _ in decoded]:
            raise ValueError("Catalogue/plan order differs: " + component.cid)
        after = deepcopy(before)
        changed = []
        for (entry, place), old, new in zip(decoded, before, after):
            shapes = adapters.callback_slot_facts(entry, place, callback_entries, project=project)
            selected = {position: shape for position, shape in shapes.items()
                        if shape["slot_kind"] in {"callback_pointer_cell", "callback_array"}
                        or (shape["slot_kind"] == "direct_callback_value"
                            and (old["parameters"][position]["abi"]["kind"] != "callback"
                                 or old["parameters"][position]["abi"].get("callback_shape", {}).get("slot_kind") == "direct_callback_value"))}
            for position, shape in selected.items():
                original = old["parameters"][position]
                fixed = corrected_parameter(original, entry["parameters"][position], component.cid, shape)
                new["parameters"][position] = fixed
                counts[shape["slot_kind"]] += 1
                rows.append({"id": entry["id"], "symbol": entry["name"], "component": component.cid,
                    "position": position, "c_type": original["c_type"],
                    "source": entry["source"], "slot_kind": shape["slot_kind"],
                    "indirection": shape["indirection"], "target_catalog_id": shape["target_catalog_id"],
                    "lmx_type": fixed["lmx_type"], "abi_family": fixed["abi"]["abi_family"],
                    "direction": fixed["direction"], "native_admission": "NOT_GRANTED"})
                if fixed != original:
                    changed.append((entry["id"], position))
            # Migration must not alter source declarations, return ABI, routes,
            # profile selection, non-selected parameters or unknown typedefs.
            allowed = deepcopy(old)
            for position in selected:
                allowed["parameters"][position] = deepcopy(new["parameters"][position])
            if new != allowed:
                raise ValueError("Unrelated plan fields changed: " + entry["id"])
            errors = adapters.plan_contract_errors(new, entry, place)
            if errors:
                raise ValueError(entry["id"] + ": " + repr(errors))
        if changed:
            pending.extend({"id": eid, "position": position, "component": component.cid}
                           for eid, position in changed)
            outputs.append((component, plan_path, after,
                adapters.encode_component(component, after),
                catalog.binding_text(component) + adapters.typed_facades(after)))
    if any(sha256(Path(path)) != digest for path, digest in fingerprints.items()):
        raise RuntimeError("Migration inputs changed during traversal; rerun after source edits finish")
    if not check:
        for component, plan_path, after, plan_text, binding_text in outputs:
            catalog.write(plan_path, plan_text)
            catalog.write(root / "bindings" / (component.ci + ".lm3"), binding_text)
            if list(adapters._read_component(plan_path)) != after:
                raise ValueError("Migration roundtrip differs: " + component.cid)
    report = {"status": "CALLBACK_SLOTS_PENDING" if check and pending else "CALLBACK_SLOTS_PASS",
        "mode": "CHECK" if check else "MIGRATE", "counts": dict(counts), "slots": rows,
        "slots_by_component": dict(Counter(row["component"] for row in rows)),
        "changed_parameters": len(pending), "changed_components": len(outputs),
        "pending": pending if check else [],
        "preserved": ["canonical catalogue and IDs", "source declarations and flags", "return ABI",
                      "unaffected parameters", "typedef provenance and native-header facts",
                      "availability, routes and admission profiles"],
        "inputs_sha256": {Path(path).relative_to(root).as_posix(): digest
                           for path, digest in fingerprints.items()},
        "parser": "NOT_RUN", "translator": "NOT_RUN", "lmx_runtime": "NOT_RUN"}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    report = migrate(args.project, args.check)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in
        ("status", "mode", "counts", "changed_parameters", "changed_components", "lmx_runtime")}, ensure_ascii=False))
    raise SystemExit(report["status"] != "CALLBACK_SLOTS_PASS")


if __name__ == "__main__":
    main()

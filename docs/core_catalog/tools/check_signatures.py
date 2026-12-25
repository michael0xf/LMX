#!/usr/bin/env python3
"""Cross-check named-contract source DATA against the retained catalogue.

Reads the restricted generated tables directly from LMX, checks references and
unpacks shared source evidence losslessly. This is not P0, a semantic analyser,
an ABI verifier or execution of the described methods. Full byte reproduction
is the separate build_signatures.py --verify gate.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re

import build_c_catalog as catalog
import build_adapter_drafts as adapters
import signature_callbacks as callbacks
import build_signatures as generator
from lmx_declarations import inspection_line
import package_notation
from package_notation import package_path, source_path


ENTRY_COLUMNS = ("symbol", "classification", "facade", "native", "callback",
                 "alias", "contractStatus", "availability", "plan", "callbackFrame")
SLOT_COLUMNS = ("entry", "position", "symbol", "targetSignature", "builder",
                "status", "evidence", "frameSignature")
FUNCTION_KINDS = {"function", "static_inline", "static_header_function", "generated_function", "platform_function"}
SHARED_KEYS = {"calling_convention_ref", "macro_evidence_ref", "declaration_macro_evidence_ref"}
SOURCE_CASES = {
    "acoustic:jansson": {"json_malloc_t", "json_free_t", "json_get_alloc_funcs", "json_set_alloc_funcs"},
    "base:sqlite3": {"sqlite3_exec", "sqlite3_bind_blob", "zSymbol"},
    "bundles_extra:gb": {"GB_ALLOCATOR_PROC", "gb_char_cmp", "gb_thread_init"},
    "nnabla_c_runtime:nnabla_c_runtime": {"exec_func", "rt_malloc_func", "free_local_context_func"},
    "platform_extra:sdl3": {"SDL_EventFilter", "PFNGLBEGINQUERYPROC", "SDL_KernelMemoryBarrierFunc"},
    "xlsxio:expat": {"XML_StartElementHandler"},
    "scientific_formats:libxml2": {"xmlMallocFunc", "errorSAXFunc"},
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def unpack(value):
    """Reject duplicate packed dictionary keys before the ordinary decoder."""
    if not isinstance(value, tuple) or not value:
        raise ValueError("Malformed packed source evidence")
    if value[0] == "d":
        if len(value) != 2:
            raise ValueError("Malformed packed dictionary")
        result = {}
        for key, child in value[1]:
            if not isinstance(key, str) or key in result:
                raise ValueError("Duplicate/non-text packed dictionary key")
            result[key] = unpack(child)
        return result
    if value[0] == "l":
        if len(value) != 2:
            raise ValueError("Malformed packed list")
        return [unpack(child) for child in value[1]]
    return catalog.unpack(value)


def read_source(path, ci):
    result = {"entries": {}, "slots": {}, "evidence": {}, "shared": {}, "signatures": {}, "shapes": {}, "columns": {}}
    root = section = ""
    prefixes = {"index": "C99SignatureIndex_" + ci, "evidence": "C99SignatureEvidence_" + ci,
                "shared": "C99SignatureShared_" + ci, "data": "C99SignatureData_" + ci,
                "signatures": "C99Signatures_" + ci}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = inspection_line(line)
        head = re.fullmatch(r"([A-Za-z_]\w*):", line)
        if head:
            root, section = head[1], ""
            continue
        sub = re.fullmatch(r"    ([A-Za-z_]\w*):(?: \(\))?", line)
        if sub:
            section = sub[1]
            if root == prefixes["data"]:
                key = root + "\\" + section
                if key in result["shapes"]:
                    raise ValueError("Duplicate signature DATA: " + key)
                result["shapes"][key] = {"parameters": [], "return": None}
            continue
        named = re.fullmatch(r"( *)([A-Za-z_]\w*) :: (.+)", line)
        if named:
            indent = len(named[1])
            key = named[2] if indent == 0 else root + "\\" + section + "\\" + named[2]
            if indent not in (0, 8) or key in result["signatures"]:
                raise ValueError("Unexpected/duplicate generated :: declaration")
            result["signatures"][key] = named[3]
            continue
        if root == prefixes["data"] and section:
            returned = re.fullmatch(r"        return: (.+)", line)
            formal = re.fullmatch(r"        (.+): ([A-Za-z_]\w*(?: [A-Za-z_]\w*)*)", line)
            shape = result["shapes"][root + "\\" + section]
            if returned:
                if shape["return"] is not None:
                    raise ValueError("Duplicate signature result declaration")
                shape["return"] = returned[1]
            elif formal:
                shape["parameters"].extend((name, formal[1]) for name in formal[2].split())
        row = re.fullmatch(r"( *)@: ([A-Za-z_]\w*) (?:\:= )?(.+)", line)
        if not row:
            continue
        indent, key, encoded = len(row[1]), row[2], row[3]
        table = None
        if root == prefixes["index"] and indent == 8:
            table = {"Columns": "columns", "Entries": "entries", "CallbackSlots": "slots"}.get(section)
        elif root == prefixes["evidence"] and indent == 4:
            table = "evidence"
        elif root == prefixes["shared"] and indent == 4:
            table = "shared"
        if table:
            if key in result[table]:
                raise ValueError("Duplicate " + table + " row: " + key)
            value = catalog.NativeReader(encoded).read()
            result[table][key] = unpack(value) if table in {"evidence", "shared"} else value
    if result["columns"] != {"Entries": ENTRY_COLUMNS, "CallbackSlots": SLOT_COLUMNS}:
        raise ValueError("Generated index column contract differs: " + ci)
    return result


def expanded_evidence(data, ci):
    prefix = "C99SignatureShared_" + ci + "\\"
    used, references = set(), 0

    def expand(value, chain=()):
        nonlocal references
        if isinstance(value, list):
            return [expand(child, chain) for child in value]
        if not isinstance(value, dict):
            return value
        result = {}
        for key, child in value.items():
            if key in SHARED_KEYS:
                if not isinstance(child, str) or not child.startswith(prefix):
                    raise ValueError("Cross-component/malformed shared evidence reference")
                uid = child[len(prefix):]
                if uid not in data["shared"] or uid in chain:
                    raise ValueError("Missing/cyclic shared evidence reference: " + uid)
                actual_key = key[:-4]
                if actual_key in value or actual_key in result:
                    raise ValueError("Both inline and referenced source evidence")
                used.add(uid)
                references += 1
                result[actual_key] = expand(data["shared"][uid], chain + (uid,))
            else:
                result[key] = expand(child, chain)
        return result

    for key, value in data["shared"].items():
        expected = "e_" + sha(catalog.frozen(value).encode())[:20]
        if key != expected:
            raise ValueError("Shared evidence digest differs: " + key)
    result = {key: expand(value) for key, value in data["evidence"].items()}
    if used != set(data["shared"]):
        raise ValueError("Unreferenced shared evidence rows")
    return result, references


def simple_definitions(text):
    """Layout inventory of known simple heads, not LMX name resolution."""
    stack, definitions, signatures = [], set(), {}
    for line in text.splitlines():
        if not line.strip():
            stack = []
            continue
        if line.lstrip().startswith("#"):
            continue
        m = re.fullmatch(r"( *)([A-Za-z_]\w*)\s*(::|:)(.*)", line)
        if not m:
            continue
        indent, name, delimiter, tail = len(m[1]), m[2], m[3], m[4].strip()
        while stack and stack[-1][0] >= indent:
            stack.pop()
        path = "\\".join([item[1] for item in stack] + [name])
        definitions.add(path)
        if delimiter == "::":
            signatures[path] = tail
        else:
            stack.append((indent, name))
    return definitions, signatures


def expected_shape(parameters, returned):
    return {"parameters": [(p["lmx_name"], "@BridgeAbi\\NativeValue" if p["lmx_type"] == "void" else p["lmx_type"])
                           for p in parameters],
            "return": None if returned["lmx_type"] == "void" else returned["lmx_type"]}


def run(root, project):
    root, project = Path(root).resolve(), Path(project).resolve()
    errors, counts, inputs, source_cache, definition_cache = [], Counter(), {}, {}, {}

    def check(condition, context):
        counts["assertions"] += 1
        if not condition:
            counts["failed_assertions"] += 1
            if len(errors) < 100:
                errors.append(context)

    def read(path):
        if path in source_cache:
            return source_cache[path]
        blob = path.read_bytes()
        inputs[path.relative_to(root).as_posix()] = sha(blob)
        source_cache[path] = blob.decode("utf-8")
        return source_cache[path]

    all_definitions, generated_signatures = set(), {}
    components, _ = catalog.read_catalog(root)
    binding_index = adapters.binding_index(root)
    inputs["bindings/index.json.gz"] = sha((root / "bindings/index.json.gz").read_bytes())
    for component in components:
        ci = component.ci
        source = root / "signatures/components" / (ci + ".lmx")
        try:
            text = read(source)
            data = read_source(source, ci)
            facts, references = expanded_evidence(data, ci)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            check(False, ci + ": metadata reader: " + str(exc))
            continue
        counts.update(components=1, entries=len(data["entries"]), callback_slots=len(data["slots"]),
                      shared_records=len(data["shared"]), shared_references=references,
                      signature_data=len(data["shapes"]), named_signatures=len(data["signatures"]))
        definitions, _ = simple_definitions(text)
        all_definitions.update(definitions)
        generated_signatures.update(data["signatures"])
        plans = {p["id"]: p for p in adapters._read_component(root / "bindings/source/plans" / (ci + ".lmx"))}
        binding_definitions = set()
        for relative in sorted({binding_index["entries"][p["id"]]["adapter_file"]
                                for p in plans.values() if p["id"] in binding_index["entries"]}):
            binding_file = root / relative
            if binding_file not in definition_cache:
                definition_cache[binding_file] = {
                    binding_file.stem + "\\" + field
                    for field in simple_definitions(read(binding_file))[0]}
            binding_definitions.update(definition_cache[binding_file])
        all_definitions.update(binding_definitions)
        wrapper = root / "signature_adapters" / (ci + ".lm2")
        builder_definitions = set()
        if wrapper.is_file():
            builder_text = read(wrapper)
            builder_definitions, builder_signatures = simple_definitions(builder_text)
            # Published evidence rows are direct named fields.
            evidence_rows = data["evidence"]
            paths = set()
            for key in evidence_rows:
                paths.add("\\".join(("C99SignatureEvidence_" + ci, key)))
            targets = re.findall(r"sourceContract := ([^,]+),", builder_text)
            check(len(targets) == builder_text.count("sourceId := "),
                  ci + ": missing callback evidence argument")
            for target in targets:
                check(target in paths, ci + ": missing callback evidence field: " + target)
                counts["callback_evidence_paths"] += 1
            all_definitions.update(builder_definitions)
            counts["named_signatures"] += len(builder_signatures)
            for name, rhs in builder_signatures.items():
                check(rhs in builder_definitions, ci + ": missing builder DATA: " + name)
        read(root / "bindings/source/catalog" / (ci + ".lmx"))
        read(root / "bindings/source/plans" / (ci + ".lmx"))
        decoded = {eid: component.decode_entry(eid, raw) for eid, raw in component.entries.items()}
        check(set(data["entries"]) == set(decoded) == set(plans), ci + ": entry identities differ")
        row_maps = {eid: dict(zip(ENTRY_COLUMNS, row)) for eid, row in data["entries"].items()}
        native_owners = {row[key]: eid for eid, row in row_maps.items() for key in ("native", "callback") if row[key]}
        names = defaultdict(list)
        for eid, (entry, _) in decoded.items():
            names[entry["name"]].append(eid)
        for eid, (entry, placement) in decoded.items():
            row, plan = row_maps[eid], plans[eid]
            check(len(data["entries"][eid]) == len(ENTRY_COLUMNS), eid + ": index row arity")
            check((row["symbol"], row["classification"], row["availability"]) ==
                  (entry["name"], entry["classification"], entry.get("availability", "")), eid + ": source identity/status drift")
            check(row["plan"] == "C99AdapterPlans_" + ci + "\\Entries\\" + eid, eid + ": wrong plan reference")
            direct_binding = binding_index["entries"].get(eid)
            source_only = binding_index.get("unavailable", {}).get(eid)
            check(bool(row["facade"]) == (direct_binding is not None), eid + ": facade changed direct binding availability")
            check(bool(plan["callable"]) == catalog.is_callable(entry) == (direct_binding is not None or source_only is not None),
                  eid + ": source candidate coverage differs")
            if row["facade"]:
                parent = direct_binding["data_path"]
                check(data["signatures"].get(row["facade"]) == package_path(parent) and parent in binding_definitions,
                      eid + ": facade does not reference its actual binding DATA")
                check(binding_index["entries"][eid]["data_path"] == parent,
                      eid + ": signature source differs from grouped binding index")
            empty = bool(re.search(r"\b" + re.escape(entry["name"]) + r"\s*\(\s*\)", entry.get("signature", "")))
            varargs = any(p.get("variadic") for p in entry.get("parameters", ()))
            native_expected = direct_binding is not None or (entry["classification"] in FUNCTION_KINDS and not empty and not varargs
                and not entry.get("unresolved") and entry.get("variant_count", 1) == 1 and bool(entry.get("return_type")))
            check(bool(row["native"]) == native_expected, eid + ": native signature bypassed finite source contract")
            if row["native"]:
                shape_path = data["signatures"].get(row["native"])
                if direct_binding is not None:
                    check(shape_path == package_path(direct_binding["data_path"]) and source_path(shape_path) in binding_definitions,
                          eid + ": native signature differs from actual native DATA")
                else:
                    check(data["shapes"].get(shape_path) == expected_shape(plan["parameters"], plan["return"]), eid + ": source signature types/order differ")
            if empty and plan["callable"]:
                counts["unspecified_source_declarations"] += 1
                check(not row["facade"] and not row["native"], eid + ": C99 f() became a zero-argument native prototype")
            if varargs and entry["classification"] in FUNCTION_KINDS:
                counts["variadic_native_declarations"] += 1
                check(not row["native"], eid + ": C varargs lost finite-specialization boundary")
            if component.cid == "nnabla_c_runtime:nnabla_c_runtime" and entry.get("ffi_disposition") == "unimplemented_declaration_contract":
                counts["nnabla_stubs"] += 1
                check(bool(row["native"]) and not row["facade"] and not plan["callable"], eid + ": NNabla stub admission changed")
            if row["callback"]:
                fact = facts.get(eid, {})
                check(fact.get("status") == "COMPLETE", eid + ": concrete callback shape without complete source contract")
                expected = expected_shape(fact.get("parameters", []), fact.get("return", {"lmx_type": "void"}))
                check(data["shapes"].get(data["signatures"].get(row["callback"])) == expected, eid + ": callback LMX shape differs from evidence")
            if row["alias"]:
                counts["alias_contracts"] += 1
                seen, current = set(), eid
                while current not in seen and decoded[current][0]["classification"] == "alias":
                    seen.add(current)
                    targets = names.get(decoded[current][0].get("alias_of"), [])
                    if len(targets) != 1:
                        current = None
                        break
                    current = targets[0]
                target = data["signatures"].get(row["alias"])
                check(current is not None and current not in seen and native_owners.get(target) == current,
                      eid + ": alias has no unique existing source contract")
        for key, values in data["slots"].items():
            check(len(values) == len(SLOT_COLUMNS), key + ": callback-slot row arity")
            row = dict(zip(SLOT_COLUMNS, values))
            fact = facts.get(key, {})
            check(row["entry"] in decoded and isinstance(row["position"], int)
                  and 0 <= row["position"] < len(decoded[row["entry"]][0]["parameters"]), key + ": slot identity/position invalid")
            check(row["evidence"] == "C99SignatureEvidence_" + ci + "\\" + key and bool(fact), key + ": slot evidence missing")
            if fact.get("slot_kind") in {"callback_pointer_cell", "callback_array", "not_callback"}:
                counts["slots_without_scalar_builder"] += 1
                check(not row["builder"] and not row["targetSignature"] and not row["frameSignature"], key + ": indirect/non-callback slot acquired scalar builder")
            if row["builder"]:
                check(row["builder"] in builder_definitions, key + ": builder reference missing")
                check(bool(row["targetSignature"] or row["frameSignature"]), key + ": builder lacks a target contract")
            for field in ("targetSignature", "frameSignature"):
                if row[field]:
                    check(row[field] in data["signatures"], key + ": target contract reference missing")
            for target in fact.get("targets", []):
                if "evidence" in target:
                    check(target["evidence"] == "C99SignatureEvidence_" + ci + "\\" + target.get("target_id", "")
                          and target.get("target_id") in facts, key + ": callback typedef evidence reference missing")

        # Independently re-extract a bounded set spanning pointer cells,
        # unnamed parameters, declaration macros, SDK conventions, attributes,
        # composed callback returns and unsupported C99()/variadic contracts.
        if component.cid in SOURCE_CASES:
            aliases = adapters.scalar_aliases(component, project)
            callback_entries = {eid: entry for eid, (entry, _) in decoded.items() if entry["classification"] == "callback"}
            for eid, (entry, placement) in decoded.items():
                if entry["name"] not in SOURCE_CASES[component.cid]:
                    continue
                if entry["classification"] == "callback":
                    description = callbacks.callback_contract(entry, placement, aliases, project, plans[eid])
                    expected = generator.evidence(description, ci, eid)
                    check(facts.get(eid) == expected, eid + ": shared callback evidence does not roundtrip to source descriptor")
                    counts["source_callback_roundtrips"] += 1
                for description in callbacks.callback_slots(entry, placement, callback_entries, aliases, project):
                    key = eid + "_arg" + str(description["position"])
                    expected = generator.evidence(description, ci, eid, inline=True, callback_ids=callback_entries)
                    check(facts.get(key) == expected, key + ": shared slot evidence does not roundtrip to source descriptor")
                    counts["source_slot_roundtrips"] += 1

    # Resolve only explicitly written simple DATA paths in the handwritten
    # examples. This inventory does not attempt full lexical/runtime lookup.
    profiles = read(root / "matrix/backend_profiles.lmx")
    declared_profiles = set()
    for name, ci, eid in re.findall(
            r"^    (\w+):\n(?:        #[^\n]*\n)*        call :@MatrixNativeCallAPI\n"
            r"        catalog :@ @C99Catalog_(\w+)\n"
            r"        entry :@ C99Catalog_\2\\Entries\\(capi_\w+)$",
            profiles, re.M):
        source = read(root / "bindings/source/catalog" / (ci + ".lmx"))
        entries = re.findall(r"^        (capi_\w+) :@ ", source.split("    Entries:\n", 1)[-1], re.M)
        check(eid in entries, name + ": profile points outside its catalogue entry")
        declared_profiles.add(name)
        counts["matrix_entry_paths"] += 1
    check(counts["matrix_entry_paths"] == profiles.count("call :@MatrixNativeCallAPI") > 0,
          "Matrix profile is missing a catalogue path")
    methods = read(root / "matrix/calls.lm2")
    for name in re.findall(r"MatrixBackendProfiles\\(\w+)\\call\(", methods):
        check(name in declared_profiles, name + ": reference to missing matrix profile")
        counts["matrix_call_paths"] += 1
    check(counts["matrix_call_paths"] == methods.count("return: MatrixBackendProfiles\\") > 0,
          "Incomplete path to a matrix profile's managed call")
    manual_signatures = {}
    for directory in ("bridge", "types", "matrix", "sqlite_catalog/src"):
        for path in sorted(p for p in (root / directory).iterdir() if p.suffix in {".lmx", ".lm2"}):
            definitions, _ = simple_definitions(read(path))
            all_definitions.update(definitions)
    for path in sorted((root / "signatures").glob("*.lmx")):
        definitions, signatures = simple_definitions(read(path))
        all_definitions.update(definitions)
        manual_signatures.update(signatures)
    for name, rhs in manual_signatures.items():
        rhs = source_path(rhs)
        if re.fullmatch(r"[A-Za-z_]\w*(?:\\[A-Za-z_]\w*)*", rhs):
            check(rhs in all_definitions, name + ": handwritten DATA reference missing: " + rhs)
            counts["handwritten_signature_references"] += 1
    for name, rhs in generated_signatures.items():
        rhs = source_path(rhs)
        check(bool(re.fullmatch(r"[A-Za-z_]\w*(?:\\[A-Za-z_]\w*)*", rhs)) and rhs in all_definitions,
              name + ": generated signature DATA reference missing: " + rhs)
        counts["generated_signature_references"] += 1
    for path in sorted((root / "signatures/examples").glob("*.lm2")):
        text = read(path)
        # Check membership in the actual file. The declared Structure may
        # have an unrelated name, and an identical field in another file
        # must not accidentally satisfy this reference.
        included = {}
        for target in re.findall(r'^\s*include:\s*"([^"]+\.lmx)"', text, re.M):
            component = (path.parent / target).resolve()
            if component in source_cache:
                included[component.stem] = simple_definitions(read(component))[0]
        for name, ref in re.findall(r"@(?:(\w+)\.)?(C99Signatures_\w+(?:\\\w+)+)", text):
            check(ref in included.get(name, ()), path.name + ": missing file field " + name + "." + ref)
        for ref in set(re.findall(r"\bC99(?:Signatures|CallbackAdapter|CallbackFrameAdapter|HandwrittenSignatures|MatrixSignatures)[A-Za-z_0-9]*(?:\\[A-Za-z_]\w*)+", text)):
            check(ref in all_definitions, path.name + ": example reference missing: " + ref)
            counts["example_references"] += 1
    check(counts["nnabla_stubs"] == 495, "NNabla contract coverage differs from its 495 retained stubs")
    check(counts["unspecified_source_declarations"] == 42,
          "C99 unspecified-prototype source count differs from the retained census")
    for path in (Path(__file__).resolve(), Path(callbacks.__file__).resolve(), Path(generator.__file__).resolve(),
                 Path(package_notation.__file__).resolve(),
                 Path(adapters.__file__).resolve(), Path(catalog.__file__).resolve(),
                 Path(callbacks.census.__file__).resolve(), root / "types/c_abi_types.py"):
        inputs[path.relative_to(root).as_posix()] = sha(path.read_bytes())
    for name, expected in inputs.items():
        check(sha((root / name).read_bytes()) == expected, "Input changed during cross-check: " + name)
    return {"format": "lmx.named-signature-crosscheck.v1", "status": "PASS" if not errors else "FAIL",
            "counts": dict(counts), "inputs": inputs, "errors": errors,
            "parser": "NOT_RUN", "translator": "NOT_RUN", "runtime": "NOT_RUN",
            "native_abi_admission": "NOT_VERIFIED",
            "scope": "Restricted source-DATA reader, reference closure, source admission boundaries and lossless evidence roundtrips; not a language parser or a native ABI test"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, required=True)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    report = run(args.catalog_root, args.project_root)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in ("status", "counts", "errors")}, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

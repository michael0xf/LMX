#!/usr/bin/env python3
"""Add the pinned NNabla C Runtime surface without regenerating older components.

Public source declarations, implementation/stub observations and actual archive
symbols are separate evidence. Only implemented selected symbols get LMX call
bodies. The encoder and typed facade generator are shared with the base catalog.
This is metadata validation; it does not execute the LMX runtime.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import copy
import gzip
import hashlib
import json
from pathlib import Path
import re

import build_c_catalog as catalog
import build_adapter_drafts as adapters
import extract_inventory as extractor
from check_lmx_sources import check

CID = "nnabla_c_runtime:nnabla_c_runtime"
CI = catalog.ident(CID)
REPORT = "validation/nnabla_catalog_20261130.json"
SYMBOL_REPORT = "validation/nnabla_selected_symbols_20261130.json"
PREFIX = "third_party/lmx_c99_compact/"
CALLABLE_KINDS = {"function", "static_inline", "static_header_function"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def native_spelling(value, types):
    return re.sub(r"\b[A-Za-z_]\w*\b", lambda m: types.get(m[0], m[0]), value or "")


def extract(project, info, profile):
    native = set(profile["defined_symbols"])
    disabled = set(info.get("declared_unimplemented", []))
    names = info.get("abi_symbol_map", {})
    header_map = info.get("canonical_header_map", {})
    grouped, coverage = {}, []
    headers = sorted({p for pattern in info["public_headers"] for p in (project / PREFIX).glob(pattern) if p.is_file()})
    if not headers:
        raise ValueError("No selected public headers")
    for path in headers:
        rel = path.relative_to(project).as_posix()
        raw = path.read_text()
        conditions = extractor.conditions_by_line(raw)
        declarations = extractor.declarations(raw)
        coverage.append({"component": CID, "path": rel, "targets": info["targets"],
            "sha256": digest(path), "bytes": path.stat().st_size,
            "raw_declarations": len(declarations), "function_macros": len(list(extractor.macro_records(raw)))})
        # Config and record macros are retained through the exact header coverage;
        # they are not invented addressable native functions.
        for declaration in declarations:
            e = copy.deepcopy(declaration)
            line = raw.count("\n", 0, e.pop("offset")) + 1
            kind = e.pop("kind")
            key = ("callable" if kind in CALLABLE_KINDS else kind, e["name"])
            if kind == "callback":
                key += (rel,)
            symbol = names.get(e["name"], e["name"])
            implemented = kind in CALLABLE_KINDS and e["name"] not in disabled and symbol in native
            if kind == "callback":
                availability, disposition = "callback_contract", "callback_contract_and_actor_trampoline"
                note = "Synchronous C function-pointer contract; an asynchronous Message cannot supply its immediate return value."
            elif e["name"] in disabled:
                availability, disposition = "not_built_nnabla_implemented_profile", "unimplemented_declaration_contract"
                note = "Upstream exports an explicit unimplemented stub. Retain its declaration but do not publish an LMX call gate."
            elif implemented:
                availability, disposition = "selected_cpu_symbol_observed", "typed_L2_shim_then_L3_wrapper"
                note = "Implemented entry matched the selected native archive. This does not prove every operation or LMX lowering."
            else:
                availability, disposition = "outside_selected_nnabla_cpu_profile", "outside_selected_profile"
                note = "No implemented selected native entry; declaration remains metadata only."
            source_relative = rel.removeprefix(PREFIX)
            canonical = header_map.get(source_relative, extractor.canonical_header(source_relative))
            e.update(component=CID, classification=kind,
                source={"path": rel, "line": line}, conditions=list(conditions.get(line, [])),
                targets=info["targets"], canonical_header=canonical,
                extraction="balanced_declarator_scan_with_implementation_and_archive_intersection",
                availability=availability, ffi_disposition=disposition, notes=[note], unresolved=False,
                abi_symbol=symbol if kind in CALLABLE_KINDS else "",
                publish_candidate=implemented, pub_candidate=implemented,
                return_type_original=e.get("return_type"))
            if e.get("return_type"):
                e["return_type"] = extractor.clean_return_type(e["return_type"])
            if symbol != e["name"] and kind in CALLABLE_KINDS:
                e["notes"].append("Selected ABI namespace: " + e["name"] + " -> " + symbol + ".")
            if not e.get("parameters") and re.search(r"\(\s*\)$", e["signature"]):
                e["unresolved"] = True
                e["notes"].append("C99 f() does not prove a zero-argument ABI; a complete selected prototype must be established before admission.")
            for parameter in e.get("parameters", []):
                c_type = parameter.get("c_type", "")
                if re.search(r"\brt_context_pointer\b", c_type):
                    parameter.update(semantic_role="native_resource_output" if e["name"] == "rt_allocate_context" else "native_resource_id",
                        resource_kind="runtime_context", resource_backend=CID)
                elif re.search(r"\bnn_network_t\s*\*", c_type):
                    parameter.update(semantic_role="native_resource_id", resource_kind="retained_validated_nnb_model", resource_backend=CID)
                elif re.search(r"\brt_function_t\s*\*", c_type):
                    parameter.update(semantic_role="native_resource_id", resource_kind="validated_function_context", resource_backend=CID)
            if e["name"] == "lmx_nnabla_validate_nnb":
                e["native_contract"] = "No ownership transfer or allocation. Validate native NNB container layout, offsets, record/storage/index bounds and supported implementation; operator-specific shape/parameter validity still belongs to the model producer. This is not an untrusted-file sandbox."
            elif e["name"] == "lmx_nnabla_initialize_nnb":
                e["native_contract"] = "Retain the aligned writable native-ABI NNB image unchanged until context free. Container validation precedes initialization; on initialization failure the caller still owns the allocated context and must free it. Exact operator shape/parameter constraints remain required."
            elif e["name"].startswith("rt_set_"):
                e["native_contract"] = "Install a matched synchronous allocator pair before creating contexts; process-global hooks must outlive all allocations. Changing the pair while allocations exist is forbidden by the LMX owner service."
            elif e["name"] == "rt_initialize_context":
                e["native_contract"] = "Retain validated aligned NNB bytes with this context; bounds and supported implementations must be checked before native initialization. Failed initialization is not an initialized context."
            elif e["name"] == "rt_free_context":
                e["native_contract"] = "Consume the live owner-bound context and invalidate all borrowed tensor/variable views; never free model bytes before context teardown."
            elif e["name"].startswith(("rt_input_", "rt_output_")):
                e["native_contract"] = "Validate I/O index and shape index against the initialized context; check signed size/product overflow. Returned native pointers are borrowed and tied to the context/model lifetime."
            elif e["name"] == "rt_add_callback":
                e["native_contract"] = "The retained callback allocates a function context synchronously and returns a native status now; no asynchronous Message may supply this return. Keep its code/context alive until runtime teardown."
            elif e["name"].startswith(("allocate_", "free_", "exec_")):
                e["native_contract"] = "Use the matching operator-specific function context, parameter record and complete tensor descriptors. Validate dtype, rank, dimensions, counts and buffer extents before the operation."
            if e.get("native_contract"):
                e["notes"].append(e["native_contract"])
            variant = {k: copy.deepcopy(e.get(k)) for k in ("signature", "return_type", "parameters", "source", "conditions", "extraction", "availability", "unresolved", "notes", "body", "classification", "canonical_header", "targets")}
            if key in grouped:
                if variant not in grouped[key]["declarations"]:
                    grouped[key]["declarations"].append(variant)
            else:
                grouped[key] = dict(e, declarations=[variant])
    entries = []
    for key, e in grouped.items():
        identity = CID + "|" + "|".join(key)
        e["id"] = "capi_" + hashlib.sha256(identity.encode()).hexdigest()[:16]
        e["variant_count"] = len(e["declarations"])
        e["symbol_kinds"] = sorted({v["classification"] for v in e["declarations"]})
        entries.append(e)
    entries.sort(key=lambda e: (e["classification"], e["name"], e["id"]))
    return entries, coverage


def update_schema(root, models, new_headers, manifest_hash):
    file = root / "bindings/source/catalog/schema.lmx"
    before = catalog.metadata_inspection_text(file.read_text()).split("\nC99SourceCoverage:\n", 1)[0]
    before = re.sub(r'^    \[\]char: sourceManifestSha256 .*$',
                    "    []char: sourceManifestSha256 " + catalog.q(manifest_hash), before, flags=re.M)
    before = before.split("    Models:\n", 1)[0]
    if "[]char: incrementalImport " not in before:
        before += ('    []char: inventoryScope "inventorySha256 identifies the base import; the incremental receipt fingerprints added source inputs"\n'
                   '    []char: incrementalImport "' + REPORT + '"\n')
    before += "    Models:\n" + "\n".join("        @: m" + str(i) + " " + catalog.native(row)
                                            for i, row in enumerate(models.rows)) + "\n"
    coverage = [h for h in catalog.read_source_coverage(root) if h["component"] != CID] + new_headers
    catalog.write(file, catalog.metadata_text(before) + catalog.source_coverage_text({"source_root": PREFIX.rstrip("/"), "header_coverage": coverage}))


def update_package_plan(root):
    file = root / "package_plan.lmx"
    text = catalog.metadata_inspection_text(file.read_text())
    if 'component "' + CID + '"' not in text:
        item = ('        ' + CI + ':\n'
                '            []char: component "' + CID + '"\n'
                '            []char: package "ml\\\\nnabla"\n'
                '            []char: primaryModel "Tensor"\n'
                '            []char: publication "proposal_only"\n')
        if "    Rules:\n" not in text:
            raise ValueError("Missing package plan boundary")
        catalog.write(file, catalog.metadata_text(text.replace("    Rules:\n", item + "    Rules:\n", 1)))


def projections(root, components, new_alias_count):
    entries, placements, line_numbers = [], {}, {}
    for c in components:
        for eid, row in c.entries.items():
            e, p = c.decode_entry(eid, row)
            entries.append(e); placements[eid] = p
        for number, line in enumerate((root / "bindings/source/catalog" / (c.ci + ".lmx")).read_text().splitlines(), 1):
            m = re.match(r"        @: (capi_[A-Za-z0-9_]+) ", catalog.metadata_inspection_text(line))
            if m: line_numbers[m[1]] = number
    names, collisions = catalog.publication_names(entries, placements)
    index = {"schema_version": 2, "columns": ["id", "symbol", "component", "package", "status", "catalogLine", "publicationPath"],
        "rows": [[e["id"], e["name"], e["component"], placements[e["id"]]["package"], catalog.status_of(e), line_numbers[e["id"]], names.get(e["id"], "")] for e in entries]}
    (root / "catalog_index.json.gz").write_bytes(gzip.compress(json.dumps(index, ensure_ascii=False, separators=(",", ":")).encode(), compresslevel=9, mtime=0))
    catalog.write(root / "catalog_index.json", json.dumps({"schema_version": 2, "projection": "catalog_index.json.gz", "primary": "bindings/source/catalog/*.lmx", "entries": len(entries), "reader": "tools/build_c_catalog.py --catalog-root . --export-json FILE"}, indent=2) + "\n")
    groups = defaultdict(list)
    packages = defaultdict(lambda: {"entries": 0, "callables": 0})
    for e in entries:
        groups[e["component"]].append(e)
        p = packages[placements[e["id"]]["package"]]
        p["entries"] += 1; p["callables"] += int(catalog.is_callable(e))
    component_rows = [{"component": c.cid, "entries": len(groups[c.cid]),
        "callables": sum(catalog.is_callable(e) for e in groups[c.cid]),
        "direct_scalar": sum(catalog.is_callable(e) and catalog.direct_scalar(e) for e in groups[c.cid]),
        "counts": dict(Counter(e["classification"] for e in groups[c.cid])), "catalog": "bindings/source/catalog/" + c.ci + ".lmx",
        "packages": sorted({placements[e["id"]]["package"] for e in groups[c.cid]})} for c in components]
    file = root / "catalog_summary.json"; summary = json.loads(file.read_text())
    summary.update(components=component_rows, entries=len(entries), callable_candidates=sum(catalog.is_callable(e) for e in entries),
        direct_scalar_prototypes=sum(catalog.is_callable(e) and catalog.direct_scalar(e) for e in entries),
        classification_counts=dict(Counter(e["classification"] for e in entries)), package_counts=dict(sorted(packages.items())), collisions=collisions,
        metadata_roundtrip="BASE_RETAINED_INCREMENTAL_NNABLA_ROUNDTRIP_PASS", incremental_import=REPORT,
        incremental_consistency_report="validation/adapter_consistency_nnabla_20261130.json",
        header_surfaces=len(catalog.read_source_coverage(root)), lmx_runtime="NOT_RUN")
    previous = summary.get("whole_collection_link")
    if isinstance(previous, dict) and previous.get("status") == "PASS":
        summary["previous_snapshot_whole_collection_link"] = previous
    summary["whole_collection_link"] = {"status": "NOT_RUN", "scope": "Current 181-component collection; historical 180-component reports are retained as previous evidence."}
    counts = Counter()
    for p in adapters.iterate_adapter_plans(root):
        counts.update(entries=1, callable=int(p["callable"]), typed_facades=int(p["adapter_mode"] == "typed_prepared_gate"), parameter_declarations=len(p["parameters"]))
    old = summary.get("typed_adapter_drafts", {})
    base_alias_count = old.get("base_source_scalar_aliases", old.get("source_scalar_aliases", 0))
    summary["typed_adapter_drafts"] = {**old, "report": REPORT, "base_report": old.get("base_report", old.get("report", "")),
        "base_source_scalar_aliases": base_alias_count, "incremental_source_scalar_aliases": new_alias_count,
        "source_scalar_aliases": base_alias_count + new_alias_count, **dict(counts)}
    summary["binding_source_revision"] = {"mode": "incremental-nnabla", "report": REPORT, "previous_components": "PRESERVED_BYTE_FOR_BYTE", "runtime": "NOT_RUN"}
    summary["generated_bytes"] = {name: sum(p.stat().st_size for p in (root / name).rglob("*") if p.is_file()) for name in ("bindings/source/catalog", "bindings", "reference", "c_shims", "bindings/source/plans")}
    summary["generated_bytes"]["catalog_index.json.gz"] = (root / "catalog_index.json.gz").stat().st_size
    catalog.write(file, json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    pub = root / "publication.lmx"; preamble = pub.read_text().split("    Exceptions:\n", 1)[0]
    rows = ["        @: " + r["id"] + " " + catalog.native((r["id"], r["publicationPath"])) for name in sorted(collisions) for r in collisions[name]]
    catalog.write(pub, preamble + "    Exceptions:\n" + "\n".join(rows) + "\n")
    md = ["# Пакеты C API", "", "Первичный план: [package_plan.lmx](package_plan.lmx). Все объявления и варианты сохранены в LMX.", "",
          "| Пакет | Кандидаты функций | Все записи |", "|---|---:|---:|"]
    md += [f"| `{p}` | {v['callables']} | {v['entries']} |" for p, v in sorted(packages.items())]
    md += ["", "## Компоненты", "", "| Компонент | Кандидаты | Записи |", "|---|---:|---:|"]
    md += [f"| [{r['component']}](reference/{catalog.ident(r['component'])}.md) | {r['callables']} | {r['entries']} |" for r in component_rows]
    md += ["", "Коллизии сохраняют разные backend API. [План публикации](publication.lmx) не регистрирует методы в runtime.", "",
           "NNabla: только реализованные символы выбранного CPU-профиля получают LMX c.* черновики; экспортируемые заглушки остаются метаданными."]
    catalog.write(root / "PACKAGES.ru.md", "\n".join(md) + "\n")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--symbols", type=Path, required=True)
    args = parser.parse_args()
    project = args.project.resolve(); root = project / "docs/core_catalog"
    manifest_file = project / PREFIX / "SOURCES.json"
    info = copy.deepcopy(next(c for c in json.loads(manifest_file.read_text())["components"] if c["id"] == CID))
    profile = json.loads(args.symbols.read_text())
    if profile["commit"] != info["commit"] or not profile.get("defined_symbols"):
        raise ValueError("Missing native symbols or pin mismatch")
    info["targets"] = info.get("cmake_targets", ["LMX::nnabla_c_runtime"])
    info["headers"] = [PREFIX + p.relative_to(project / PREFIX).as_posix() for pattern in info["public_headers"] for p in (project / PREFIX).glob(pattern) if p.is_file()]
    info.update(source_validation="selected_source_and_implementation_archive_intersection", native_symbol_report=SYMBOL_REPORT)
    for relative, expected in profile.get("source_header_sha256", {}).items():
        if digest(project / relative) != expected:
            raise ValueError("Header differs from native profile observation: " + relative)
    if profile.get("api_profile_sha256") and digest(project / PREFIX / info["api_profile"]) != profile["api_profile_sha256"]:
        raise ValueError("Implementation/stub profile differs from native observation")
    entries, coverage = extract(project, info, profile)
    selected = {e["name"] for e in entries if e["publish_candidate"]}
    if selected != set(info["selected_public_symbols"]):
        raise ValueError("Selected manifest names differ from implemented native archive intersection")
    preserved = {p: digest(p) for directory, suffix in (("bindings/source/catalog", ".lmx"), ("bindings", ".lm3"), ("bindings/source/plans", ".lmx")) for p in (root / directory).glob("*" + suffix) if p.stem not in {CI, "schema"}}
    components, models = catalog.read_catalog(root)
    models.lookup = {catalog.frozen(row): index for index, row in enumerate(models.rows)}
    component = catalog.Component(info, models)
    placement = {"component": CID, "package": "ml\\nnabla", "primaryModel": "Tensor", "publication": "proposal_only"}
    for e in entries: component.add_entry(e, placement)
    update_package_plan(root)
    catalog_file = root / "bindings/source/catalog" / (CI + ".lmx")
    catalog.write(catalog_file, component.text())
    update_schema(root, models, coverage, digest(manifest_file))
    reread, _ = catalog.read_catalog(root, CID)
    if [reread[0].decode_entry(eid, row)[0] for eid, row in reread[0].entries.items()] != entries:
        raise ValueError("Source declaration roundtrip failed")
    aliases = adapters.scalar_aliases(component, project)
    types = profile.get("type_map", {})
    plans = []
    for e in entries:
        p = adapters.make_plan(e, placement, aliases)
        for a in p["parameters"] + [p["return"]]:
            a["abi"]["native_spelling"] = native_spelling(a["c_type"], types)
            a["abi"]["native_header"] = e["canonical_header"]
        if e.get("native_contract"):
            p["profile"]["native_contract"] = e["native_contract"]
            p["blockers"].append(e["native_contract"])
        if not p["callable"] and e["classification"] in CALLABLE_KINDS:
            p["status"] = p["profile"]["status"] = "UNAVAILABLE_IN_SELECTED_PROFILE"
        plans.append(p)
    plan_file = root / "bindings/source/plans" / (CI + ".lmx")
    catalog.write(plan_file, adapters.encode_component(component, plans))
    if list(adapters._read_component(plan_file)) != plans: raise ValueError("Typed plan roundtrip failed")
    adapters.generate_bindings_only(root)
    binding_file = root / "bindings/ml.lm2"
    catalog.write(root / SYMBOL_REPORT, json.dumps(profile, ensure_ascii=False, indent=2) + "\n")
    # The hand-maintained component guide contains native-profile and ownership
    # details. Generation updates a small factual receipt instead of replacing it.
    components, _ = catalog.read_catalog(root)
    summary = projections(root, components, len(aliases))
    checks = [check(p) for p in [catalog_file, plan_file, binding_file, root / "types/nnabla_models.lmx"] if p.exists()]
    if any(c["errors"] or c["unsupported"] for c in checks): raise ValueError("Static LMX checks failed: " + repr(checks))
    for c in checks: c["file"] = str(Path(c["file"]).relative_to(project))
    changed = [str(p.relative_to(root)) for p, d in preserved.items() if digest(p) != d]
    if changed: raise ValueError("Unexpected older component change: " + repr(changed))
    report = {"schema_version": 1, "status": "ROUNDTRIP_AND_SOURCE_CHECKS_PASS", "component": CID, "commit": info["commit"],
        "source_manifest_sha256": digest(manifest_file), "native_symbol_report_sha256": digest(root / SYMBOL_REPORT),
        "entries": len(entries), "classifications": dict(Counter(e["classification"] for e in entries)),
        "selected_callables": sum(e["publish_candidate"] for e in entries), "availability_counts": dict(Counter(e["availability"] for e in entries)),
        "typed_facades": sum(p["adapter_mode"] == "typed_prepared_gate" for p in plans), "direct_scalar": sum(p["adapter_mode"] == "direct_scalar" for p in plans),
        "parameters": sum(len(p["parameters"]) for p in plans), "source_scalar_aliases": len(aliases),
        "preserved_component_files": len(preserved), "total_components": len(components), "total_entries": summary["entries"],
        "lmx_runtime": "NOT_RUN", "static_checks": checks,
        "generator_inputs": {str(p.relative_to(root)): digest(p) for p in [Path(__file__).resolve(),
            Path(catalog.__file__).resolve(), Path(adapters.__file__).resolve(), Path(extractor.__file__).resolve()]},
        "limits": ["Selected native symbol and source implementation observations are not all-operation tests", "Static LMX validation is not P0 or L3 execution", "Existing component artifacts are preserved; historical native tests keep their original scope"]}
    catalog.write(root / REPORT, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ("status", "entries", "selected_callables", "typed_facades", "direct_scalar", "total_components", "total_entries")}))


if __name__ == "__main__": main()

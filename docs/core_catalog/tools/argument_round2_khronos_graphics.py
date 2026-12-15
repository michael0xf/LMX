#!/usr/bin/env python3
"""Collect reviewed graphics argument roles without changing native contracts.

This is an explicit proposal tool, never a renderer side effect.  Native
declarations are read from the pinned vendored tree.  A complete ordered C
parameter vector must match before a role or positional definition name is
used.  Registry meanings additionally require the complete Khronos contract;
an extension suffix is never removed to guess an equivalent operation.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import gzip
import hashlib
import json
import platform
from pathlib import Path
import re
import subprocess

from argument_documentation import _balanced, _declarations, _same_signature, _source_data
from argument_help import enrich_argument_meanings
from argument_inferred_semantics import (
    ANONYMOUS, Evidence, compile_rules, recover_definition_names, rule_meaning,
    component_roots,
)
from import_khronos_arguments import same_signature
from argument_preprocessed_documentation import line_map


ROLE_DATA = Path(__file__).with_name("argument_round2_khronos_graphics_roles.json")
COMPONENTS = frozenset({
    "platform_extra:sdl3", "base:stb", "graphics:nuklear",
    "knowledge_extra:libtiff", "graphics:sokol", "extras:cglm",
    "graphics:olive", "knowledge_extra:libdmtx", "graphics:lodepng",
    "graphics:microui", "graphics:libspng", "extras:qrcodegen", "extras:quirc",
    "graphics:msf_gif", "graphics:qoi", "graphics:gifdec", "graphics:tpng",
    "graphics:nanojpeg",
})
FORMAT = "lmx.argument-round2-khronos-graphics.v1"


def read_json(path):
    raw = Path(path).read_bytes()
    return json.loads(gzip.decompress(raw) if str(path).endswith(".gz") else raw)


def declaration_shapes(parts, arguments):
    """Match a real C ellipsis without treating it as a named parameter."""
    if (len(parts) == len(arguments) and arguments and arguments[-1]["c_type"] == "..."
            and parts[-1][2].strip() == "..."):
        fixed = _same_signature(parts[:-1], arguments[:-1])
        return None if fixed is None else [*fixed, (None, "...")]
    shapes = _same_signature(parts, arguments)
    if shapes is not None:
        return shapes
    # C function parameter types disregard qualification of a by-value
    # parameter itself.  Do not erase const across any pointer/array level.
    def unqualify_scalar(value):
        return (re.sub(r"\b(?:const|volatile)\s*", "", value)
                if not re.search(r"[*\[()]", value) else value)
    adjusted_parts = [(a, b, unqualify_scalar(text)) for a, b, text in parts]
    adjusted_arguments = [{**arg, "c_type": unqualify_scalar(arg["c_type"])} for arg in arguments]
    return _same_signature(adjusted_parts, adjusted_arguments)


def source_data(raw):
    """Preserve offsets while removing complete preprocessor directive lines."""
    data = list(_source_data(raw))
    pieces, continuation = [], False
    for line in data[2].splitlines(keepends=True):
        directive = continuation or line.lstrip().startswith("#")
        continuation = directive and line.rstrip("\r\n").rstrip().endswith("\\")
        pieces.append(re.sub(r"[^\n\r]", " ", line) if directive else line)
    data[2] = "".join(pieces)
    return tuple(data)


def native_contracts(records, evidence):
    """Prove full vectors in pinned declarations, retaining all parameter names."""
    by_path = defaultdict(lambda: defaultdict(list))
    for row in records:
        for source in row.get("sources", []):
            if source.get("role") == "native_declaration":
                by_path[source["path"]][row["symbol"]].append((row, source))
    contracts = {}
    for path, targets in sorted(by_path.items()):
        evidence.verify(path)
        for declaration in _declarations(source_data((evidence.project / path).read_bytes()), targets):
            for row, original in targets[declaration["symbol"]]:
                shapes = declaration_shapes(declaration["parts"], row["arguments"])
                if shapes is None:
                    continue
                proof = evidence.source(path, declaration["line"],
                                        "verified_graphics_native_contract", original.get("sha256"))
                proof["native_signature"] = row["signature"]
                contracts.setdefault(row["id"], {
                    "source": proof, "names": [name for name, _ in shapes],
                })
    return contracts


def definition_contracts(records, evidence):
    """Use a uniquely named definition, including a genuine variadic vector."""
    by_component = defaultdict(list)
    for row in records:
        by_component[row["component"]].append(row)
    found = defaultdict(list)
    for component, selected in sorted(by_component.items()):
        targets, roots = defaultdict(list), set()
        for row in selected:
            targets[row["symbol"]].append(row)
            roots.update(component_roots(row))
        for path in sorted(evidence.pinned):
            if not path.endswith((".c", ".h", ".h.in")) or not any(path.startswith(p) for p in roots):
                continue
            if re.search(r"/(?:test[^/]*|examples?|bench[^/]*)/", path, re.I):
                continue
            raw = (evidence.project / path).read_bytes()
            if not any(symbol.encode() in raw for symbol in targets):
                continue
            evidence.verify(path)
            for declaration in _declarations(source_data(raw), targets):
                if declaration["body"] is None:
                    continue
                for row in targets[declaration["symbol"]]:
                    shapes = declaration_shapes(declaration["parts"], row["arguments"])
                    if shapes is None:
                        continue
                    proof = evidence.source(path, declaration["line"], "verified_graphics_definition_contract")
                    proof["native_signature"] = row["signature"]
                    found[row["id"]].append({"source": proof, "names": [name for name, _ in shapes]})
    return {entry_id: matches[0] for entry_id, matches in found.items()
            if len({tuple(match["names"]) for match in matches}) == 1}


def preprocessed_contracts(records, evidence):
    """Expand only known C name macros, with original-line and dependency proofs."""
    compact = evidence.project / "third_party/lmx_c99_compact"
    profiles = {
        "extras:cglm": ("vendor/cglm/include/cglm/struct.h", ["-DCGLM_USE_ANONYMOUS_STRUCT=0"],
                        "vendor/cglm/include/cglm/"),
        "base:stb": ("vendor/stb/stb_sprintf.h", ["-DSTB_SPRINTF_IMPLEMENTATION"], "vendor/stb/"),
        "graphics:nuklear": ("vendor/nuklear/nuklear.h",
                             ["-DNK_INCLUDE_STANDARD_VARARGS", "-DNK_IMPLEMENTATION"],
                             "vendor/nuklear/"),
    }
    result = {}
    for component, (entry, defines, prefix) in profiles.items():
        selected = [r for r in records if r["component"] == component]
        if not selected:
            continue
        targets = defaultdict(list)
        for row in selected:
            targets[row["symbol"]].append(row)
        command = ["gcc", "-E", "-CC", "-x", "c", "-std=c99", "-D_XOPEN_SOURCE=700",
                   "-I" + str(compact / "vendor/cglm/include"), *defines, str(compact / entry)]
        completed = subprocess.run(command, cwd=evidence.project, text=True,
                                   capture_output=True, check=True)
        text, origins = line_map(completed.stdout)
        origin_files = {}
        for filename, _ in origins:
            if not filename or filename.startswith("<"):
                continue
            try:
                relative = Path(filename).resolve().relative_to(evidence.project).as_posix()
            except ValueError:
                continue
            if relative.startswith("third_party/lmx_c99_compact/" + prefix):
                origin_files[filename] = relative
                evidence.verify(relative)
        for declaration in _declarations(_source_data(text.encode()), targets):
            filename, line = origins[declaration["line"] - 1]
            relative = origin_files.get(filename)
            if not relative or not line:
                continue
            for row in targets[declaration["symbol"]]:
                arguments = row["arguments"]
                if component == "graphics:nuklear":
                    # On this retained C99 profile the format annotation is
                    # defined empty.  It is documentation, not a pointee type.
                    header = (compact / entry).read_text()
                    if not re.search(r"(?m)^\s*#define NK_PRINTF_FORMAT_STRING\s*$", header):
                        raise ValueError("Nuklear C99 annotation contract changed")
                    arguments = [{**arg, "c_type": re.sub(r"\bNK_PRINTF_FORMAT_STRING\s*", "", arg["c_type"])}
                                 for arg in arguments]
                shapes = declaration_shapes(declaration["parts"], arguments)
                if shapes is None:
                    continue
                source = evidence.source(relative, line, "verified_preprocessed_graphics_contract")
                source["native_signature"] = row["signature"]
                source["preprocessor_profile"] = component
                if component == "graphics:nuklear":
                    source["type_annotation_expansions"] = {"NK_PRINTF_FORMAT_STRING": ""}
                result[row["id"]] = {"source": source, "names": [name for name, _ in shapes]}
    return result


def registry_meaning(record, argument, index, data):
    """Return a registry-annotated role only after a complete native match."""
    registry = data.get("registry", {})
    command = registry.get("commands", {}).get(record["symbol"])
    if command is None:
        return None
    if not same_signature(record["arguments"], command["formals"], registry.get("type_aliases")):
        return None
    formal = command["formals"][index]
    role = None
    role_key = None
    for field in ("group", "class", "kind"):
        key = formal.get(field)
        if key and key in data.get("registry_roles", {}).get(field, {}):
            role = data["registry_roles"][field][key]
            role_key = field + ":" + key
            break
    if role is None:
        return None
    return {"description": role[0], "description_ru": role[1],
            "meaning_kind": "khronos_registry_parameter_role",
            "source": {**deepcopy(command["source"]),
                       "registry_parameter": formal["name"], "registry_annotation": role_key}}


def reviewed_native_meaning(record, argument, native, data):
    """Interpret an explicitly reviewed retained contract, without ABI aliasing.

    This is deliberately keyed by retained ID, complete literal signature,
    ordered native names/types, and pinned declaration digest.  It cannot
    generalize a registry qualifier mismatch to another overload or record.
    """
    contract = data.get("reviewed_native_contracts", {}).get(record["id"])
    if contract is None or native is None:
        return None
    if any(record[key] != contract[key] for key in ("component", "symbol", "signature")):
        return None
    vector = [{"c_name": arg["c_name"], "c_type": arg["c_type"]} for arg in record["arguments"]]
    if vector != contract["arguments"]:
        return None
    if any(native["source"].get(key) != contract["source"].get(key)
           for key in ("path", "line", "sha256")):
        return None
    role = contract["meanings"].get(argument["c_name"])
    if not role:
        return None
    return {"description": role[0], "description_ru": role[1],
            "meaning_kind": "inferred_graphics_native_contract_role",
            "source": {**deepcopy(native["source"]),
                       "reviewed_native_contract": record["id"],
                       "registry_signature_imported": False},
            "related_sources": deepcopy(contract.get("related_sources", []))}


def collect_graphics_meanings(project_root, records, revision, data=None):
    """Return proposals/report/residual; never modify the supplied records."""
    data = data or read_json(ROLE_DATA)
    if data.get("format") != FORMAT:
        raise ValueError("Unsupported round-two graphics data")
    rules = compile_rules({"format": "lmx.inferred-argument-roles.v1", "rules": data["rules"]})
    rows = list(records.values()) if isinstance(records, dict) else list(records)
    selected = [row for row in rows if row["component"] in COMPONENTS
                and any(not a.get("description") for a in row.get("arguments", []))]
    evidence = Evidence(project_root, revision)
    contracts = native_contracts(selected, evidence)
    names, recovery_report = recover_definition_names(selected, evidence)
    preprocessing_needed = [r for r in selected if r["id"] not in contracts or (
        r["id"] not in names and any(not a.get("description") and ANONYMOUS.fullmatch(a["c_name"])
                                     for a in r["arguments"]))]
    contracts.update(preprocessed_contracts(preprocessing_needed, evidence))
    definition_needed = [r for r in selected if r["id"] not in contracts or (
        r["id"] not in names and any(not a.get("description") and ANONYMOUS.fullmatch(a["c_name"])
            and not contracts[r["id"]]["names"][i] for i, a in enumerate(r["arguments"])))]
    contracts.update(definition_contracts(definition_needed, evidence))
    proposals, residual = {}, []
    counts, reasons, kinds, matched_rules = Counter(), Counter(), Counter(), Counter()
    for row in selected:
        native = contracts.get(row["id"])
        command = data.get("registry", {}).get("commands", {}).get(row["symbol"])
        registry_mismatch = (row["component"] == "platform_extra:sdl3" and command is not None
                             and not same_signature(row["arguments"], command["formals"],
                                                    data["registry"].get("type_aliases")))
        recovered = names.get(row["id"])
        for index, argument in enumerate(row["arguments"]):
            if argument.get("description"):
                continue
            original = argument["c_name"]
            use_definition = bool(recovered and ANONYMOUS.fullmatch(original))
            name = recovered["names"][index] if use_definition else original
            if (not use_definition and ANONYMOUS.fullmatch(original) and native
                    and native["names"][index]):
                name = native["names"][index]
            reason, meaning = "no_reviewed_role", None
            if native is None:
                reason = "native_contract_not_matched"
            elif row["component"] == "platform_extra:sdl3" and command is None:
                reason = "registry_contract_missing"
            elif registry_mismatch:
                meaning = reviewed_native_meaning(row, argument, native, data)
                reason = "registry_contract_mismatch"
            else:
                meaning = registry_meaning(row, argument, index, data)
                if meaning is None:
                    meaning = rule_meaning(row, argument, name, rules)
                    if meaning:
                        meaning["source"] = {**deepcopy(native["source"]),
                                             "inference_rule": meaning["inference_rule"],
                                             "inference_name": name}
                        if command is not None:
                            meaning.setdefault("related_sources", []).extend([
                                deepcopy(command["source"]),
                                *deepcopy(command.get("spec_sources", [])[:2]),
                            ])
                        for hint in meaning.pop("inference_evidence", []):
                            raw = (evidence.project / hint["path"]).read_bytes()
                            evidence.verify(hint["path"])
                            text = raw.decode("utf-8", errors="replace")
                            if text.count(hint["marker"]) != 1:
                                raise ValueError("Ambiguous graphics evidence marker: " + hint["path"])
                            line = 1 + text.count("\n", 0, text.index(hint["marker"]))
                            meaning.setdefault("related_sources", []).append(
                                evidence.source(hint["path"], line, "graphics_operation_evidence"))
                        matched_rules[meaning["inference_rule"]] += 1
                else:
                    meaning["related_sources"] = [deepcopy(native["source"])]
                if meaning and use_definition:
                    meaning.setdefault("related_sources", []).extend([
                        deepcopy(recovered["source"]), *deepcopy(recovered["related_sources"]),
                    ])
                    if meaning["meaning_kind"].startswith("inferred_"):
                        meaning["meaning_kind"] = "inferred_graphics_definition_role"
            if meaning:
                proposals.setdefault(row["id"], {})[original] = meaning
                counts[row["component"]] += 1
                kinds[meaning["meaning_kind"]] += 1
            else:
                reasons[reason] += 1
                residual.append({"id": row["id"], "component": row["component"],
                                 "symbol": row["symbol"], "c_name": original,
                                 "resolved_name": name, "c_type": argument["c_type"],
                                 "reason": reason})
    report = {"format": FORMAT, "source_revision": revision,
              "arguments": sum(counts.values()), "methods": len(proposals),
              "by_component": dict(sorted(counts.items())),
              "by_meaning_kind": dict(sorted(kinds.items())),
              "by_rule": dict(sorted(matched_rules.items())),
              "remaining": len(residual), "residual_reasons": dict(sorted(reasons.items())),
              "native_contracts": len(contracts), "definition_recovery": recovery_report,
              "source_files": dict(sorted(evidence.cache.items())),
              "registry_inputs": deepcopy(data.get("registry", {}).get("inputs", {})),
              "extension_inputs": deepcopy(data.get("registry", {}).get("spec_inputs", {})),
              "native_changes": "NONE", "canonical_admission": "NOT_RUN"}
    return proposals, report, residual


def collect_catalog_artifacts(project_root, records, revision):
    """Explain retained CGLM name-macro tokens separately from C parameters.

    This diagnostic never enters the ordinary proposal.  The C preprocessor
    expands only the function-name macro; the actual parameter declaration is
    copied from its pinned physical source, including conditional SIMD forms.
    No callable adapter, type, signature, or availability is changed.
    """
    rows = list(records.values()) if isinstance(records, dict) else list(records)
    selected = [row for row in rows if row["component"] == "extras:cglm"
                and re.fullmatch(r"glms_\w+_", row["symbol"])
                and len(row.get("arguments", [])) == 1
                and not row["arguments"][0].get("description")
                and re.fullmatch(r"[A-Za-z_]\w*", row["arguments"][0]["c_type"])
                and re.search(re.escape(row["symbol"]) + r"\s*\(\s*" +
                              re.escape(row["arguments"][0]["c_type"]) + r"\s*\)\s*\(",
                              row["signature"])]
    if not selected:
        return {}, {"arguments": 0, "native_changes": "NONE"}
    evidence = Evidence(project_root, revision)
    prefix = "third_party/lmx_c99_compact/vendor/cglm/include/cglm/"
    # All local headers used to derive the macro environment are pinned.
    for path in evidence.pinned:
        if path.startswith(prefix) and path.endswith(".h"):
            evidence.verify(path)
    header = evidence.project / prefix / "struct.h"
    command = ["gcc", "-E", "-dM", "-x", "c", "-std=c99", "-D_XOPEN_SOURCE=700",
               "-DCGLM_USE_ANONYMOUS_STRUCT=0"]
    for relative in sorted({source["path"] for row in selected for source in row["sources"]
                            if source.get("role") == "native_declaration"}):
        command.extend(["-include", str(evidence.project / relative)])
    command.append(str(header))
    defines = subprocess.run(command, text=True, capture_output=True, check=True).stdout
    name_defines = "\n".join(line for line in defines.splitlines()
                              if re.match(r"#define (?:CGLM_|glms_)", line))
    requests = [row["symbol"] + "(" + row["arguments"][0]["c_type"] + ")" for row in selected]
    expanded = subprocess.run(["gcc", "-E", "-P", "-x", "c", "-"],
        input=name_defines + "\n" + "\n".join(requests) + "\n",
        text=True, capture_output=True, check=True).stdout.splitlines()
    expanded = [line.strip() for line in expanded if line.strip()]
    if len(expanded) != len(selected) or any(not re.fullmatch(r"glms_\w+", name) for name in expanded):
        raise ValueError("CGLM name-macro expansion is not a one-to-one identifier mapping")
    proposals, facts = {}, []
    for row, invocation, real_symbol in zip(selected, requests, expanded):
        arg = row["arguments"][0]
        original = next(source for source in row["sources"] if source.get("role") == "native_declaration")
        path = original["path"]
        proof = evidence.source(path, original["line"], "catalog_name_macro_artifact", original.get("sha256"))
        text = (evidence.project / path).read_text()
        masked = source_data(text.encode())[2]
        pattern = re.compile(r"\b" + re.escape(row["symbol"]) + r"\s*\(\s*" +
                             re.escape(arg["c_type"]) + r"\s*\)\s*(\()")
        matches = [match for match in pattern.finditer(masked)
                   if 1 + text.count("\n", 0, match.start()) == original["line"]]
        if len(matches) != 1:
            raise ValueError("Retained CGLM artifact source is ambiguous: " + row["id"])
        match = matches[0]
        end = _balanced(masked, match.start(1))
        if end is None or not re.match(r"\s*[{;]", masked[end:]):
            raise ValueError("CGLM name token is not followed by a real parameter declaration")
        actual_parameters = re.sub(r"\s+", " ", text[match.start(1):end]).strip()
        signature_pattern = re.compile(re.escape(row["symbol"]) + r"\s*\(\s*" +
                                       re.escape(arg["c_type"]) + r"\s*\)")
        declaration, replacements = signature_pattern.subn(real_symbol, row["signature"], count=1)
        if replacements != 1 or re.sub(r"\s+", "", declaration.split(real_symbol, 1)[1]) != re.sub(r"\s+", "", actual_parameters):
            raise ValueError("Retained CGLM suffix/parameter serialization changed")
        declaration = re.sub(r"\bCGLM_INLINE\s*", "", declaration).strip()
        en = (f"Retained token `{arg['c_type']}` is the function-name suffix in `{invocation}`, "
              f"not a C parameter. The expanded declaration is `{declaration}`.")
        ru = (f"Сохранённый токен `{arg['c_type']}` — суффикс имени функции в `{invocation}`, "
              f"а не C-параметр. Декларация после раскрытия имени: `{declaration}`.")
        if arg["c_type"] == "applesimd":
            en += " This declaration belongs to the conditional Apple SIMD branch."
            ru += " Эта декларация относится к условной ветви Apple SIMD."
        related = []
        for relative in sorted(evidence.cache):
            raw_text = (evidence.project / relative).read_text()
            marker = re.search(r"(?m)^\s*#\s*define\s+(?:" + re.escape(row["symbol"]) +
                               r"\(|CGLM_STRUCTAPI\()", raw_text)
            if marker:
                related.append(evidence.source(relative, 1 + raw_text.count("\n", 0, marker.start()),
                                               "verified_cglm_name_macro"))
        proof["retained_native_signature"] = row["signature"]
        proof["expanded_function_declaration"] = declaration
        proposals[row["id"]] = {arg["c_name"]: {
            "description": en, "description_ru": ru,
            "meaning_kind": "inferred_catalog_artifact", "source": proof,
            "related_sources": related,
        }}
        facts.append({"id": row["id"], "retained_symbol": row["symbol"],
                      "retained_token": arg["c_type"], "expanded_symbol": real_symbol,
                      "actual_parameters": actual_parameters, "declaration": declaration,
                      "source": proof, "is_c_parameter": False})
    return proposals, {"format": FORMAT + ".catalog-artifacts", "arguments": len(proposals),
                       "source_revision": revision, "facts": facts,
                       "source_files": dict(sorted(evidence.cache.items())),
                       "native_changes": "NONE", "canonical_admission": "NOT_RUN",
                       "diagnostic_only": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    project = args.project_root.resolve()
    root = project / "docs/core_catalog/bindings"
    paths = [root / "help/index.json.gz", root / "argument_help_sources.json.gz",
             root / "method_help_sources.json", ROLE_DATA, Path(__file__).resolve()]
    input_sha256 = {str(path.relative_to(project)): hashlib.sha256(path.read_bytes()).hexdigest()
                    for path in paths}
    records = enrich_argument_meanings(read_json(paths[0])["entries"], read_json(paths[1]))
    revision = read_json(paths[2])["source_revision"]
    proposal, report, residual = collect_graphics_meanings(project, records, revision)
    artifacts, artifact_report = collect_catalog_artifacts(project, records, revision)
    after_sha256 = {str(path.relative_to(project)): hashlib.sha256(path.read_bytes()).hexdigest()
                    for path in paths}
    if input_sha256 != after_sha256:
        raise ValueError("Collector input changed during this proposal run")
    report["input_sha256"] = input_sha256
    report["catalog_artifact_arguments"] = artifact_report["arguments"]
    report["replay"] = {
        "command": "python3 -B docs/core_catalog/tools/argument_round2_khronos_graphics.py --output-dir OUTPUT",
        "python_version": platform.python_version(),
        "c_preprocessor": subprocess.run(["gcc", "--version"], text=True, capture_output=True,
                                         check=True).stdout.splitlines()[0],
        "input_files_unchanged": True,
    }
    artifact_report["input_sha256"] = input_sha256
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for name, value in (("proposal.json", proposal), ("report.json", report), ("remaining.json", residual),
                        ("catalog-artifact-proposal.json", artifacts),
                        ("catalog-artifact-report.json", artifact_report)):
        (args.output_dir / name).write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    print(json.dumps({key: report[key] for key in ("arguments", "methods", "remaining", "by_component")},
                     ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()

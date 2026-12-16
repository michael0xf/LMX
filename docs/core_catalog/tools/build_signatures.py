#!/usr/bin/env python3
"""Named LMX contracts and callback adapters from the retained C catalogue.

The existing facade's actual parent is its signature source. Native operation
and callback contracts describe LMX values after conversion; their exact C ABI
is separate evidence, never a property invented for the :: receiver. This is
a source generator, not a C compiler, P0 parser or runnable host trampoline.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys

import build_c_catalog as catalog
import build_adapter_drafts as adapters
from check_lmx_sources import check as check_source
import signature_callbacks as callbacks
import lmx_declarations as declaration_syntax
import package_notation
from package_notation import package_path

GENERATOR_PATHS = (Path(__file__).resolve(), Path(callbacks.__file__).resolve(),
                   Path(package_notation.__file__).resolve(),
                   Path(declaration_syntax.__file__).resolve(),
                   Path(adapters.__file__).resolve(), Path(catalog.__file__).resolve(),
                   Path(adapters.census.__file__).resolve(),
                   Path(__file__).resolve().parents[1] / "types/c_abi_types.py")
IMPORTED_INPUT_HASHES = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in GENERATOR_PATHS}

FORMAT = "lmx.named-c-contracts.v1"
FUNCTION_KINDS = {"function", "static_inline", "static_header_function",
                  "generated_function", "platform_function"}
ENTRY_COLUMNS = ("symbol", "classification", "facade", "native", "callback",
                 "alias", "contractStatus", "availability", "plan", "callbackFrame")
SLOT_COLUMNS = ("entry", "position", "symbol", "targetSignature", "builder",
                "status", "evidence", "frameSignature")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def header_inputs(project, components):
    """Fingerprint the bounded macro search space, including negative lookups."""
    collection = project / "third_party/lmx_c99_compact"
    paths = {p for p in collection.rglob("*") if p.is_file() and
             (p.suffix == ".h" or p.name.endswith(".h.in"))}
    paths.update(project / name for c in components for name in c.info.get("headers", ())
                 if (project / name).is_file())
    h, total = hashlib.sha256(), 0
    for path in sorted(paths):
        data = path.read_bytes()
        total += len(data)
        h.update(path.relative_to(project).as_posix().encode() + b"\0" + digest(data).encode() + b"\n")
    return {"files": len(paths), "bytes": total, "sha256": h.hexdigest(),
            "method": "sorted project-relative path, NUL, file SHA256, LF"}


def shape(plan):
    """Keep ordered public names: F :: S inherits S's labels as well as types."""
    formals = tuple((p["lmx_name"], p["lmx_type"] if p["lmx_type"] != "void"
                     else "@BridgeAbi\\NativeValue") for p in plan["parameters"])
    result = plan["return"]["lmx_type"]
    return formals, None if result == "void" else result


def native_blocker(entry):
    if entry["classification"] not in FUNCTION_KINDS:
        return "NOT_A_FUNCTION_DECLARATION"
    if re.search(r"\b" + re.escape(entry["name"]) + r"\s*\(\s*\)", entry.get("signature", "")):
        return "UNSPECIFIED_C99_PARAMETER_LIST"
    if any(p.get("variadic") for p in entry.get("parameters", ())):
        return "VARIADIC_NATIVE_USE_FINITE_LMX_ADAPTER"
    if entry.get("unresolved"):
        return "SOURCE_DECLARATION_REQUIRES_RESOLUTION"
    if entry.get("variant_count", 1) != 1:
        return "SELECT_DECLARATION_VARIANT"
    if not entry.get("return_type"):
        return "RETURN_DECLARATION_MISSING"
    return ""


def public_labels(entries):
    counts = Counter(catalog.ident(e["name"]) for e in entries.values())
    labels = {}
    used = set()
    for eid, e in sorted(entries.items()):
        label = catalog.ident(e["name"])
        if not label or not re.fullmatch(r"[A-Za-z_]\w*", label) or label in {"return", "required", "parent", "code", "data"}:
            label = "entry_" + label
        if counts[catalog.ident(e["name"])] != 1:
            label += "_" + eid.removeprefix("capi_")
        if label in used:
            raise ValueError("Colliding generated public label: " + label)
        labels[eid] = label
        used.add(label)
    return labels


class Shapes:
    def __init__(self, ci):
        self.root = "C99SignatureData_" + ci
        self.rows = {}

    def add(self, plan):
        value = shape(plan)
        key = "d_" + digest(catalog.frozen(value).encode())[:20]
        if key in self.rows and self.rows[key] != value:
            raise ValueError("Signature DATA hash collision")
        self.rows[key] = value
        return self.root + "\\" + key

    def render(self):
        if not self.rows:
            return []
        lines = [self.root + ":"]
        for key, (formals, result) in sorted(self.rows.items()):
            lines.append("    " + key + ":")
            lines.extend("        " + line for line in adapters.grouped_fields([typ + ": " + name for name, typ in formals]))
            if result is not None:
                lines.append("        return: " + result)
            if not formals and result is None:
                # An empty ordinary DATA description is expressed directly.
                lines[-1] += " ()"
        return lines + [""]


def named_block(root, groups):
    lines = [root + ":"]
    for group, declarations in groups.items():
        if declarations:
            lines.append("    " + group + ":")
            lines.extend("        " + name + " :: " + rhs for name, rhs in sorted(declarations.items()))
    if len(lines) == 1:
        return []
    return lines + [""]


class CallbackBuilders:
    """Share complete DATA declarations, including the exact target type path."""
    def __init__(self, ci):
        self.root = "C99CallbackAdapters_" + ci
        self.signatures = "C99CallbackBuilderSignatures_" + ci
        self.groups = {}
        self.names = {"Callbacks": set(), "Frames": set()}

    def add(self, label, target, evidence_path, source_id, frame=False):
        section = "Frames" if frame else "Callbacks"
        header = (declaration_syntax.single("target", "@" + target),
                  declaration_syntax.single("nativeSignature", "@BridgeAbi\\Signature"),
                  "@: context owner", declaration_syntax.single("lifetime", "[]char"),
                  "return: @BridgeSignatureAdapters\\Callback")
        key = (section, header)
        if key not in self.groups:
            if label in self.names[section]:
                raise ValueError("Duplicate callback builder DATA name: " + label)
            self.names[section].add(label)
            self.groups[key] = {"label": label, "header": header, "methods": []}
        group = self.groups[key]
        method = "make" if not group["methods"] else "make_" + label
        if any(item[0] == method for item in group["methods"]):
            raise ValueError("Duplicate callback builder method: " + method)
        call = ("BridgeSignatureFrameCallbackBuild\\make(target := target" if frame else
                "BridgeSignatureCallbackBuild\\make(target := target, targetSignature := " + target)
        tail = (", sourceId := " + catalog.q(source_id)
                + ", context := context, owner := owner, lifetime := lifetime)")
        group["methods"].append((method, call, evidence_path, tail))
        return self.root + "\\" + section + "\\" + group["label"] + "\\" + method

    def render(self, facts):
        # Evidence rows are published single fields with their own names.
        if not self.groups:
            return []
        lines = [self.root + ":"]
        for section in ("Callbacks", "Frames"):
            rows = sorted((g for (kind, _), g in self.groups.items() if kind == section),
                          key=lambda g: g["label"])
            if not rows:
                continue
            lines.append("    " + section + ":")
            for group in rows:
                lines.append("        " + group["label"] + ":")
                lines.extend("            " + field for field in group["header"])
                for method, prefix, evidence_path, tail in group["methods"]:
                    call = prefix + ", nativeSignature := nativeSignature, sourceContract := " + evidence_path + tail
                    lines += ["            " + method + ":", "                throws: BridgeLowerError",
                              "                return: " + call]
        lines += ["", self.signatures + ":"]
        for section in ("Callbacks", "Frames"):
            names = sorted(self.names[section])
            if names:
                lines.append("    " + section + ":")
                lines.extend("        " + name + " :: " + self.root + "\\" + section + "\\" + name
                             for name in names)
        return lines + [""]


def serializable(value):
    if isinstance(value, Path):
        return value.as_posix()
    if isinstance(value, dict):
        return {k: serializable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(v) for v in value]
    return value


def evidence(description, ci, eid, inline=False, callback_ids=()):
    """Keep the C declaration and conversion shape without copying ABI pools.

    The canonical component and existing typed-plan row remain authoritative.
    An inline callback has no independent row, so retain its own parsed inner
    parameters/result as well. A TypePlan still is not an admitted native Type.
    """
    result = {k: serializable(v) for k, v in description.items()
              if k not in {"parameters", "return", "contracts", "variants"}}
    result["catalog_entry"] = "C99Catalog_" + ci + "\\Entries\\" + eid
    result["adapter_plan"] = "C99AdapterPlans_" + ci + "\\Entries\\" + eid
    result["plan_role"] = "SOURCE_ENTRY_PROVENANCE; parsed callback contract below is authoritative for its inner shape"
    if description.get("parameters") is not None:
        result["parameters"] = [
            {k: p[k] for k in ("position", "c_name", "lmx_name", "c_type", "lmx_type", "declaration") if k in p}
            for p in description["parameters"]]
    if description.get("return"):
        result["return"] = {k: description["return"][k] for k in ("c_type", "lmx_type") if k in description["return"]}
    if description.get("variants"):
        result["variants"] = [{k: v for k, v in row.items() if k in {"signature", "c_signature", "source", "conditions", "return_type", "status", "reasons"}}
                              for row in description["variants"]]
    if description.get("contracts"):
        targets = []
        for contract in description["contracts"]:
            target_id = contract.get("id")
            if target_id in callback_ids:
                targets.append({"target_id": target_id,
                                "evidence": "C99SignatureEvidence_" + ci + "\\" + target_id})
            else:
                target = evidence(contract, ci, eid)
                # The outer operation's plan does not describe the inline
                # callback's own input list or return value.
                target.pop("adapter_plan", None)
                target.pop("plan_role", None)
                target["owner_entry"] = eid
                target["parameter_position"] = description.get("position")
                targets.append(target)
        result["targets"] = targets
    return result


def render_component(component, plans, project, binding_entries=None):
    ci = component.ci
    root = "C99Signatures_" + ci
    index = "C99SignatureIndex_" + ci
    evidence_root = "C99SignatureEvidence_" + ci
    decoded = {eid: component.decode_entry(eid, raw) for eid, raw in component.entries.items()}
    entries = {eid: e for eid, (e, _) in decoded.items()}
    labels = public_labels(entries)
    plans = {p["id"]: p for p in plans}
    binding_entries = binding_entries or {}
    if set(plans) != set(entries):
        raise ValueError("Catalogue / adapter-plan ID mismatch: " + ci)
    for eid, (e, placement) in decoded.items():
        errors = adapters.plan_contract_errors(plans[eid], e, placement)
        if errors:
            raise ValueError(eid + ": " + "; ".join(errors))
    shapes = Shapes(ci)
    groups = {key: {} for key in ("Facades", "Native", "Callbacks", "CallbackFrames", "Aliases")}
    facts, rows, slots = {}, {}, {}
    builders = CallbackBuilders(ci)
    native_paths, callback_paths, callback_builders = {}, {}, {}
    frame_paths, frame_builders = {}, {}
    counts = Counter(entries=len(entries), components=1)
    dispositions = Counter()
    aliases = adapters.scalar_aliases(component, project)
    cb_entries = {eid: e for eid, e in entries.items() if e["classification"] == "callback"}
    by_name = defaultdict(list)
    for eid, e in entries.items():
        by_name[e["name"]].append(eid)

    def add_callback(eid, label, description, evidence_key):
        if description.get("status") != "COMPLETE":
            return "", ""
        # Exactly the callback's own explicit parameters/result. No fabricated
        # context formal: any userdata argument is already in this C contract.
        plan = {"parameters": description["parameters"], "return": description["return"]}
        if label in groups["Callbacks"]:
            label += "_" + evidence_key.removeprefix("capi_")
        if label in groups["Callbacks"]:
            raise ValueError("Duplicate callback signature name: " + label)
        groups["Callbacks"][label] = shapes.add(plan)
        path = root + "\\Callbacks\\" + label
        # An array/pointer-to-function-pointer has an inner target shape but
        # is not itself a value that can be registered as one trampoline.
        if (description.get("factory_eligible") is False
                or description.get("array_suffix")
                or description.get("pointer_depth", 1) not in (0, 1)):
            return path, ""
        evidence_path = evidence_root + "\\" + evidence_key
        builder = builders.add(label, path, evidence_path, eid)
        counts["callback_builders"] += 1
        return path, builder

    def add_frame_callback(eid, label, description, evidence_key):
        if description.get("status") != "PARTIAL":
            return "", ""
        if description.get("slot_kind") in {"callback_pointer_cell", "callback_array", "not_callback"}:
            return "", ""
        if label in groups["CallbackFrames"]:
            label += "_" + evidence_key.removeprefix("capi_")
        if label in groups["CallbackFrames"]:
            raise ValueError("Duplicate normalized callback name: " + label)
        groups["CallbackFrames"][label] = "BridgeSignatureAdapters\\FrameTarget"
        path = root + "\\CallbackFrames\\" + label
        builder = builders.add(label, path, evidence_root + "\\" + evidence_key, eid, frame=True)
        counts["callback_frame_builders"] += 1
        return path, builder

    for eid, (entry, placement) in sorted(decoded.items()):
        plan, label = plans[eid], labels[eid]
        facade = native = callback = alias = frame = ""
        binding = binding_entries.get(eid)
        if binding is not None:
            parent = binding["data_path"]
            groups["Facades"][label] = package_path(parent)
            facade = root + "\\Facades\\" + label
            counts["facade_signatures"] += 1
            counts["direct_native_signatures"] += 1
        blocker = native_blocker(entry)
        if binding is not None or not blocker:
            groups["Native"][label] = package_path(binding["data_path"]) if binding is not None else shapes.add(plan)
            native = root + "\\Native\\" + label
            native_paths[eid] = native
            counts["native_contracts"] += 1
            if plan["status"] == "UNAVAILABLE_IN_SELECTED_PROFILE":
                counts["unavailable_native_contracts"] += 1
            status = "DIRECT_NATIVE_CONTRACT" if binding is not None else "SOURCE_DECLARATION_CONTRACT_ONLY"
        else:
            status = blocker
        if entry["classification"] == "callback":
            description = callbacks.callback_contract(entry, placement, aliases=aliases, project=project, plan=plan)
            facts[eid] = evidence(description, ci, eid)
            declared_name = description.get("declared_target_name")
            if declared_name and declared_name != entry["name"]:
                label = catalog.ident(declared_name)
            callback, builder = add_callback(eid, label, description, eid)
            status = "CALLBACK_" + description["status"]
            counts["callback_records"] += 1
            counts["callback_records_" + description["status"].lower()] += 1
            if callback:
                callback_paths[eid] = callback
                callback_builders[eid] = builder
            frame, frame_builder = add_frame_callback(eid, label, description, eid)
            if frame:
                frame_paths[eid], frame_builders[eid] = frame, frame_builder
        rows[eid] = [entry["name"], entry["classification"], facade, native, callback,
                     alias, status, entry.get("availability", ""),
                     "C99AdapterPlans_" + ci + "\\Entries\\" + eid, frame]
        dispositions[status] += 1

    # A header alias inherits an existing contract, never acquires a C entry.
    def alias_target(eid, seen):
        if eid in seen:
            return None
        if eid in native_paths:
            return native_paths[eid]
        if eid in callback_paths:
            return callback_paths[eid]
        e = entries[eid]
        if e["classification"] != "alias":
            return None
        candidates = by_name.get(e.get("alias_of"), ())
        if len(candidates) != 1:
            return None
        return alias_target(candidates[0], seen | {eid})

    for eid, (entry, placement) in sorted(decoded.items()):
        if entry["classification"] == "alias":
            rhs = alias_target(eid, set())
            if rhs:
                groups["Aliases"][labels[eid]] = rhs
                rows[eid][5] = root + "\\Aliases\\" + labels[eid]
                dispositions[rows[eid][6]] -= 1
                rows[eid][6] = "HEADER_ALIAS_REQUIRES_SELECTED_PROFILE"
                dispositions[rows[eid][6]] += 1
                counts["alias_signatures"] += 1
        descriptions = callbacks.callback_slots(entry, placement, cb_entries, aliases=aliases, project=project)
        for description in descriptions:
            position = description.get("position", description.get("parameter_position"))
            if not isinstance(position, int) or position < 0 or position >= len(entry["parameters"]):
                raise ValueError("Invalid callback slot position: " + repr(description))
            key = eid + "_arg" + str(position)
            facts[key] = evidence(description, ci, eid, inline=True, callback_ids=cb_entries)
            label = labels[eid] + "__" + adapters.lmx_names(entry["parameters"])[position]
            reference = description.get("target_catalog_id")
            frame = ""
            if (reference in callback_paths and description.get("status") == "COMPLETE"
                    and description.get("factory_eligible") is not False):
                target, builder = callback_paths[reference], callback_builders[reference]
                counts["callback_slots_reusing_typedef_builder"] += 1
            else:
                contracts = description.get("contracts", ())
                if (description.get("factory_eligible") and len(contracts) == 1):
                    target, builder = add_callback(eid, label, contracts[0], key)
                else:
                    target, builder = "", ""
            if not target and description.get("slot_kind") not in {"callback_pointer_cell", "callback_array", "not_callback"}:
                if reference in frame_paths:
                    frame, builder = frame_paths[reference], frame_builders[reference]
                    counts["callback_slots_reusing_frame_builder"] += 1
                else:
                    frame, builder = add_frame_callback(eid, label, description, key)
            slots[key] = [eid, position, entry["parameters"][position].get("name", ""), target,
                          builder, description["status"], evidence_root + "\\" + key, frame]
            counts["callback_slots"] += 1
            counts["callback_slots_" + description["status"].lower()] += 1
    counts["contract_data_templates"] = len(shapes.rows)
    for group, declarations in groups.items():
        counts["named_signatures"] += len(declarations)
    counts["callback_data_groups"] = len(builders.groups)
    counts["callback_data_reuse"] = counts["callback_builders"] + counts["callback_frame_builders"] - len(builders.groups)
    counts["named_signatures"] += len(builders.groups)
    # SDK convention macros can occupy kilobytes and recur thousands of times
    # (notably SDL/OpenGL typedefs). Keep exact source evidence once; per-entry
    # references are ordinary catalogue paths, outside every signature DATA.
    shared_root, shared = "C99SignatureShared_" + ci, {}

    def compact_fact(value):
        if isinstance(value, dict):
            result = {}
            for key, item in value.items():
                if key in {"calling_convention", "macro_evidence", "declaration_macro_evidence"} and item:
                    uid = "e_" + digest(catalog.frozen(item).encode())[:20]
                    if uid in shared and shared[uid] != item:
                        raise ValueError("Source-evidence hash collision")
                    shared[uid] = item
                    result[key + "_ref"] = shared_root + "\\" + uid
                else:
                    result[key] = compact_fact(item)
            return result
        if isinstance(value, list):
            return [compact_fact(item) for item in value]
        return value

    facts = {key: compact_fact(value) for key, value in facts.items()}
    counts["shared_evidence_records"] = len(shared)
    lines = ["# Facades and direct Native signatures share the actual adapter DATA.",
             "# Callback conversion contracts are optional, separate from direct C calls.", ""]
    lines += shapes.render() + named_block(root, groups)
    lines += [index + ":", "    " + declaration_syntax.single("format", "[]char", catalog.q(FORMAT)),
              "    " + declaration_syntax.single("component", "[]char", catalog.q(component.cid)), "    Columns:",
              "        " + declaration_syntax.single("Entries", "@", catalog.native(ENTRY_COLUMNS)),
              "        " + declaration_syntax.single("CallbackSlots", "@", catalog.native(SLOT_COLUMNS)), "    Entries:"]
    lines += ["        " + declaration_syntax.single(eid, "@", catalog.native(tuple(row))) for eid, row in sorted(rows.items())]
    if slots:
        lines += ["    CallbackSlots:"] + ["        " + declaration_syntax.single(key, "@", catalog.native(tuple(row))) for key, row in sorted(slots.items())]
    lines += [""]
    if facts:
        lines += ["# Exact source/ABI evidence, not extra inputs in any signature DATA.", evidence_root + ":"]
        lines += ["    " + declaration_syntax.single(key, "@", catalog.native(catalog.pack(value))) for key, value in sorted(facts.items())]
        lines += [""]
    if shared:
        lines += ["# Lossless shared convention/macro source evidence; *_ref uses these paths.", shared_root + ":"]
        lines += ["    " + declaration_syntax.single(key, "@", catalog.native(catalog.pack(value))) for key, value in sorted(shared.items())]
        lines += [""]
    body = "\n".join(builders.render(facts))
    return {"source": catalog.explicit_cuts("\n".join(lines)),
            "adapters": catalog.explicit_cuts(body), "counts": dict(counts),
            "dispositions": {k: v for k, v in sorted(dispositions.items()) if v},
            "entries": rows, "slots": slots}


def signature_package_projection(text, data_paths):
    """Project only a named signature's exact indexed external DATA path."""
    known = {path: package_path(path) for path in data_paths}
    count = 0

    def replace(match):
        nonlocal count
        wanted = known.get(match[2], match[2])
        count += wanted != match[2]
        return match[1] + wanted

    return re.sub(r"(?m)^(        [A-Za-z_]\w* :: )([^\r\n]+)$", replace, text), count


def refresh_package_notation(root, *, verify=False):
    """Refresh package spellings without regenerating callback bodies/evidence."""
    root = root.resolve()
    index_path = root / "bindings/index.json.gz"
    index_hash = digest(index_path.read_bytes())
    bindings = adapters.binding_index(root)
    data_paths = {row["data_path"] for row in bindings["entries"].values()}
    files, substitutions, pending, errors = {}, 0, {}, []
    sources = sorted((root / "signatures/components").glob("*.lmx"))
    if not sources:
        raise ValueError("No retained named-signature components to project")
    for path in sources:
        before = path.read_bytes()
        text, count = signature_package_projection(before.decode("utf-8"), data_paths)
        after = text.encode("utf-8")
        if before != after:
            pending[path] = (before, after)
            files[path.relative_to(root).as_posix()] = {
                "before_sha256": digest(before), "after_sha256": digest(after),
                "substitutions": count,
            }
            substitutions += count
    if digest(index_path.read_bytes()) != index_hash:
        raise ValueError("Binding index changed during package projection")
    for path, (before, _) in pending.items():
        if path.read_bytes() != before:
            raise ValueError("Signature source changed during package projection: " + str(path))
    if verify and pending:
        errors.append("Named-signature package spellings need refresh")
    elif not verify:
        for path, (_, after) in pending.items():
            path.write_bytes(after)
    return {"format": "lmx.signature-package-notation.v1",
            "mode": "PACKAGE_NOTATION_CHECK" if verify else "PACKAGE_NOTATION_PROJECTION",
            "status": "FAIL" if errors else "PACKAGE_NOTATION_CHECKED",
            "counts": {"inspected_files": len(sources), "changed_files": len(files),
                       "substitutions": substitutions},
            "inputs": {"bindings/index.json.gz": index_hash,
                       "tools/build_signatures.py": digest(Path(__file__).read_bytes()),
                       "tools/package_notation.py": digest(Path(package_notation.__file__).read_bytes())},
            "files": files, "errors": errors,
            "scope": "Only exact indexed DATA references after :: changed; callback bodies, source evidence and physical binding coordinates are retained.",
            "parser": "NOT_RUN", "translator": "NOT_RUN", "runtime": "NOT_RUN"}


def generate(root, project, output=None, verify=False):
    root, project = root.resolve(), project.resolve()
    destination = (output or root).resolve()
    components, _ = catalog.read_catalog(root)
    headers = header_inputs(project, components)
    inputs, outputs, reports = {}, {}, []
    binding_index = adapters.binding_index(root)
    inputs["bindings/index.json.gz"] = digest((root / "bindings/index.json.gz").read_bytes())
    totals, statuses = Counter(), Counter()
    for component in components:
        cp = root / "bindings/source/catalog" / (component.ci + ".lmx")
        pp = root / "bindings/source/plans" / (component.ci + ".lmx")
        plans = list(adapters._read_component(pp))
        binding_files = {root / binding_index["entries"][plan["id"]]["adapter_file"]
                         for plan in plans if plan["id"] in binding_index["entries"]}
        for plan in plans:
            entry = binding_index["entries"].get(plan["id"])
            unavailable = binding_index.get("unavailable", {}).get(plan["id"])
            if plan["callable"] != (entry is not None or unavailable is not None):
                raise ValueError("Binding index / source candidate coverage differs: " + plan["id"])
            if entry is not None and entry["body_path"].rsplit("\\", 1)[0] != entry["data_path"]:
                raise ValueError("Binding index DATA/body differs: " + plan["id"])
        for path in (cp, pp, *sorted(binding_files)):
            name = path.relative_to(root).as_posix()
            if name not in inputs:
                inputs[name] = digest(path.read_bytes())
        result = render_component(component, plans, project, binding_index["entries"])
        source = "signatures/components/" + component.ci + ".lmx"
        wrapper = "signature_adapters/" + component.ci + ".lm2"
        outputs[source] = result["source"].encode()
        if result["counts"].get("callback_builders") or result["counts"].get("callback_frame_builders"):
            outputs[wrapper] = result["adapters"].encode()
        totals.update(result["counts"])
        statuses.update(result["dispositions"])
        reports.append({"component": component.cid, "source": source,
                        "adapters": wrapper if wrapper in outputs else "",
                        "counts": result["counts"], "dispositions": result["dispositions"]})
    for path, h in IMPORTED_INPUT_HASHES.items():
        inputs[path.relative_to(root).as_posix()] = h
    inputs["bindings/source/catalog/schema.lmx"] = digest((root / "bindings/source/catalog/schema.lmx").read_bytes())
    errors = []
    if verify:
        for name, content in outputs.items():
            path = destination / name
            if not path.is_file() or path.read_bytes() != content:
                errors.append("Different or missing generated file: " + name)
        expected = set(outputs)
        actual = {p.relative_to(destination).as_posix()
                  for directory in (destination / "signatures/components", destination / "signature_adapters")
                  for p in directory.glob("*") if p.is_file()}
        if actual != expected:
            errors.extend("Unexpected generated file: " + x for x in sorted(actual - expected))
    else:
        for name, content in outputs.items():
            path = destination / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
            if path.suffix == ".lm2" and path.parent.name == "signature_adapters":
                obsolete = path.with_suffix(".lm3")
                if obsolete.is_file():
                    obsolete.unlink()
    for name in outputs:
        path = destination / name
        if path.is_file():
            checked = check_source(path)
            errors += [name + ": " + x for x in checked["errors"] + checked["unsupported"]]
    for name, h in inputs.items():
        if digest((root / name).read_bytes()) != h:
            errors.append("Input changed during generation: " + name)
    if header_inputs(project, components) != headers:
        errors.append("Source/header macro search space changed during generation")
    report = {"format": FORMAT, "mode": "READ_ONLY_REPRODUCTION" if verify else "SOURCE_GENERATION",
              "status": "PASS" if not errors else "FAIL", "counts": dict(totals),
              "dispositions": dict(sorted(statuses.items())), "components": reports,
              "inputs": inputs, "source_header_inputs": headers,
              "outputs": {n: {"bytes": len(b), "sha256": digest(b)} for n, b in sorted(outputs.items())},
              "parser": "NOT_RUN", "translator": "NOT_RUN", "runtime": "NOT_RUN",
              "native_trampoline": "REQUIRES_HOST_IMPLEMENTATION", "errors": errors}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, required=True)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--refresh-package-notation", action="store_true",
                        help="project only retained :: references to indexed package DATA; no callback regeneration")
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    if args.refresh_package_notation and args.output_root:
        parser.error("--refresh-package-notation updates the retained catalogue; omit --output-root")
    report = (refresh_package_notation(args.catalog_root, verify=args.verify)
              if args.refresh_package_notation else
              generate(args.catalog_root, args.project_root, args.output_root, args.verify))
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("status", "mode", "counts", "errors")}, ensure_ascii=False))
    return bool(report["errors"])


if __name__ == "__main__":
    raise SystemExit(main())

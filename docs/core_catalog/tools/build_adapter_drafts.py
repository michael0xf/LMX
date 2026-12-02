#!/usr/bin/env python3
"""Typed LMX adapter drafts derived from the canonical, pinned C catalogue.

The generated LMX tables are the primary reviewable lowering plans. The JSON
export is a projection. This tool does not parse arbitrary LMX, resolve a full C
translation unit, prove an ABI, or execute an LMX method. A simple typedef is
resolved only inside its component and only if every retained declaration has
one unambiguous target; all other cases remain explicit requirements.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

import build_c_catalog as catalog
import extract_inventory as census

TYPES_DIR = Path(__file__).resolve().parents[1] / "types"
sys.path.insert(0, str(TYPES_DIR))
from c_abi_types import classify_c_type, normalize_base

INPUT_PATHS = (Path(__file__).resolve(), Path(catalog.__file__).resolve(),
               Path(census.__file__).resolve(), TYPES_DIR / "c_abi_types.py",
               Path(__file__).resolve().with_name("signature_callbacks.py"))
IMPORTED_INPUT_HASHES = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in INPUT_PATHS}

FORMAT = "lmx.typed-adapter-plans.v1"
CHUNK = 32
TABLE_COLUMNS = {
    "Types": ("descriptor",),
    "Parameters": ("cName", "lmxName", "declaration", "type", "direction", "semanticModel", "requirements", "extra"),
    "Returns": ("type", "semanticModel", "requirements"),
    "Profiles": ("descriptor",),
    "Entries": ("symbol", "signature", "sourcePath", "sourceLine", "callable", "mode", "binding", "preparedBinding", "cGate", "arguments", "return", "profile", "requirements"),
}
PREFIXES = {"Types": "t", "Parameters": "a", "Returns": "r", "Profiles": "p"}
SOURCE_PARAMETER_FLAGS = ("pointer", "array", "callback", "variadic", "name_in_source", "semantic_role", "resource_kind", "resource_backend")


def scalar_aliases(component, project):
    """Conservative source facts; not an ABI resolver or C AST substitute.

    Deliberately excludes records, enums, pointers, function/array declarators,
    attributes, macro expressions, multiple declarators and declaration bodies.
    Conditions are retained for each fact. Choosing a platform is never guessed.
    """
    records = {}
    simple = re.compile(r"\btypedef\s+([A-Za-z_]\w*(?:\s+[A-Za-z_]\w*)*)\s+([A-Za-z_]\w*)\s*;")
    for name in component.info.get("headers", ()):
        source = project / name
        if not source.is_file():
            continue
        raw = source.read_text(encoding="utf-8", errors="replace")
        clean = census.clean_comments(raw)
        # Preprocessor bodies can contain typedef examples/macros; those are
        # not unconditional C declarations and must not enter this fact set.
        chars = list(clean)
        for begin, end, _ in census.logical_preprocessor(clean):
            chars[begin:end] = ["\n" if c == "\n" else " " for c in clean[begin:end]]
        clean = "".join(chars)
        conditions = census.conditions_by_line(raw)
        # Local typedefs in inline bodies/records must not resolve a public
        # API's same-spelled name. C++ extern "C" linkage braces are transparent
        # here; other braces conservatively establish a non-global scope.
        boundaries, depths, stack, previous = [0], [0], [], []
        literal_starts, literal_ends = [], []
        for token in census.TOKEN.finditer(clean):
            value = token[0]
            if token.lastgroup == "string":
                literal_starts.append(token.start()); literal_ends.append(token.end())
            if value == "{":
                linkage = previous[-2:] == ["extern", '"C"']
                stack.append(0 if linkage else 1)
                boundaries.append(token.end()); depths.append(sum(stack))
            elif value == "}":
                if stack:
                    stack.pop()
                boundaries.append(token.end()); depths.append(sum(stack))
            previous.append(value)
            if len(previous) > 2:
                previous.pop(0)
        for match in simple.finditer(clean):
            literal = bisect_right(literal_starts, match.start()) - 1
            if literal >= 0 and match.start() < literal_ends[literal]:
                continue
            if depths[bisect_right(boundaries, match.start()) - 1] != 0:
                continue
            target, alias = " ".join(match[1].split()), match[2]
            if any(word in target.split() for word in ("struct", "union", "enum", "typedef")):
                continue
            line = clean.count("\n", 0, match.start()) + 1
            row = {"target": target, "source": {"path": name, "line": line},
                   "conditions": list(conditions.get(line, []))}
            if row not in records.setdefault(alias, []):
                records[alias].append(row)
    return records


def resolve_alias(c_type, aliases):
    """Substitute only whole scalar identifier bases; keep qualifiers/stars."""
    source = " ".join((c_type or "").split())
    if "(" in source or ")" in source or "[" in source:
        return source, []
    base_part = source.split("*", 1)[0]
    words = [w for w in base_part.split() if w not in {"const", "volatile", "restrict", "extern", "static", "inline"}]
    if len(words) != 1 or not re.fullmatch(r"[A-Za-z_]\w*", words[0]):
        return source, []
    current, proofs, visited = words[0], [], set()
    while current in aliases and current not in visited:
        visited.add(current)
        facts = aliases[current]
        choices = {normalize_base(f["target"]) for f in facts}
        if len(choices) != 1:
            proofs.append({"alias": current, "status": "PROFILE_DEPENDENT", "declarations": facts})
            return source, proofs
        target = next(iter(choices))
        proofs.append({"alias": current, "status": "SOURCE_ALIAS", "target": target, "declarations": facts})
        current = target
    if current in visited:
        proofs.append({"alias": current, "status": "CYCLIC_ALIAS"})
        return source, proofs
    result = re.sub(r"\b" + re.escape(words[0]) + r"\b", lambda _: current, source, count=1)
    return result, proofs


def abi_plan(c_type, component, aliases, parameter=None, callback_shape=None):
    resolved, proof = resolve_alias(c_type, aliases)
    # The canonical callback flag identifies a callback-bearing declaration.
    # A separately resolved shape distinguishes values from pointer cells.
    result = classify_c_type(resolved, component=component, parameter=parameter,
                             callback_shape=callback_shape)
    result["source_c_type"] = c_type
    result["c_spelling"] = c_type or ""
    result["resolved_spelling"] = resolved
    if proof:
        result["typedef_provenance"] = proof
    if any(p["status"] != "SOURCE_ALIAS" for p in proof):
        result["requirements"].append("select one source typedef branch before native lowering")
    return result


def lmx_names(parameters):
    """All formals have a prefix, preventing collision with LMX receivers."""
    used, result = set(), []
    for i, parameter in enumerate(parameters):
        value = "arg_" + catalog.ident(parameter.get("name") or str(i))
        if value in used:
            value += "_" + str(i)
        used.add(value)
        result.append(value)
    return result


def semantic_model(parameter, primary):
    # Keep the independently reviewed domain mapping. The ABI descriptor is a
    # separate fact: a Buffer model does not assert char*/float* equivalence.
    model, converter, requirement = catalog.arg_model(parameter, primary)
    return {"lmx_type": model, "converter": converter, "requirement": requirement}


def type_requirement(abi, semantic):
    # Numeric backend objects and reviewed semantic resource identifiers must
    # not be downgraded to arbitrary C integers. Pointers without such evidence
    # retain an exact declarator model rather than a guessed Buffer/Resource.
    if semantic["converter"] in {"native_resource_id", "native_resource_output", "native_resource_vector", "mpi_resource", "hdf5_resource"}:
        return semantic["lmx_type"]
    if abi["kind"] in {"pointer", "array"} and semantic["converter"] in {"decimal_backend", "bigint_backend", "real_backend", "complex_buffer"}:
        return semantic["lmx_type"]
    return abi["lmx_type"]


def pointer_contract(abi):
    return (abi["kind"] in {"pointer", "pointer_to_array", "array", "callback"}
            or abi.get("pointer_depth") is None or bool(abi.get("pointer_depth"))
            or bool(abi.get("array_bounds")))


def parameter_contract(entry):
    return catalog.parameter_contract(entry)


def adapter_route(entry):
    """Derive executable targets from the C census, never from edited plans."""
    callable_ = catalog.is_callable(entry)
    direct = callable_ and catalog.direct_scalar(entry)
    prepared = catalog.method_path(entry) if callable_ else ""
    return {"callable": callable_,
            "adapter_mode": "direct_scalar" if direct else "typed_prepared_gate" if callable_ else "metadata_only",
            "binding_path": prepared if direct else "C99Typed_" + entry["id"] + "\\invoke" if callable_ else "",
            "prepared_binding_path": prepared,
            "c_gate": "c." + ((entry.get("abi_symbol") or entry["name"]) if direct else catalog.shim_name(entry)) if callable_ else ""}


def declaration_profile(entry, placement):
    callable_ = catalog.is_callable(entry)
    direct = callable_ and catalog.direct_scalar(entry)
    disposition = entry.get("ffi_disposition", "")
    unavailable = (disposition == "unimplemented_declaration_contract"
                   or entry.get("availability", "").startswith(("outside_selected_", "not_built_"))
                   or entry.get("availability") in {"unimplemented", "declared_unimplemented", "application_implementation_required"})
    # An unavailable function remains unavailable when publication is also
    # disabled (NNabla's selected implementation set is one example). Callback
    # typedefs and metadata-only macros still have no candidate call gate.
    function = entry["classification"] in {"function", "static_inline", "static_header_function", "generated_function", "platform_function"}
    status = "UNAVAILABLE_IN_SELECTED_PROFILE" if unavailable and (callable_ or function) else "METADATA_ONLY" if not callable_ else "DIRECT_SCALAR_DRAFT_NOT_RUN" if direct else "TYPED_ADAPTER_DRAFT_NOT_RUN"
    parameter_kind = parameter_contract(entry)
    return {"classification": entry["classification"], "availability": entry.get("availability", ""),
            "conditions": entry.get("conditions", []), "variant_count": entry.get("variant_count", 1),
            "ffi_disposition": disposition, "canonical_header": entry.get("canonical_header", ""),
            "targets": entry.get("targets", []), "abi_symbol": entry.get("abi_symbol", entry["name"]),
            "parameter_contract": parameter_kind,
            "unresolved": bool(entry.get("unresolved")), "status": status,
            "package": placement["package"], "primary_model": placement["primaryModel"],
            "native_gate_status": "REFUSE_UNTIL_FULL_PROTOTYPE_OR_DEFINITION" if parameter_kind == "UNSPECIFIED_C99_REQUIRES_DEFINITION" else "REQUIRES_DECLARATION_PROFILE_AND_OPERATION_REVIEW" if callable_ else "NO_CALL_GATE"}


def plan_contract_errors(plan, source, placement):
    """Check the executable route/admission as well as declaration spelling.

    A stale plan must not redirect a facade to a different prepared entry or
    restore a formerly direct call after its source profile was withdrawn.
    Retained typedef and ABI evidence is not recomputed without source headers.
    """
    errors = []
    for key, source_key in (("symbol", "name"), ("signature", "signature"),
                            ("source", "source"), ("component", "component")):
        if plan.get(key) != source.get(source_key, ""):
            errors.append("plan/census mismatch in " + key)
    for key, expected in adapter_route(source).items():
        if plan.get(key) != expected:
            errors.append("plan/census route mismatch in " + key)
    expected_profile = declaration_profile(source, placement)
    for key, expected in expected_profile.items():
        if plan.get("profile", {}).get(key) != expected:
            errors.append("plan/census profile mismatch in " + key)
    for key in ("classification", "availability", "conditions", "variant_count", "status"):
        if plan.get(key) != expected_profile[key]:
            errors.append("plan/census mismatch in " + key)
    source_parameters = source.get("parameters", [])
    if len(plan.get("parameters", [])) != len(source_parameters):
        errors.append("plan/census arity mismatch")
    for i, (parameter, src) in enumerate(zip(plan.get("parameters", []), source_parameters)):
        expected_flags = {k: src[k] for k in SOURCE_PARAMETER_FLAGS if k in src}
        if (parameter.get("position") != i or parameter.get("c_name") != src.get("name", "")
                or parameter.get("c_type") != src.get("c_type")
                or parameter.get("declaration") != src.get("declaration", "")
                or parameter.get("source_flags") != expected_flags):
            errors.append("plan/census parameter mismatch at " + str(i))
    names = [p.get("lmx_name", "") for p in plan.get("parameters", [])]
    if (len(set(names)) != len(names)
            or any(not re.fullmatch(r"[A-Za-z_]\w*", name) or name in {"context", "request"} for name in names)):
        errors.append("invalid or colliding typed formal name")
    if plan.get("return", {}).get("c_type") != source.get("return_type"):
        errors.append("plan/census return declaration mismatch")
    return errors


def callback_slot_facts(entry, placement, callback_entries, aliases=None, project=None):
    """Small source evidence passed to the type classifier, without ABI guesses.

    The declarator resolver is imported lazily: it also uses make_plan for
    callback argument descriptions, but those calls do not recurse into here.
    """
    from signature_callbacks import callback_slots
    facts = {}
    for slot in callback_slots(entry, placement, callback_entries, aliases, project):
        facts[slot["position"]] = {
            "slot_kind": slot["slot_kind"], "indirection": slot["indirection"],
            "target_catalog_id": slot.get("target_catalog_id"),
            "source": slot["source"], "reasons": slot["reasons"],
            "contracts": [{key: contract.get(key) for key in
                ("catalog_id", "symbol", "source", "c_signature", "pointer_depth",
                 "array_suffix", "prototype_kind", "calling_convention")}
                for contract in slot["contracts"]]}
    return facts


def make_plan(entry, placement, aliases, callback_shapes=None):
    parameters, names = [], lmx_names(entry.get("parameters", []))
    for i, (source, name) in enumerate(zip(entry.get("parameters", []), names)):
        abi = abi_plan(source.get("c_type"), entry["component"], aliases, source,
                       (callback_shapes or {}).get(i))
        semantic = semantic_model(source, placement["primaryModel"])
        if semantic["converter"] == "callback_trampoline" and abi["kind"] != "callback":
            semantic = {"lmx_type": abi["lmx_type"], "converter": abi["conversion"],
                        "requirement": "exact declarator overrides historical pointer-star callback heuristic"}
        abi["lmx_type"] = type_requirement(abi, semantic)
        pointerlike = pointer_contract(abi)
        requirements = []
        if pointerlike:
            requirements += ["API documentation must establish direction, nullability, extent and retention; names alone are not proof"]
        if source.get("semantic_role"):
            requirements.append("preserve source semantic role: " + source["semantic_role"])
        parameters.append({"position": i, "c_name": source.get("name", ""), "lmx_name": name,
            "declaration": source.get("declaration", ""), "c_type": source.get("c_type"),
            "lmx_type": abi["lmx_type"], "abi": abi,
            "direction": "contract_required" if pointerlike else "value",
            "semantic_model": semantic, "requirements": requirements,
            "source_flags": {k: source[k] for k in SOURCE_PARAMETER_FLAGS if k in source}})
    ret_abi = abi_plan(entry.get("return_type"), entry["component"], aliases)
    ret_model = semantic_model({"c_type": entry.get("return_type")}, placement["primaryModel"])
    if ret_model["converter"] == "callback_trampoline" and ret_abi["kind"] != "callback":
        ret_model = {"lmx_type": ret_abi["lmx_type"], "converter": ret_abi["conversion"],
                     "requirement": "exact declarator overrides historical pointer-star callback heuristic"}
    ret_abi["lmx_type"] = type_requirement(ret_abi, ret_model)
    route = adapter_route(entry)
    callable_, direct = route["callable"], route["adapter_mode"] == "direct_scalar"
    requirements = ["actual selected header/ABI/build profile must admit this exact declaration"]
    parameter_kind = parameter_contract(entry)
    if parameter_kind == "UNSPECIFIED_C99_REQUIRES_DEFINITION":
        requirements.append("PRODUCTION ADMISSION REFUSED until a full prototype or implementation definition proves the argument contract; C99 f() does not establish zero arity and the zero-formal draft is not evidence")
    if callable_:
        requirements += ["native entry effects, error conventions and owner/resource lifecycle require operation review"]
        if not direct:
            requirements += ["BridgeLower open/finish/release must be implemented and selected native shim enabled"]
    if entry.get("unresolved"):
        requirements.append("resolve ambiguous source declaration before compiling native gate")
    if entry.get("variant_count", 1) != 1:
        requirements.append("select one compatible declaration variant from canonical source entry")
    if any(p["abi"]["kind"] == "variadic" for p in parameters):
        requirements.append("bind a finite typed varargs specialization with C default promotions")
    profile = declaration_profile(entry, placement)
    return {"format": FORMAT, "id": entry["id"], "component": entry["component"],
        "symbol": entry["name"], "signature": entry.get("signature", ""), "source": entry["source"],
        **route, "status": profile["status"], "parameters": parameters,
        "return": {"c_type": entry.get("return_type"), "lmx_type": ret_abi["lmx_type"], "abi": ret_abi,
                   "semantic_model": ret_model, "requirements": ["native return status is not automatically bridge success", "borrowed/owned pointer results require copy/transfer and exact release policy"] if pointer_contract(ret_abi) else []},
        "profile": profile, "blockers": requirements,
        "classification": profile["classification"], "availability": profile["availability"],
        "conditions": profile["conditions"], "variant_count": profile["variant_count"]}


class Pool:
    def __init__(self):
        self.rows, self.keys = [], {}

    def add(self, value):
        key = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        if key not in self.keys:
            self.keys[key] = len(self.rows)
            self.rows.append(value)
        return self.keys[key]


def encode_component(component, plans):
    tables = {name: Pool() for name in PREFIXES}
    entries = []
    for plan in plans:
        arguments = []
        for p in plan["parameters"]:
            row = (p["c_name"], p["lmx_name"], p["declaration"], tables["Types"].add(catalog.pack(p["abi"])),
                   p["direction"], catalog.pack(p["semantic_model"]), tuple(p["requirements"]), catalog.pack(p["source_flags"]))
            arguments.append(tables["Parameters"].add(row))
        ret = plan["return"]
        result = tables["Returns"].add((tables["Types"].add(catalog.pack(ret["abi"])), catalog.pack(ret["semantic_model"]), tuple(ret["requirements"])))
        profile = tables["Profiles"].add(catalog.pack(plan["profile"]))
        entries.append((plan["id"], (plan["symbol"], plan["signature"], plan["source"]["path"], plan["source"]["line"],
            int(plan["callable"]), plan["adapter_mode"], plan["binding_path"], plan["prepared_binding_path"], plan["c_gate"],
            tuple(arguments), result, profile, tuple(plan["blockers"]))))
    lines = ["# Generated typed drafts; source signatures stay in ../catalog/. No runtime claim.",
             "# Canonical DATA for tools/build_adapter_drafts.py; all pools use chunks of 32.",
             "C99AdapterPlans_" + component.ci + ":",
             "    []char: format " + catalog.q(FORMAT), "    []char: component " + catalog.q(component.cid),
             "    int: tableChunkSize 32", "    Columns:"]
    lines += ["        @: " + name + " " + catalog.native(value) for name, value in TABLE_COLUMNS.items()]
    for name, pool in tables.items():
        lines += ["    ---", "    " + name + ":"]
        lines += ["        @: " + PREFIXES[name] + str(i // CHUNK) + " " + catalog.native(tuple(pool.rows[i:i+CHUNK])) for i in range(0, len(pool.rows), CHUNK)]
    lines += ["    ---", "    Entries:"]
    lines += ["        @: " + eid + " " + catalog.native(value) for eid, value in entries]
    return "\n".join(lines) + "\n"


def _read_component(path):
    tables, rows, component, table = {name: [] for name in PREFIXES}, [], None, None
    format_, chunk_size, columns, sections, identities = None, None, set(), set(), set()
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.fullmatch(r"    \[\]char: format (.*)", line)
        if m:
            if format_ is not None:
                raise ValueError("Duplicate adapter plan format: " + str(path))
            format_ = catalog.NativeReader(m[1]).read()
        m = re.fullmatch(r"    int: tableChunkSize (.*)", line)
        if m:
            if chunk_size is not None:
                raise ValueError("Duplicate adapter plan chunk size: " + str(path))
            chunk_size = catalog.NativeReader(m[1]).read()
        m = re.fullmatch(r"    \[\]char: component (.*)", line)
        if m:
            if component is not None:
                raise ValueError("Duplicate adapter plan component: " + str(path))
            component = catalog.NativeReader(m[1]).read()
        m = re.fullmatch(r"    ([A-Za-z]+):", line)
        if m:
            table = m[1]
            if table not in set(TABLE_COLUMNS) | {"Columns"} or table in sections:
                raise ValueError("Unknown or duplicate adapter plan section: " + str(path))
            sections.add(table)
            continue
        m = re.fullmatch(r"        @: (\w+) (.*)", line)
        if not m:
            continue
        value = catalog.NativeReader(m[2]).read()
        if table == "Columns":
            if m[1] not in TABLE_COLUMNS or m[1] in columns or value != TABLE_COLUMNS[m[1]]:
                raise ValueError("Unknown adapter plan column schema: " + str(path))
            columns.add(m[1])
        elif table in tables:
            if m[1] != PREFIXES[table] + str(len(tables[table]) // CHUNK) or len(tables[table]) % CHUNK or not 1 <= len(value) <= CHUNK:
                raise ValueError("Noncontiguous adapter plan pool: " + str(path))
            tables[table].extend(value)
        elif table == "Entries":
            if m[1] in identities:
                raise ValueError("Duplicate adapter plan identity: " + m[1])
            identities.add(m[1])
            rows.append((m[1], value))
    if not component:
        raise ValueError("Missing component: " + str(path))
    if (format_ != FORMAT or chunk_size != CHUNK or columns != set(TABLE_COLUMNS)
            or sections != set(TABLE_COLUMNS) | {"Columns"}):
        raise ValueError("Incomplete or unsupported adapter plan schema: " + str(path))

    def get(table_name, index):
        # Python's negative indexing must never turn a malformed foreign key
        # into a valid but unrelated parameter, return type or admission row.
        if type(index) is not int or not 0 <= index < len(tables[table_name]):
            raise ValueError("Invalid " + table_name + " reference " + repr(index) + ": " + str(path))
        return tables[table_name][index]

    for eid, row in rows:
        symbol, signature, source_path, source_line, callable_, mode, binding, prepared, gate, indices, ret_index, profile_index, blockers = row
        if type(callable_) is not int or callable_ not in (0, 1):
            raise ValueError("Invalid callable flag: " + eid)
        parameters = []
        for i, index in enumerate(indices):
            name, lmx_name, declaration, type_index, direction, semantic, requirements, flags = get("Parameters", index)
            abi = catalog.unpack(get("Types", type_index))
            parameters.append({"position": i, "c_name": name, "lmx_name": lmx_name, "declaration": declaration,
                "c_type": abi["source_c_type"], "lmx_type": abi["lmx_type"], "abi": abi,
                "direction": direction, "semantic_model": catalog.unpack(semantic), "requirements": list(requirements), "source_flags": catalog.unpack(flags)})
        type_index, semantic, requirements = get("Returns", ret_index)
        abi = catalog.unpack(get("Types", type_index))
        profile = catalog.unpack(get("Profiles", profile_index))
        yield {"format": FORMAT, "id": eid, "component": component, "symbol": symbol, "signature": signature,
            "source": {"path": source_path, "line": source_line}, "callable": bool(callable_), "adapter_mode": mode,
            "binding_path": binding, "prepared_binding_path": prepared, "c_gate": gate, "status": profile["status"],
            "parameters": parameters,
            "return": {"c_type": abi["source_c_type"], "lmx_type": abi["lmx_type"], "abi": abi, "semantic_model": catalog.unpack(semantic), "requirements": list(requirements)},
            "profile": profile, "blockers": list(blockers), "classification": profile["classification"],
            "availability": profile["availability"], "conditions": profile["conditions"], "variant_count": profile["variant_count"]}


def iterate_adapter_plans(root):
    """Read all typed plans from primary LMX DATA, independent of JSON exports."""
    root = Path(root)
    for path in sorted((root / "adapter_plans").glob("*.lmx")):
        yield from _read_component(path)


def typed_facades(plans):
    lines = []
    for p in plans:
        if p["adapter_mode"] != "typed_prepared_gate":
            continue
        names = [a["lmx_name"] for a in p["parameters"]]
        occupied = set(names) | {"context", "request"}
        vector = "argumentsVector"
        while vector in occupied:
            vector += "_"
        lines += ["", "# " + p["id"] + " | " + p["symbol"] + " | " + p["status"], "C99Typed_" + p["id"] + ":",
                  "    @: context"]
        for arg in p["parameters"]:
            typ = arg["lmx_type"]
            # Missing/unspecified C return types never become an invented void
            # parameter. Their unresolved descriptor retains the source text.
            if typ == "void":
                typ = "@BridgeAbi\\NativeValue"
            lines += ["    " + typ + ": " + arg["lmx_name"]]
        # An explicit field-stream collector preserves zero and singleton
        # arities. Ordinary value transport materializes typed value records;
        # physical Structure slots must never receive scalar payloads or
        # untagged addresses of native CODE locals.
        collector = "(copy(())" + "".join("; " + name for name in names) + ")"
        lines += ["    required: " + " ".join(["context"] + names), "    return: @BridgeData\\CallResult", "    invoke:",
                  "        throws: BridgeLowerError",
                  "        @: " + vector + " " + collector]
        lines += ["        @: request BridgeDraftRequest\\make(context := context; arguments := " + vector + "; expectedArity := " + str(len(names)) + ")",
                  "        return: " + p["prepared_binding_path"] + "(request := request)"]
    return "\n".join(lines) + "\n"


REQUEST_LMX = r'''# Ordinary LMX CODE shared by every generated typed facade.
# Native materialisation, pinning and release stay in BridgeLower; no raw pointer
# is accepted here and no live Resource/Callback graph is deep-copied.
BridgeDraftRequest:
    @: context
    []@: arguments
    size_t: expectedArity
    required: context arguments expectedArity
    return: @BridgeData\CallRequest
    make:
        throws: BridgeLowerError
        if: length(arguments) != expectedArity
            throw: BridgeLowerError(3; "Adapter argument count differs from its exact declaration")
        ---
        @: result (merge(@BridgeData\CallRequest; ()))
        result\context := context
        sys\resize(result\arguments; length(arguments))
        result\arguments := arguments
        return: result
'''


def generate(root, project):
    components, _ = catalog.read_catalog(root)
    missing_headers = sorted({name for c in components for name in c.info.get("headers", ())
                              if not (project / name).is_file()})
    if missing_headers:
        raise FileNotFoundError(
            "Full plan generation needs every pinned source header; "
            + str(len(missing_headers)) + " are absent. Restore the matching third_party tree "
            "or use --bindings-only to preserve existing typed plans. First missing: "
            + missing_headers[0])
    counts = Counter()
    abi_counts, statuses, parameter_contracts, scalar_alias_count = Counter(), Counter(), Counter(), 0
    component_reports, all_ids, callable_ids, gate_names, binding_paths = [], set(), set(), set(), set()
    for component in components:
        aliases = scalar_aliases(component, project)
        scalar_alias_count += len(aliases)
        plans = []
        decoded = [component.decode_entry(eid, row) for eid, row in component.entries.items()]
        callback_entries = {entry["id"]: (entry, placement) for entry, placement in decoded
                            if entry["classification"] == "callback"}
        for eid, row in component.entries.items():
            entry, placement = component.decode_entry(eid, row)
            shapes = callback_slot_facts(entry, placement, callback_entries, aliases, project)
            p = make_plan(entry, placement, aliases, shapes)
            if eid in all_ids:
                raise ValueError("Duplicate catalogue identity: " + eid)
            all_ids.add(eid)
            if p["callable"]:
                callable_ids.add(eid)
                if p["binding_path"] in binding_paths:
                    raise ValueError("Duplicate typed binding: " + p["binding_path"])
                binding_paths.add(p["binding_path"])
                gate_names.add(p["c_gate"])
            for a in p["parameters"]:
                abi_counts[a["abi"]["kind"]] += 1
            statuses[p["status"]] += 1
            parameter_contracts[p["profile"]["parameter_contract"]] += 1
            plans.append(p)
        plan_path = root / "adapter_plans" / (component.ci + ".lmx")
        catalog.write(plan_path, encode_component(component, plans))
        readback = list(_read_component(plan_path))
        if readback != plans:
            for before, after in zip(plans, readback):
                if before != after:
                    raise ValueError("Typed plan roundtrip differs: " + before["id"] + " " + repr([(k, before[k], after[k]) for k in before if before[k] != after[k]])[:1000])
            raise ValueError("Typed plan roundtrip length differs")
        # This is one concrete c.* body per callable, plus a typed facade that
        # reuses it. Existing prepared matrix adapters retain their target path.
        text = catalog.binding_text(component) + typed_facades(plans)
        catalog.write(root / "bindings" / (component.ci + ".lm3"), text)
        callable_count = sum(p["callable"] for p in plans)
        counts.update(entries=len(plans), callable=callable_count, parameters=sum(len(p["parameters"]) for p in plans),
                      typed_facades=sum(p["adapter_mode"] == "typed_prepared_gate" for p in plans),
                      direct_scalar=sum(p["adapter_mode"] == "direct_scalar" for p in plans))
        component_reports.append({"component": component.cid, "entries": len(plans), "callables": callable_count,
                                  "source_scalar_aliases": len(aliases), "plan_sha256": hashlib.sha256(plan_path.read_bytes()).hexdigest()})
        reference = root / "reference" / (component.ci + ".md")
        body = reference.read_text()
        marker = "\n## Типизированные черновики 2026-11-29\n"
        body = body.split(marker)[0]
        body += marker + "\n[Планы параметров и результата](../adapter_plans/" + component.ci + ".lmx) описывают все **" + str(len(plans)) + "** записи этого компонента. Для **" + str(callable_count) + "** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.\n"
        reference.write_text(body)
    catalog.write(root / "bridge/typed_request.lmx", REQUEST_LMX)
    publication = root / "publication.lmx"
    text = publication.read_text()
    extra = '    []char: typedMethod "C99Typed_<entry-id>\\\\invoke; direct entries retain directMethod"\n    []char: typedPlans "adapter_plans/*.lmx; c.* body remains in prepared shimMethod"\n'
    if "[]char: typedMethod" not in text:
        text = text.replace('    []char: status ', extra + '    []char: status ', 1)
    publication.write_text(text)
    report = {"format": FORMAT, "status": "ROUNDTRIP_AND_COVERAGE_PASS", "components": len(components),
              "counts": dict(counts), "status_counts": dict(statuses), "parameter_abi_kinds": dict(abi_counts),
              "parameter_contract_counts": dict(parameter_contracts),
              "unique_entries": len(all_ids), "unique_callable_ids": len(callable_ids),
              "unique_binding_paths": len(binding_paths), "unique_c_gate_spellings": len(gate_names),
              "source_scalar_aliases": scalar_alias_count, "component_reports": component_reports,
              "generator_inputs": {p.relative_to(root).as_posix(): digest for p, digest in IMPORTED_INPUT_HASHES.items()},
              "runtime": "NOT_RUN", "native_abi_coverage": "NOT_PROVED_BY_METADATA",
              "limitations": ["complete mapping of pinned source census, not a general C AST or every private implementation helper",
                              "simple alias resolution is source-local; conditional alternatives require actual target selection",
                              "pointer direction/extent/retention are not inferred from names or const alone",
                              "no universal varargs, struct-layout or callback ABI cast", "native operation/error review is still required"]}
    changed_inputs = [str(p) for p, digest in IMPORTED_INPUT_HASHES.items() if hashlib.sha256(p.read_bytes()).hexdigest() != digest]
    if changed_inputs:
        raise RuntimeError("Generator source changed during execution; regenerate after input freeze: " + repr(changed_inputs))
    out = root / "validation/adapter_drafts_20261129.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    summary_path = root / "catalog_summary.json"
    summary = json.loads(summary_path.read_text())
    summary["typed_adapter_drafts"] = {"format": FORMAT, "plans": "adapter_plans/*.lmx",
        "report": "validation/adapter_drafts_20261129.json", "entries": counts["entries"],
        "callable": counts["callable"], "typed_facades": counts["typed_facades"],
        "parameter_declarations": counts["parameters"], "source_scalar_aliases": scalar_alias_count,
        "runtime": "NOT_RUN", "native_status": "per-entry selected-profile review required"}
    summary["generated_bytes"]["adapter_plans"] = sum(p.stat().st_size for p in (root / "adapter_plans").glob("*.lmx"))
    summary["generated_bytes"]["bindings"] = sum(p.stat().st_size for p in (root / "bindings").glob("*.lm3"))
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    return report


def generate_bindings_only(root):
    """Re-emit CODE from unchanged canonical facts and typed LMX plans.

    Documentation snapshots can omit third_party. Reconstructing plans there
    would erase source-local typedef evidence; this mode never reclassifies a
    type or writes a plan. Every plan must match the current C census first.
    """
    components, _ = catalog.read_catalog(root)
    expected_paths = {root / "adapter_plans" / (c.ci + ".lmx") for c in components}
    actual_paths = set((root / "adapter_plans").glob("*.lmx"))
    if actual_paths != expected_paths:
        raise ValueError("Typed plan component set differs from the C census")
    counts, reports, outputs, seen = Counter(), [], [], set()
    input_hashes = dict(IMPORTED_INPUT_HASHES)
    normalizer = Path(catalog.__file__).resolve().parents[2] / "tools/normalize_lmx_closers.py"
    input_hashes[normalizer] = hashlib.sha256(normalizer.read_bytes()).hexdigest()
    schema = root / "catalog/schema.lmx"
    input_hashes[schema] = hashlib.sha256(schema.read_bytes()).hexdigest()
    for component in components:
        plan_path = root / "adapter_plans" / (component.ci + ".lmx")
        census_path = root / "catalog" / (component.ci + ".lmx")
        for path in (plan_path, census_path):
            input_hashes[path] = hashlib.sha256(path.read_bytes()).hexdigest()
        plans = list(_read_component(plan_path))
        if [p["id"] for p in plans] != list(component.entries):
            raise ValueError("Typed plan identities or order differ: " + component.cid)
        for plan in plans:
            eid = plan["id"]
            if eid in seen:
                raise ValueError("Duplicate typed plan identity: " + eid)
            seen.add(eid)
            source, placement = component.decode_entry(eid, component.entries[eid])
            errors = plan_contract_errors(plan, source, placement)
            if errors:
                raise ValueError(eid + ": " + "; ".join(errors))
        target = root / "bindings" / (component.ci + ".lm3")
        text = catalog.binding_text(component) + typed_facades(plans)
        outputs.append((target, text))
        counts.update(entries=len(plans), callable=sum(p["callable"] for p in plans),
                      parameters=sum(len(p["parameters"]) for p in plans),
                      typed_facades=sum(p["adapter_mode"] == "typed_prepared_gate" for p in plans),
                      direct_scalar=sum(p["adapter_mode"] == "direct_scalar" for p in plans))
        reports.append({"component": component.cid, "entries": len(plans),
                        "plan_file": plan_path.relative_to(root).as_posix(),
                        "catalog_file": census_path.relative_to(root).as_posix(),
                        "binding_file": target.relative_to(root).as_posix(),
                        "plan_sha256": input_hashes[plan_path],
                        "catalog_sha256": input_hashes[census_path]})
    # Finish all input checks before replacing any output. The receipt records
    # the exact retained facts, not an unperformed scan of missing headers.
    changed_inputs = [str(p) for p, digest in input_hashes.items()
                      if hashlib.sha256(p.read_bytes()).hexdigest() != digest]
    if changed_inputs:
        raise RuntimeError("Generation input changed: " + repr(changed_inputs))
    for (target, text), row in zip(outputs, reports):
        catalog.write(target, text)
        # write() runs the shared closer normalizer; fingerprint the actual
        # output, not the unnormalized in-memory template.
        row["binding_sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
    request = root / "bridge/typed_request.lmx"
    catalog.write(request, REQUEST_LMX)
    changed_inputs = [str(p) for p, digest in input_hashes.items()
                      if hashlib.sha256(p.read_bytes()).hexdigest() != digest]
    if changed_inputs:
        raise RuntimeError("Generation input changed before receipt: " + repr(changed_inputs))
    report_name = "validation/binding_sources_graph_v6_20261130.json"
    report = {"format": FORMAT, "status": "BINDINGS_REEMITTED_FROM_PRESERVED_PLANS",
              "mode": "bindings-only", "components": len(components), "counts": dict(counts),
              "component_reports": reports,
              "generator_inputs": {p.relative_to(root).as_posix(): digest
                                   for p, digest in IMPORTED_INPUT_HASHES.items()},
              "closer_normalizer": {"file": "../tools/normalize_lmx_closers.py", "sha256": input_hashes[normalizer]},
              "schema_sha256": input_hashes[schema],
              "typed_request_sha256": hashlib.sha256(request.read_bytes()).hexdigest(),
              "typed_plans": "PRESERVED_BYTE_FOR_BYTE", "source_header_scan": "NOT_RUN",
              "runtime": "NOT_RUN", "native_abi_coverage": "NOT_PROVED_BY_METADATA"}
    catalog.write(root / report_name, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    summary_path = root / "catalog_summary.json"
    summary = json.loads(summary_path.read_text())
    summary["generated_bytes"]["bindings"] = sum(p.stat().st_size for p in (root / "bindings").glob("*.lm3"))
    summary["binding_source_revision"] = {"mode": "bindings-only", "report": report_name,
        "typed_plans": "PRESERVED_BYTE_FOR_BYTE", "runtime": "NOT_RUN"}
    catalog.write(summary_path, json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--catalog-root", type=Path, required=True)
    ap.add_argument("--project", type=Path)
    generation = ap.add_mutually_exclusive_group()
    generation.add_argument("--generate", action="store_true")
    generation.add_argument("--bindings-only", action="store_true",
                            help="re-emit CODE using retained typed plans; never rescan headers")
    ap.add_argument("--export-json", type=Path)
    args = ap.parse_args()
    root = args.catalog_root.resolve()
    if args.generate:
        project = args.project.resolve() if args.project else root.parents[1]
        report = generate(root, project)
        print(json.dumps({k: report[k] for k in ("status", "components", "counts", "status_counts", "source_scalar_aliases")}, ensure_ascii=False))
    if args.bindings_only:
        report = generate_bindings_only(root)
        print(json.dumps({k: report[k] for k in ("status", "components", "counts", "typed_plans")}, ensure_ascii=False))
    if args.export_json:
        result = {"format": FORMAT, "primary": "adapter_plans/*.lmx", "runtime": "NOT_RUN", "plans": list(iterate_adapter_plans(root))}
        args.export_json.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")) + "\n")
    if not args.generate and not args.bindings_only and not args.export_json:
        ap.error("choose --generate, --bindings-only or --export-json")


if __name__ == "__main__":
    main()

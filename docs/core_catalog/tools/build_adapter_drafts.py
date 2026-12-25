#!/usr/bin/env python3
"""Grouped native LMX bindings from pinned C declarations.

Source tables and former lowering plans are retained as generation provenance.
Generated methods call ordinary c.* gates, with exact native DATA types and
declaration facts under bindings/native. This tool does not execute LMX, select
a complete C build profile, or establish ABI/link/runtime acceptance.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys

import build_c_catalog as catalog
import extract_inventory as census
import native_bindings
import native_type_resolution
from lmx_declarations import single, single_from_old, metadata_text, metadata_inspection_text
from package_notation import package_path

TYPES_DIR = Path(__file__).resolve().parents[1] / "types"
sys.path.insert(0, str(TYPES_DIR))
from c_abi_types import classify_c_type, normalize_base

INPUT_PATHS = (Path(__file__).resolve(), Path(__file__).resolve().with_name("lmx_declarations.py"), Path(catalog.__file__).resolve(),
               Path(census.__file__).resolve(), TYPES_DIR / "c_abi_types.py",
               Path(__file__).resolve().with_name("signature_callbacks.py"),
               Path(native_bindings.__file__).resolve(),
               Path(native_bindings.type_table.__file__).resolve(),
               native_bindings.type_table.TABLE_PATH,
               Path(native_type_resolution.__file__).resolve(),
               Path(__file__).resolve().with_name("method_help.py"),
               Path(__file__).resolve().with_name("argument_help.py"),
               Path(__file__).resolve().with_name("implementation_help.py"),
               Path(__file__).resolve().with_name("source_implementations.py"),
               Path(__file__).resolve().with_name("source_implementation_namespaces.py"),
               Path(__file__).resolve().parents[1] / "bindings/method_help.ru.json")
ARGUMENT_HELP_SOURCE = Path(__file__).resolve().parents[1] / "bindings/argument_help_sources.json.gz"
if ARGUMENT_HELP_SOURCE.is_file():
    INPUT_PATHS += (ARGUMENT_HELP_SOURCE,)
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


def abi_plan(c_type, component, aliases, parameter=None, callback_shape=None, source_entry=None, project=None):
    normalization = None
    if parameter is not None and source_entry is not None:
        # An already representable spelling (including harmless object-like
        # annotations in an exact C typedef) keeps its existing DATA identity.
        try:
            native_bindings.type_requirement(c_type, component, parameter=True,
                abi={"callback_shape": callback_shape} if callback_shape else None)
        except native_bindings.NativeDeclarationError:
            normalization = native_type_resolution.resolve_parameter(parameter, source_entry, project)
    spelling = normalization["resolved_c_type"] if normalization else c_type
    resolved, proof = resolve_alias(spelling, aliases)
    # The canonical callback flag identifies a callback-bearing declaration.
    # A separately resolved shape distinguishes values from pointer cells.
    result = classify_c_type(resolved, component=component, parameter=parameter,
                             callback_shape=callback_shape)
    result["source_c_type"] = c_type
    result["c_spelling"] = c_type or ""
    result["resolved_spelling"] = resolved
    if normalization:
        result["source_type_resolution"] = normalization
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


# These are names in an ordinary DATA graph. They do not introduce type
# dispatch, a new receiver, or a second signature system.
LIBRARY_NAMES = {"sdl3": "sdl"}
LIBRARY_PREFIXES = {
    "sdl": ("SDL_",), "cephes": ("lmx_cephes_",),
    "libsodium": ("sodium_",), "cglm": ("glm_",),
    "libtommath": ("mp_",), "mpdecimal": ("mpd_",),
    "libssh2": ("libssh2_",), "sqlite3": ("sqlite3_",),
    "jansson": ("json_",), "cjson": ("cJSON_",),
    "zstd": ("ZSTD_",), "lz4": ("LZ4_",), "apr": ("apr_",),
    "apr_util": ("apr_",), "gb": ("gb_",), "libbf": ("bf_",),
    "liquid_dsp": (), "libevent": ("event_",),
}


def library_name(component):
    name = catalog.ident(component.split(":", 1)[-1])
    return LIBRARY_NAMES.get(name, name)


def operation_name(entry):
    library = library_name(entry["component"])
    symbol = entry["name"]
    # Only known, unambiguous prefixes are shortened. Some libraries (lwIP,
    # liquid, cglm) expose prefixed and unprefixed/distinct ABI variants together.
    prefixes = LIBRARY_PREFIXES.get(library, ())
    for prefix in prefixes:
        if symbol.startswith(prefix) and len(symbol) > len(prefix):
            symbol = symbol[len(prefix):]
            break
    name = catalog.ident(symbol)
    if not name or name[0].isdigit():
        name = "op_" + name
    if name in {"return", "required", "parent", "node", "data", "code", "prepared"}:
        name += "_call"
    return name


def word(value):
    name = catalog.ident(value.replace("[]", "array_").replace("@", "ref_"))
    return name or "none"


def short_group(value):
    if len(value) <= 88:
        return value
    return value[:68].rstrip("_") + "_" + hashlib.sha256(value.encode()).hexdigest()[:12]


def facade_data(entry, plan):
    if plan["adapter_mode"] == "direct_scalar":
        fields = [(catalog.SCALAR[catalog.base_type(p["c_type"])], name)
                  for p, name in zip(entry.get("parameters", []), catalog.param_names(entry))]
        ret = catalog.base_type(entry.get("return_type"))
        return fields, None if ret == "void" else catalog.SCALAR[ret]
    fields = [("@", "context")]
    fields += [(p["lmx_type"] if p["lmx_type"] != "void" else "@BridgeAbi\\NativeValue", p["lmx_name"])
               for p in plan["parameters"]]
    return fields, "@BridgeData\\CallResult"


def grouped_route(entry, placement, plan):
    """A deterministic address from the complete, ordered DATA declaration.

    Public labels remain the original formal names. Cosmetic group names never
    participate in matching. In particular double/x and float/xy are DATA paths.
    """
    if not plan["callable"]:
        return {"binding_path": "", "prepared_binding_path": ""}
    fields, result = facade_data(entry, plan)
    typed = plan["adapter_mode"] != "direct_scalar"
    ordinary = fields[1:] if typed else fields
    types = [typ for typ, _ in ordinary]
    category = word(types[0]) if types and len(set(types)) == 1 else "mixed_" + "_".join(map(word, types)) if types else "none"
    if typed:
        category = "context_" + category
    names = [name for _, name in ordinary]
    group = "".join(names) if names and all(len(name) == 1 for name in names) else "_".join(names) or "empty"
    if not typed and (not types or result != types[0]):
        group += "_to_" + word(result or "void")
    prefix = placement["package"] + "\\" + library_name(entry["component"])
    data = prefix + "\\" + short_group(category) + "\\" + short_group(group)
    name = operation_name(entry)
    body = data + "\\" + name
    return {"binding_path": body,
            "prepared_binding_path": prefix + "\\prepared\\" + name if typed else body}


def binding_index(root):
    """Read the compact, generated projection used by links and source checks."""
    return json.loads(gzip.decompress((root / "bindings/index.json.gz").read_bytes()))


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


def plan_contract_errors(plan, source, placement, allow_legacy_routes=False):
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
    route = adapter_route(source)
    canonical_plan = {**plan, "callable": route["callable"], "adapter_mode": route["adapter_mode"]}
    route.update(grouped_route(source, placement, canonical_plan))
    legacy = adapter_route(source)
    for key, expected in route.items():
        if allow_legacy_routes and key in {"binding_path", "prepared_binding_path"} and plan.get(key) == legacy[key]:
            continue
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
                       (callback_shapes or {}).get(i), source_entry=entry)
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
    plan = {"format": FORMAT, "id": entry["id"], "component": entry["component"],
        "symbol": entry["name"], "signature": entry.get("signature", ""), "source": entry["source"],
        **route, "status": profile["status"], "parameters": parameters,
        "return": {"c_type": entry.get("return_type"), "lmx_type": ret_abi["lmx_type"], "abi": ret_abi,
                   "semantic_model": ret_model, "requirements": ["native return status is not automatically bridge success", "borrowed/owned pointer results require copy/transfer and exact release policy"] if pointer_contract(ret_abi) else []},
        "profile": profile, "blockers": requirements,
        "classification": profile["classification"], "availability": profile["availability"],
        "conditions": profile["conditions"], "variant_count": profile["variant_count"]}
    plan.update(grouped_route(entry, placement, plan))
    return plan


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
    return metadata_text("\n".join(lines) + "\n")


def _read_component(path):
    tables, rows, component, table = {name: [] for name in PREFIXES}, [], None, None
    format_, chunk_size, columns, sections, identities = None, None, set(), set(), set()
    for line in metadata_inspection_text(path.read_text(encoding="utf-8")).splitlines():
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
    for path in sorted(catalog.plans_dir(root).glob("*.lmx")):
        yield from _read_component(path)


def grouped_fields(lines):
    """Group adjacent entries of one type in generated DATA, in field order."""
    out = []
    start = 0
    while start < len(lines):
        head, sep, value = lines[start].partition(": ")
        if head == "const":
            head, sep, value = lines[start].rpartition(": ")
        stop = start + 1
        if sep and head != "return":
            while stop < len(lines) and lines[stop].startswith(head + ": "):
                stop += 1
        fields = [line[len(head) + 2:] for line in lines[start:stop]]
        if stop == start + 1:
            out.append(single_from_old(head, value) if sep else lines[start])
        elif all(name.isidentifier() for name in fields):
            out.append(head + ": " + " ".join(fields))
        else:
            out.append(head + ":")
            out.extend("    " + field for field in fields)
        start = stop
    return out


def compact_aliases(lines):
    """Published callable fields remain single declarations."""
    return list(lines)


def alias_rows(text):
    """Keep original coordinates while exposing the type for each grouped reference."""
    prefix = None
    for line in text.splitlines():
        if prefix and line.startswith(prefix[0] + "    "):
            yield prefix[0] + prefix[1] + " " + line.strip()
            continue
        prefix = None
        if line.lstrip().startswith("@") and line.endswith(":"):
            prefix = (line[:len(line) - len(line.lstrip())], line.strip())
            yield ""
        else:
            yield line


def source_locations(text, filename=None):
    """Index a file's fields by logical route without adding a source line.

    The file supplies the first component. The internal index uses a backslash
    between every component, including the implicit first one. Fragments
    without a file (for example extracted DATA) have no implicit prefix.
    """
    stack = [(-1, Path(filename).stem)] if filename else []
    locations = {}
    for number, line in enumerate(alias_rows(text), 1):
        if not line.strip() or line.lstrip().startswith(("#", "---")):
            continue
        indent = len(line) - len(line.lstrip(" "))
        while stack and stack[-1][0] >= indent:
            stack.pop()
        body = line.strip()
        match = re.fullmatch(r"([A-Za-z_]\w*):", body)
        if match:
            path = "\\".join([name for _, name in stack] + [match[1]])
            if path in locations:
                raise ValueError("Duplicate graph path: " + path)
            locations[path] = number
            stack.append((indent, match[1]))
        else:
            match = re.match(r"([A-Za-z_]\w*)\s+:(?![=:])", body) or re.match(r"(?:@[^:]+:\s+|)([A-Za-z_]\w*)(?:\s+::|\s+(?::=\s+)?[A-Za-z_]\w*\\)", body)
            if match:
                path = "\\".join([name for _, name in stack] + [match[1]])
                if path in locations:
                    raise ValueError("Duplicate named reference: " + path)
                locations[path] = number
    return locations


def read_binding_policy(text):
    """Per-method choices override the preferred libraries of their group."""
    from lmx_declarations import inspection_line
    choices, priorities = {}, {"math": ("sdl",)}
    seen_priorities = set()
    for line in text.splitlines():
        line = inspection_line(line)
        match = re.fullmatch(r"    @: (choice|libraryPriority)\d+ (?::= )?(.*)", line)
        if not match:
            continue
        path, value = catalog.NativeReader(match[2]).read()
        if match[1] == "choice":
            if path in choices or not isinstance(value, str):
                raise ValueError("Duplicate or invalid default binding choice: " + str(path))
            choices[path] = value
        else:
            if (path in seen_priorities or not isinstance(value, tuple) or not value or
                    any(not isinstance(name, str) or not re.fullmatch(r"[A-Za-z_]\w*", name) for name in value) or
                    len(set(value)) != len(value)):
                raise ValueError("Duplicate or invalid library priority: " + str(path))
            seen_priorities.add(path)
            priorities[path] = value
    return choices, priorities


def binding_policy_text(choices, priorities):
    lines = ["C99DefaultBindings:"]
    lines += ["    " + single("libraryPriority" + str(i), "@", catalog.native((path, tuple(libraries))))
              for i, (path, libraries) in enumerate(sorted(priorities.items()))]
    lines += ["    " + single("choice" + str(i), "@", catalog.native(row))
              for i, row in enumerate(sorted(choices))]
    return "\n".join(lines) + "\n"


def native_graph_paths(entries):
    """Names occupied by DATA, method bodies and library-local references."""
    paths = set()
    for row in entries.values():
        for field in ("body_path", "alias_path", "signature_path"):
            parts = row[field].split("\\")
            paths.update("\\".join(parts[:i]) for i in range(1, len(parts) + 1))
    return paths


def public_aliases(entries, unavailable, choices, priorities, occupied=None):
    """Keep every library variant and let the short default name select one."""
    occupied = native_graph_paths(entries) if occupied is None else set(occupied)
    groups = defaultdict(list)
    old_defaults = {row.get("default_path") for row in (*entries.values(), *unavailable.values())} - {None, ""}
    documented_defaults = {
        name: target for row in (*entries.values(), *unavailable.values())
        for name, target in row.get("document_routes", {}).items() if target in old_defaults}
    for row in (*entries.values(), *unavailable.values()):
        row["public_path"] = row["alias_path"]
        row["default_path"] = ""
        for key in ("prefixed_path", "prefixed_line", "default_target_path"):
            row.pop(key, None)
    for row in entries.values():
        groups[(row["package"], row["alias_path"].rsplit("\\", 1)[-1])].append(row)
    public_paths, public_names = {}, set()
    for package, name in groups:
        path = package + "\\" + name
        if path in occupied:
            path += "_call"
        if path in occupied or path in public_names:
            raise ValueError("Default alias shadows a graph name: " + path)
        public_paths[(package, name)] = path
        public_names.add(path)

    aliases, owners = {}, {}
    for (package, name), candidates in sorted(groups.items()):
        if len(candidates) < 2:
            continue
        for row in sorted(candidates, key=lambda item: (item["library"], item["id"])):
            path = package + "\\" + row["library"] + "_" + name
            if path in occupied or path in aliases or path in public_names:
                raise ValueError("Library-prefixed alias shadows a graph name: " + path)
            row["prefixed_path"] = path
            aliases[path] = {"id": row["id"], "signature": row["signature_path"],
                             "target": row["body_path"], "kind": "prefixed", "target_kind": "body"}
            owners[path] = row["id"]

    by_route = {}
    for row in (*entries.values(), *unavailable.values()):
        for route in (row["id"], row["alias_path"], row.get("prefixed_path")):
            if route:
                by_route[route] = row
    policy_rows, handled = [], set()
    for (package, name), candidates in sorted(groups.items()):
        public = public_paths[(package, name)]
        handled.add(public)
        selected = by_route.get(choices[public]) if public in choices else None
        if public in choices and (selected is None or selected["package"] != package or
                                  selected["alias_path"].rsplit("\\", 1)[-1] != name):
            raise ValueError("Default no longer belongs to " + public + ": " + choices[public])
        if selected is None:
            preferred = priorities.get(package, ())
            selected = min(candidates, key=lambda row: (
                preferred.index(row["library"]) if row["library"] in preferred else len(preferred),
                0 if row["mode"] == "direct_scalar" else 1, row["library"], row["symbol"], row["id"]))
        selected["default_path"] = selected["public_path"] = public
        owners[public] = selected["id"]
        if selected["id"] in entries:
            target = selected.get("prefixed_path", selected["body_path"])
            selected["default_target_path"] = target
            aliases[public] = {"id": selected["id"], "signature": selected["signature_path"],
                               "target": target, "kind": "default",
                               "target_kind": "reference" if selected.get("prefixed_path") else "body"}
        if len(candidates) > 1 or public in choices:
            policy_rows.append((public, selected["alias_path"]))

    # An unavailable explicit choice remains recorded without a fake alias.
    for public, choice in sorted(choices.items()):
        if public in handled:
            continue
        row = by_route.get(choice)
        if row is None or row["id"] not in unavailable:
            raise ValueError("Default choice has no retained native candidate: " + public + ": " + choice)
        row["default_path"] = row["public_path"] = public
        owners[public] = row["id"]
        policy_rows.append((public, row["alias_path"]))
    for row in (*entries.values(), *unavailable.values()):
        # A changed explicit default transfers only that public name; source
        # IDs, method bodies and all library-qualified routes remain intact.
        document_routes = row.get("document_routes", {})
        row["old_routes"] = sorted(path for path in row.get("old_routes", [])
                                   if document_routes.get(path, path) not in old_defaults
                                   or owners.get(document_routes.get(path, path)) == row["id"])
        if document_routes:
            row["document_routes"] = {
                name: target for name, target in document_routes.items()
                if target not in old_defaults or owners.get(target) == row["id"]}
    records = {**entries, **unavailable}
    for name, target in documented_defaults.items():
        if target in owners:
            records[owners[target]].setdefault("document_routes", {})[name] = target
    return dict(sorted(aliases.items())), sorted(policy_rows)


def alias_source_line(path, alias):
    # A method structure is addressed; a published pointer variable contributes
    # its value. Taking that variable's address would add a pointer level.
    # The index keeps the backslash coordinate. The written line uses one dot
    # at the package root.
    signature = package_path(alias["signature"])
    target = package_path(alias["target"])
    value = target if alias.get("target_kind") == "reference" else "@(" + target + ")"
    return single(path.rsplit("\\", 1)[-1], "@" + signature, value)


def binding_routes(entries, unavailable):
    routes, owners = {}, {}
    for row in (*entries.values(), *unavailable.values()):
        current = {row.get(key) for key in ("body_path", "alias_path", "prefixed_path", "public_path", "default_path")}
        retained = set(row.get("old_routes", [])) | (current - {None, ""})
        # A historical documentation label is tied to an exact recorded route
        # of this source identity. It is not a newly declared runtime alias.
        for name, target in row.get("document_routes", {}).items():
            if not name or target not in retained:
                raise ValueError("Document route is not owned by its retained method: " + row["id"] + ": " + name)
            retained.add(name)
        row["old_routes"] = sorted(retained)
        target = row["body_path"] if row["id"] in entries else row["help_file"] + "#" + row["help_anchor"]
        for path in row["old_routes"]:
            if path in owners and owners[path] != row["id"]:
                raise ValueError("Native public/default route collision: " + path)
            owners[path], routes[path] = row["id"], target
    return dict(sorted(routes.items())), dict(sorted(owners.items()))


def native_data_contract(record):
    """Identify DATA by its registered native requirements, not public names."""
    aliases = {row["name"]: row for row in record.get("native_aliases", record.get("aliases", ()))}

    def requirement(typ, parameter_name=None):
        physical = native_bindings.backend_requirement(record, typ, parameter_name=parameter_name)
        base = (physical or "").lstrip("@")
        alias = aliases.get(base[2:]) if base.startswith("c.") else None
        return (physical, native_bindings.type_table.normalize(alias["source"]) if alias else "",
                alias["role"] if alias else "")

    return (tuple((field["name"], requirement(field["type"], field["name"])) for field in record["data"]),
            requirement(record.get("return")))


def native_grouped_route(entry, placement, native, retained=None):
    library = placement["package"] + "\\" + library_name(entry["component"])
    operation = operation_name(entry)
    contract = native_data_contract(native)
    if retained and native_data_contract(retained) == contract:
        body_path = retained.get("body_path", "")
        if (body_path.startswith(library + "\\") and body_path.endswith("\\" + operation)
                and body_path.rsplit("\\", 1)[0] == retained.get("data_path")):
            tail = body_path[len(library) + 1:]
            return body_path if tail.startswith("case\\") else library + "\\case\\" + tail
    fields = [(p["type"], p["name"]) for p in native["data"]]
    types = [typ for typ, _ in fields]
    category = word(types[0]) if types and len(set(types)) == 1 else "mixed_" + "_".join(map(word, types)) if types else "none"
    local_types = {row["name"] for row in native.get("native_types", {}).get("declarations", ())}
    if category in local_types:
        # A TYPE description is a sibling of adapters, not their ancestor DATA.
        category += "_arguments"
        if category in local_types:
            raise ValueError("Native argument group shadows a type declaration: " + category)
    names = [name for _, name in fields]
    group = "".join(names) if names and all(len(name) == 1 for name in names) else "_".join(names) or "empty"
    if not types or native["return"] != types[0]:
        group += "_to_" + word(native["return"] or "void")
    # A new group may use the same standard LMX TYPE as a different C
    # qualifier/array/callback contract. The native key prevents their DATA
    # registrations from being merged; existing retained routes stay stable.
    native_key = hashlib.sha256(json.dumps(contract, separators=(",", ":")).encode()).hexdigest()[:12]
    group += "_native_" + native_key
    data = library + "\\case\\" + short_group(category) + "\\" + short_group(group)
    return data + "\\" + operation


def retained_native(entry, previous):
    """Reuse a captured C contract for a syntax-only adapter projection.

    A bindings-only run must not resolve headers, aliases or implementations
    again. Identity, the original declaration and every parameter mapping still
    have to match the retained catalogue before its native facts can be reused.
    """
    if not previous or any(previous.get(key) != value for key, value in (
            ("id", entry["id"]), ("component", entry["component"]),
            ("symbol", entry["name"]), ("source", entry["source"]),
            ("source_signature", entry.get("signature", "")))):
        raise ValueError("Retained native contract does not match source declaration: " + entry["id"])
    data, mappings = previous["data"], previous["parameter_mapping"]
    if len(data) != len(mappings) or any(field["name"] != mapping["name"]
                                       for field, mapping in zip(data, mappings)):
        raise ValueError("Retained native DATA mapping is incomplete: " + entry["id"])
    keys = ("return", "native_types", "native_gate", "native_symbol", "native_header",
            "native_status", "native_prototype", "native_resolution", "native_return_source",
            "native_implementation", "native_build_requirements", "requirements", "mode")
    result = {key: previous[key] for key in keys}
    result["type_resolution"] = previous.get("type_resolution", {})
    result["aliases"] = previous["native_aliases"]
    result["data"] = [dict(field, c_name=mapping["c_name"], c_type=mapping["c_type"])
                      for field, mapping in zip(data, mappings)]
    return result


def render_package(value, headers):
    """Emit fields directly in the file. Both binding publishers use this."""
    lines = ["include: " + catalog.q(h) for h in sorted(headers)] + [""]

    def fields(current, depth):
        indent = "    " * depth
        lines.extend(indent + field for field in grouped_fields(current["data"] or []))
        lines.extend(indent + code for code in current["code"] or [])
        for name, child in sorted(current["children"].items()):
            lines.extend(indent + comment for comment in child["before"])
            lines.append(indent + name + ":")
            fields(child, depth + 1)
        lines.extend(indent + line for line in compact_aliases(current["after"]))

    fields(value, 0)
    return catalog.explicit_cuts("\n".join(lines) + "\n")


def grouped_sources(root, components, plans_by_component, project=None, *, retained_only=False):
    """One ordinary native wrapper per admitted fixed source declaration."""
    from method_help import MethodHelp, RetainedMethodHelp, enrich_binding_contracts
    project = project if project is not None else root.parents[1]
    help_renderer = (RetainedMethodHelp(project, root, components) if retained_only
                     else MethodHelp(project, root))

    def node():
        return {"children": {}, "data": None, "code": None, "before": [], "after": []}

    tree = node()
    def at(path):
        current = tree
        for name in path.split("\\"):
            current = current["children"].setdefault(name, node())
        return current

    index, unavailable, shapes = {}, {}, {}
    aliases, headers = defaultdict(dict), defaultdict(set)
    old_routes, legacy_paths, native_records = {}, {}, defaultdict(list)
    previous = binding_index(root) if (root / "bindings/index.json.gz").exists() else {}
    previous_entries = {**previous.get("entries", {}), **previous.get("unavailable", {})}
    for component in components:
        for plan in plans_by_component[component.ci]:
            if not plan["callable"]:
                continue
            entry, placement = component.decode_entry(plan["id"], component.entries[plan["id"]])
            previous_row = previous_entries.get(plan["id"], {})
            native = (retained_native(entry, previous_row) if retained_only
                      else native_bindings.describe(entry, plan))
            native_path = None if native["requirements"] else native_grouped_route(entry, placement, native, previous_row)
            package, library = placement["package"], library_name(component.cid)
            library_path = package + "\\" + library
            method = operation_name(entry)
            old = adapter_route(entry)
            old_grouped = grouped_route(entry, placement, plan)
            previous_paths = sorted({p for p in (
                *previous_row.get("old_routes", []), old["binding_path"], old["prepared_binding_path"],
                old_grouped["binding_path"], old_grouped["prepared_binding_path"],
                previous_row.get("body_path"), previous_row.get("prepared_binding_path"),
                previous_row.get("alias_path"), previous_row.get("public_path"),
                library_path + "\\" + method, native_path) if p})
            record = {"id": plan["id"], "component": component.cid, "symbol": entry["name"],
                "package": package, "library": library, "library_path": library_path,
                "source": entry["source"], "source_signature": entry.get("signature", ""),
                "conditions": entry.get("conditions", []), "targets": entry.get("targets", []),
                "availability": entry.get("availability", ""),
                "native_gate": native["native_gate"], "native_symbol": native["native_symbol"],
                "native_header": native["native_header"], "native_status": native["native_status"],
                "native_prototype": native["native_prototype"],
                "native_resolution": native["native_resolution"],
                "native_return_source": native["native_return_source"],
                "native_implementation": native["native_implementation"],
                "native_build_requirements": native["native_build_requirements"],
                "native_aliases": native["aliases"], "native_facts": "bindings/native/" + component.ci + ".lmx",
                "native_types": native["native_types"],
                "type_resolution": native["type_resolution"],
                "requirements": native["requirements"], "mode": native["mode"],
                "data": [{"name": f["name"], "type": f["type"]} for f in native["data"]],
                "parameter_mapping": [{"name": f["name"], "c_name": f["c_name"], "c_type": f["c_type"]} for f in native["data"]],
                "return": native["return"], "old_routes": previous_paths,
                "old_adapter_file": previous_row.get("old_adapter_file", previous_row.get("adapter_file", "bindings/" + package.split("\\")[0] + ".lm2")),
                "help_file": "bindings/help/" + component.ci + ".md",
                "help_anchor": "method-" + plan["id"]}
            if retained_only and "type_resolution" not in previous_row:
                record.pop("type_resolution", None)
            if previous_row.get("document_routes"):
                record["document_routes"] = dict(previous_row["document_routes"])
            native_records[component.cid].append(record)
            for path in previous_paths:
                # Shared default names appear only on their selected record.
                if path in legacy_paths and legacy_paths[path] != plan["id"]:
                    raise ValueError("Legacy native route collision: " + path)
                legacy_paths[path] = plan["id"]
            if native["requirements"]:
                for key in ("adapter_file", "body_path", "data_path", "alias_path", "public_path", "default_path", "prepared_binding_path"):
                    record[key] = previous_row.get(key, "")
                record["adapter_file"] = record["adapter_file"] or record["old_adapter_file"]
                record["alias_path"] = record["alias_path"] or library_path + "\\" + method
                record["public_path"] = record["public_path"] or record["alias_path"]
                record["body_path"] = record["body_path"] or old_grouped["binding_path"]
                record["prepared_binding_path"] = record["prepared_binding_path"] or old_grouped["prepared_binding_path"]
                record["mode"] = "source_requirements"
                unavailable[record["id"]] = record
                help_renderer.add_unavailable(entry, record)
                target = record["help_file"] + "#" + record["help_anchor"]
                old_routes.update({path: target for path in previous_paths})
                continue
            body_path = native_path
            data_path, method = body_path.rsplit("\\", 1)
            fields = [(f["type"], f["name"]) for f in native["data"]]
            shape = (tuple(fields), native["return"], native_data_contract(native))
            if data_path in shapes and shapes[data_path] != shape:
                raise ValueError("Different native DATA collide: " + data_path)
            shapes[data_path] = shape
            at(data_path)["data"] = [typ + ": " + name for typ, name in fields] + (["return: " + native["return"]] if native["return"] else [])
            body = at(body_path)
            if body["code"] is not None:
                raise ValueError("Native methods collide: " + body_path)
            body["code"] = [native_bindings.native_call_text(native)]
            tail = data_path[len(library_path) + 1:]
            signature_name = short_group(("SDL" if library == "sdl" else library) + "_" + tail.replace("\\", "_"))
            signature_path = library_path + "\\" + signature_name
            if previous_row.get("signature_path", "").rsplit("\\", 1)[0] == library_path:
                signature_path = previous_row["signature_path"]
            alias_path = library_path + "\\" + method
            if method in aliases[library_path]:
                raise ValueError("Library aliases collide: " + alias_path)
            aliases[library_path][method] = (signature_path, body_path)
            record.update(adapter_file="bindings/" + package.split("\\")[0] + ".lm2",
                          data_path=data_path, body_path=body_path, alias_path=alias_path,
                          signature_path=signature_path, prepared_binding_path=body_path,
                          public_path=alias_path, default_path=previous_row.get("default_path", ""))
            body["before"] = help_renderer.comment_lines(entry, record)
            index[plan["id"]] = record
            headers[package.split("\\")[0]].add("lmx_native/" + component.ci + ".h")
            old_routes.update({path: body_path for path in previous_paths})

    type_definitions = native_bindings.library_type_definitions([*index.values(), *unavailable.values()])
    for library_path, definitions in sorted(type_definitions.items()):
        for name, declaration in sorted(definitions.items()):
            target = at(library_path + "\\" + name)
            if target["data"] is not None or target["code"] is not None or target["children"]:
                raise ValueError("Native type declaration shadows DATA/CODE: " + library_path + "\\" + name)
            target["data"] = native_bindings.type_declaration_fields(declaration)

    for library_path, methods in sorted(aliases.items()):
        target = at(library_path)
        signatures = {}
        for signature_path, body_path in methods.values():
            data_path = body_path.rsplit("\\", 1)[0]
            if signature_path in signatures and signatures[signature_path] != data_path:
                raise ValueError("Signature name collision: " + signature_path)
            signatures[signature_path] = data_path
        for signature_path, data_path in sorted(signatures.items()):
            target["after"].append(signature_path.rsplit("\\", 1)[1] + " :: " + package_path(data_path))
        for name, (signature_path, body_path) in sorted(methods.items()):
            if name in target["children"]:
                raise ValueError("Alias shadows native DATA group: " + library_path + "\\" + name)
            target["after"].append(single(name, "@" + signature_path.rsplit("\\", 1)[1], "@(" + package_path(body_path) + ")"))

    policy_path = root / "bindings/defaults.lmx"
    if not policy_path.exists():
        policy_path = root / "default_bindings.lmx"
    choices, priorities = read_binding_policy(policy_path.read_text() if policy_path.exists() else "")
    occupied = native_graph_paths(index) | {path + "\\" + name for path, definitions in type_definitions.items() for name in definitions}
    package_aliases, policy_rows = public_aliases(index, unavailable, choices, priorities, occupied)
    for path, alias in package_aliases.items():
        at(path.rsplit("\\", 1)[0])["after"].append(alias_source_line(path, alias))
    old_routes, legacy_paths = binding_routes(index, unavailable)

    outputs = {}
    for top, value in sorted(tree["children"].items()):
        text = render_package(value, headers[top])
        filename = "bindings/" + top + ".lm2"
        outputs[filename] = text
        locations = source_locations(text, filename)
        for row in index.values():
            if row["adapter_file"] != filename:
                continue
            for field, key in (("body_line", "body_path"), ("data_line", "data_path"),
                               ("alias_line", "alias_path"), ("public_line", "public_path"),
                               ("library_line", "library_path"), ("prepared_line", "prepared_binding_path"),
                               ("prefixed_line", "prefixed_path")):
                if row.get(key):
                    row[field] = locations[row[key]]
    for component, records in native_records.items():
        outputs["bindings/native/" + catalog.ident(component) + ".lmx"] = native_bindings.facts_text(component, records)
    outputs["bindings/defaults.lmx"] = binding_policy_text(policy_rows, priorities)
    help_renderer.records = enrich_binding_contracts(help_renderer.records,
                                                    {"entries": index, "unavailable": unavailable})
    outputs.update(help_renderer.output_files())
    projection = {**previous, "format": "lmx.native-bindings.v2", "entries": index, "unavailable": unavailable,
                  "old_routes": old_routes, "legacy_paths": legacy_paths,
                  "generated_files": {name: hashlib.sha256(content.encode("utf-8") if isinstance(content, str) else content).hexdigest()
                                      for name, content in outputs.items()},
                  "counts": {"entries": len(index), "unavailable": len(unavailable),
                             "source_candidates": len(index) + len(unavailable), "data_groups": len(shapes),
                             "package_files": len(tree["children"]), "default_choices": len(policy_rows),
                             "prefixed_aliases": sum(alias["kind"] == "prefixed" for alias in package_aliases.values())}}
    if "type_registry" in projection:
        table = native_bindings.type_table.load_table(root / "types/type_table.lmx")
        projection["type_registry"] = dict(projection["type_registry"], sha256=table.sha256,
            rows=len(table.rows), public_forms=len(table.by_name),
            local_declarations=sum(map(len, type_definitions.values())))
    return outputs, projection


def write_grouped_sources(root, components, plans_by_component, project=None, *, retained_only=False):
    index_path = root / "bindings/index.json.gz"
    previous = binding_index(root) if index_path.exists() else {}
    previous_files = previous.get("generated_files", {})
    outputs, projection = grouped_sources(root, components, plans_by_component, project,
                                          retained_only=retained_only)
    for name, content in outputs.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8") if isinstance(content, str) else content)
    for component in components:
        old = root / "bindings" / (component.ci + ".lm3")
        if old.exists():
            old.unlink()
    for old in (root / "bindings").glob("*.lm2"):
        if old.name.endswith(".help.lm2"):
            continue
        name = old.relative_to(root).as_posix()
        if name in outputs:
            continue
        content = old.read_bytes()
        expected = previous_files.get(name)
        # Ownership lives in the index; keep modified or hand-authored files.
        # The header is recognized only for outputs from older generator versions.
        owned = (hashlib.sha256(content).hexdigest() == expected if expected is not None else
                 content.startswith(b"# Generated from the pinned C catalogue and typed plans by build_adapter_drafts.py."))
        if owned:
            old.unlink()
    index_path.write_bytes(gzip.compress(
        json.dumps(projection, ensure_ascii=False, separators=(",", ":")).encode(), mtime=0))
    return projection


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
    plans_by_component = {}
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
        plan_path = catalog.plans_dir(root) / (component.ci + ".lmx")
        catalog.write(plan_path, encode_component(component, plans))
        readback = list(_read_component(plan_path))
        if readback != plans:
            for before, after in zip(plans, readback):
                if before != after:
                    raise ValueError("Typed plan roundtrip differs: " + before["id"] + " " + repr([(k, before[k], after[k]) for k in before if before[k] != after[k]])[:1000])
            raise ValueError("Typed plan roundtrip length differs")
        # Retain source provenance separately from the native wrapper projection.
        plans_by_component[component.ci] = plans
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
        body += marker + "\n[Исходные договоры параметров и результата](../bindings/source/plans/" + component.ci + ".lmx) сохраняют **" + str(len(plans)) + "** записей компонента. Для фиксированных разрешённых объявлений генерируются обычные методы `c.*` с общими полными DATA. Неопределённые прототипы и переменная арность сохраняются с точными требованиями к источнику. [Справка по каждому кандидату](../bindings/help/" + component.ci + ".md). Статус исполнения LMX — **NOT_RUN**.\n"
        reference.write_text(body)
    write_grouped_sources(root, components, plans_by_component, project)
    report = {"format": FORMAT, "status": "ROUNDTRIP_AND_COVERAGE_PASS", "components": len(components),
              "counts": dict(counts), "status_counts": dict(statuses), "parameter_abi_kinds": dict(abi_counts),
              "parameter_contract_counts": dict(parameter_contracts),
              "unique_entries": len(all_ids), "unique_callable_ids": len(callable_ids),
              "unique_binding_paths": len(binding_paths), "unique_c_gate_spellings": len(gate_names),
              "source_scalar_aliases": scalar_alias_count, "component_reports": component_reports,
              "generator_inputs": {p.relative_to(Path(__file__).resolve().parents[1]).as_posix(): digest for p, digest in IMPORTED_INPUT_HASHES.items()},
              "runtime": "NOT_RUN", "native_abi_coverage": "NOT_PROVED_BY_METADATA",
              "limitations": ["complete mapping of pinned source census, not a general C AST or every private implementation helper",
                              "simple alias resolution is source-local; conditional alternatives require actual target selection",
                              "pointer direction/extent/retention are not inferred from names or const alone",
                              "no universal varargs, struct-layout or callback ABI cast", "native operation/error review is still required"]}
    changed_inputs = [str(p) for p, digest in IMPORTED_INPUT_HASHES.items() if hashlib.sha256(p.read_bytes()).hexdigest() != digest]
    if changed_inputs:
        raise RuntimeError("Generator source changed during execution; regenerate after input freeze: " + repr(changed_inputs))
    out = root / "bindings/verification/plans.json"
    catalog.write(out, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    summary_path = root / "catalog_summary.json"
    summary = json.loads(summary_path.read_text())
    summary["typed_adapter_drafts"] = {"format": FORMAT, "plans": "bindings/source/plans/*.lmx",
        "report": "bindings/verification/plans.json", "entries": counts["entries"],
        "callable": counts["callable"], "typed_facades": counts["typed_facades"],
        "parameter_declarations": counts["parameters"], "source_scalar_aliases": scalar_alias_count,
        "runtime": "NOT_RUN", "native_status": "per-entry selected-profile review required"}
    summary["generated_bytes"]["source_plans"] = sum(p.stat().st_size for p in catalog.plans_dir(root).glob("*.lmx"))
    summary["generated_bytes"].pop("adapter_plans", None)
    summary["generated_bytes"]["bindings"] = sum(p.stat().st_size for p in (root / "bindings").glob("*.lm2") if not p.name.endswith(".help.lm2"))
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    return report


def generate_bindings_only(root, project=None):
    """Emit native bindings while preserving the original source/plan tables."""
    components, _ = catalog.read_catalog(root)
    expected = {c.ci for c in components}
    if {p.stem for p in catalog.plans_dir(root).glob("*.lmx")} != expected:
        raise ValueError("Typed plan component set differs from the C census")
    plans_by_component, counts, input_hashes = {}, Counter(), {}
    for component in components:
        path = catalog.plans_dir(root) / (component.ci + ".lmx")
        plans = list(_read_component(path))
        if [p["id"] for p in plans] != list(component.entries):
            raise ValueError("Typed plan identities or order differ: " + component.cid)
        input_hashes[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        for plan in plans:
            entry, placement = component.decode_entry(plan["id"], component.entries[plan["id"]])
            errors = plan_contract_errors(plan, entry, placement, allow_legacy_routes=True)
            if errors:
                raise ValueError(plan["id"] + ": " + "; ".join(errors))
        plans_by_component[component.ci] = plans
        counts.update(entries=len(plans), callable=sum(p["callable"] for p in plans),
                      parameters=sum(len(p["parameters"]) for p in plans),
                      typed_facades=sum(p["adapter_mode"] == "typed_prepared_gate" for p in plans),
                      direct_scalar=sum(p["adapter_mode"] == "direct_scalar" for p in plans))
    projection = write_grouped_sources(root, components, plans_by_component, project, retained_only=True)
    report = {"format": "lmx.native-bindings.v2", "status": "NATIVE_SOURCES_GENERATED",
              "mode": "bindings-only", "components": len(components), "counts": dict(counts),
              "grouping": projection["counts"], "source_header_scan": "NOT_RUN",
              "native_contracts": "RETAINED_DECLARATIONS_VALIDATED_NO_SOURCE_RESCAN",
              "typed_plans": "GENERATION_PROVENANCE_ONLY_UNCHANGED",
              "runtime": "NOT_RUN", "native_abi_coverage": "NOT_PROVED_BY_METADATA",
              "generator_inputs": {p.relative_to(Path(__file__).resolve().parents[1]).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                                   for p in IMPORTED_INPUT_HASHES}}
    report_name = "bindings/verification/generation.json"
    catalog.write(root / report_name, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    summary_path = root / "catalog_summary.json"
    summary = json.loads(summary_path.read_text())
    summary["generated_bytes"]["bindings"] = sum(p.stat().st_size for p in (root / "bindings").glob("*.lm2") if not p.name.endswith(".help.lm2"))
    summary["binding_source_revision"] = {"mode": "grouped-lm2", "report": report_name,
        "typed_plans": report["typed_plans"], "runtime": "NOT_RUN"}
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
        report = generate_bindings_only(root, args.project.resolve() if args.project else None)
        print(json.dumps({k: report[k] for k in ("status", "components", "counts", "typed_plans")}, ensure_ascii=False))
    if args.export_json:
        result = {"format": FORMAT, "primary": "bindings/source/plans/*.lmx", "runtime": "NOT_RUN", "plans": list(iterate_adapter_plans(root))}
        args.export_json.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")) + "\n")
    if not args.generate and not args.bindings_only and not args.export_json:
        ap.error("choose --generate, --bindings-only or --export-json")


if __name__ == "__main__":
    main()

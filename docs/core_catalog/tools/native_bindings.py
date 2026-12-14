#!/usr/bin/env python3
"""Native adapter declarations and their C prelude, read from ordinary LMX data.

This is a declaration emitter, not an interpreter, ABI oracle or native-call
dispatcher. Upstream headers remain authoritative. Only the selected entries'
headers and aliases are emitted; output belongs to the repository-root build/.
"""
from __future__ import annotations

import argparse
from collections import OrderedDict
import gzip
import hashlib
import json
from pathlib import Path
import re

import native_type_resolution as type_resolution
import native_type_table as type_table
from call_syntax import format_actuals


readable_record = type_table.readable_record
backend_requirement = type_table.backend_requirement
library_type_definitions = type_table.library_definitions
type_declaration_fields = type_table.declaration_fields
lower_native_type_declarations = type_table.lower_native_type_declarations


IDENT = re.compile(r"[A-Za-z_][A-Za-z_0-9]*\Z")
SCALARS = {"int": "int", "unsigned": "unsigned", "unsigned int": "unsigned",
           "float": "float", "double": "double", "char": "char", "size_t": "size_t"}
QUALIFIERS = {"const", "volatile", "restrict", "__restrict", "__restrict__"}
STORAGE = {"extern", "static", "inline", "__inline", "__inline__", "register"}
DECLARATION_PREFIXES = {"DECLSPEC", "SDL_DECLSPEC", "CURL_EXTERN", "ZEXTERN",
                        "MPACK_INLINE", "MPACK_STATIC_INLINE", "MPACK_INLINE_SPEED",
                        "STBIDEF", "STBIRDEF", "STBTT_DEF", "STBRP_DEF", "STBIWDEF",
                        "STBSP__PUBLICDEC", "STBSP__PUBLICDEF", "CGLM_INLINE",
                        "DRWAV_PRIVATE", "DRMP3_PRIVATE", "DRFLAC_PRIVATE",
                        "NK_LIB", "NK_PRIVATE", "NK_INTERN", "H5_DLL", "H5_HLDLL",
                        "XMLPUBFUN", "XMLPUBVAR", "EXTERNL", "OPTEXPORT"}
TOKEN = re.compile(r"[A-Za-z_][A-Za-z_0-9]*|0[xX][0-9A-Fa-f]+|[0-9]+[uUlL]*|\.\.\.|\S")
RETURN_WRAPPERS = {"APR_DECLARE", "APR_DECLARE_NONSTD", "APU_DECLARE", "APU_DECLARE_NONSTD",
                   "BSON_EXPORT", "MONGOC_EXPORT", "CJSON_PUBLIC", "XMLPARSEAPI", "YAML_DECLARE"}


class NativeDeclarationError(ValueError):
    pass


def native_call_arguments(record, *, lower_arrays=True):
    """Pass an Array's element storage to C, preserving its LMX descriptor."""
    return ["sys\\storage(" + field["name"] + ")"
            if lower_arrays and type_table.is_array_borrow(field["type"])
            else field["name"] for field in record["data"]]


def native_call_text(record, *, lower_arrays=True):
    arguments = native_call_arguments(record, lower_arrays=lower_arrays)
    return (("return: " if record.get("return") else "") + record["native_gate"]
            + "(" + format_actuals(arguments) + ")")


def require_build_output(output):
    """Resolve generated output within this checkout's disposable root build directory."""
    project = Path(__file__).resolve().parents[3]
    build = project / "build"
    resolved = Path(output).resolve()
    if build.resolve() != build or not resolved.is_relative_to(build):
        raise ValueError("generated native output belongs to this checkout's root build/")
    return resolved


def identifier(text):
    value = re.sub(r"[^A-Za-z_0-9]+", "_", text).strip("_")
    return ("n_" + value if value[:1].isdigit() else value) or "anonymous"


def _tokens(source):
    if not source or any(c in source for c in '{};=\n\r#"\''):
        raise NativeDeclarationError("C type needs a resolved declaration")
    words = TOKEN.findall(source)
    stack = []
    for word in words:
        if word in ("(", "["):
            stack.append(word)
        elif word in (")", "]"):
            if not stack or stack.pop() != (")" == word and "(" or "["):
                raise NativeDeclarationError("unbalanced C declarator")
    if stack:
        raise NativeDeclarationError("unbalanced C declarator")
    if not any(IDENT.fullmatch(word) for word in words):
        raise NativeDeclarationError("C type has no type specifier")
    return words


def type_source(source):
    """Remove declaration storage annotations, preserving all type qualifiers."""
    words = _tokens(source)
    # Match whole declaration annotations. A type such as LIBSSH2_PUBLICKEY
    # must never disappear merely because its name contains PUBLIC.
    while words and (words[0] in STORAGE or len(words) > 1 and (
            words[0] in DECLARATION_PREFIXES or re.fullmatch(
            r"[A-Z_][A-Z_0-9]*(?:_API|_EXPORT|_PUBLIC|_EXTERN|_INLINE|_DECL)", words[0]))):
        words.pop(0)
    if not words:
        raise NativeDeclarationError("missing type after declaration annotations")
    return " ".join(words)


def _matching(words, start):
    opening = words[start]
    close = ")" if opening == "(" else "]"
    depth = 0
    for index in range(start, len(words)):
        if words[index] == opening:
            depth += 1
        elif words[index] == close:
            depth -= 1
            if depth == 0:
                return index
    raise NativeDeclarationError("unbalanced C declarator")


def alias_declaration(source, name, parameter=False):
    """Insert one typedef name into an abstract C declarator.

    Array parameters adjust only their outermost array dimension. Nested array
    bounds remain in a pointer-to-array declarator. Function typedef adjustment
    is explicitly recorded by the source resolver, not inferred from '*'.
    """
    if not IDENT.fullmatch(name):
        raise NativeDeclarationError("invalid native alias name")
    words = _tokens(type_source(source))
    if words == ["void"]:
        raise NativeDeclarationError("void has no argument value")
    first = next((i for i, w in enumerate(words) if w in ("(", "[")), len(words))
    if first == len(words):
        if any(w not in QUALIFIERS | {"*"} and not IDENT.fullmatch(w) for w in words):
            raise NativeDeclarationError("unsupported C type specifier")
        return "typedef " + " ".join(words + [name]) + ";"
    if words[first] == "[":
        if not parameter:
            raise NativeDeclarationError("C cannot return an array by value")
        end = _matching(words, first)
        qualifiers = [w for w in words[first + 1:end] if w in QUALIFIERS]
        tail = words[end + 1:]
        if any(w in {"(", ")", ","} for w in tail):
            raise NativeDeclarationError("nested array declarator needs source resolution")
        # A variable bound may depend on another formal. It cannot escape into
        # a translation-unit typedef, so retain it as an ungenerated contract.
        for word in tail:
            if IDENT.fullmatch(word) and word not in QUALIFIERS:
                raise NativeDeclarationError("dependent array bound needs a local native declaration")
        pointer = ["*", *qualifiers, name]
        adjusted = words[:first] + (["(", *pointer, ")"] if tail else pointer) + tail
        return "typedef " + " ".join(adjusted) + ";"
    end = _matching(words, first)
    inside = words[first + 1:end]
    suffix = words[end + 1:]
    if "*" in inside and not any(w in {"(", ")", "[", "]", ","} for w in inside):
        if not suffix or suffix[0] not in ("(", "["):
            raise NativeDeclarationError("parenthesized declarator has no target")
        if not all(w == "*" or IDENT.fullmatch(w) for w in inside):
            raise NativeDeclarationError("unsupported pointer declarator")
        return "typedef " + " ".join(words[:end] + [name] + words[end:]) + ";"
    if parameter and not suffix and first > 0 and "*" not in inside:
        # This is an actual function declarator such as int (int, void *),
        # never a function-like declaration annotation before another type.
        return "typedef " + " ".join(words[:first] + ["(", "*", name, ")"] + words[first:]) + ";"
    raise NativeDeclarationError("compound C declarator needs source resolution")


def _function_typedef_adjustment(abi):
    shape = (abi or {}).get("callback_shape") or {}
    if shape.get("slot_kind") != "direct_callback_value":
        return False
    contracts = shape.get("contracts", ())
    return bool(contracts) and all(contract.get("pointer_depth") == 0 for contract in contracts)


def resolved_export_annotation(entry):
    """Recognize only a retained, exact macro(type) -> type source fact.

    The census sets its unresolved flag before removing known declaration
    wrappers. Their calling convention still belongs to the real header; the
    result type is already retained independently. Unknown or compound macros
    do not gain this exception, and parameters undergo the usual declarator
    checks in describe().
    """
    original = entry.get("return_type_original")
    if not original:
        return None
    try:
        words = _tokens(original)
        while words and words[0] in STORAGE:
            words.pop(0)
        # Pinned libbson bson/macros.h makes this prefix empty in C and an
        # extern "C" linkage opener in C++. It changes neither the following
        # BSON_EXPORT(type) result nor its parameter contract. No generic
        # *_BEGIN_DECLS spelling is admitted by this source-specific rule.
        if (words[:2] == ["BSON_BEGIN_DECLS", "BSON_EXPORT"]
                and entry.get("component") == "databases:mongo_c_driver"
                and entry.get("canonical_header", "").startswith("bson/")):
            words.pop(0)
        if (len(words) < 4 or words[0] not in RETURN_WRAPPERS or words[1] != "("
                or _matching(words, 1) != len(words) - 1):
            return None
        inside = words[2:-1]
        if any(word in {"(", ")", "[", "]", ","} for word in inside):
            return None
        retained = _tokens(entry.get("return_type"))
        if inside != retained:
            # yaml.h's retained macro is exactly type / declspec + type in
            # every branch. The original census removed only its name,
            # leaving the outer parentheses in return_type. Keep the source
            # untouched and resolve this one evidenced normalization defect.
            yaml = (words[0] == "YAML_DECLARE" and entry.get("component") == "documents:libyaml"
                    and entry.get("canonical_header") == "yaml.h"
                    and retained == ["(", *inside, ")"])
            if not yaml:
                return None
        return words[0]
    except NativeDeclarationError:
        return None


def type_requirement(source, component, *, parameter=False, abi=None):
    """Return an exact L2 requirement and, when needed, its named alias facts."""
    source = type_source(source)
    if source == "void":
        if parameter:
            raise NativeDeclarationError("void cannot be a formal argument")
        return None, None
    if source == "...":
        raise NativeDeclarationError("variadic arguments require a finite typed specialization")
    if source in SCALARS:
        return SCALARS[source], None
    if IDENT.fullmatch(source):
        if parameter and _function_typedef_adjustment(abi):
            return "@c." + source, None
        return "c." + source, None
    simple = re.fullmatch(r"([A-Za-z_]\w*)((?: \*)+)", source)
    if simple:
        base, stars = simple.groups()
        target = "" if base == "void" else SCALARS.get(base, "c." + base)
        return "@" * stars.count("*") + target, None
    role = "parameter" if parameter else "result"
    key = component + "|" + role + "|" + source
    slug = identifier(source).replace("const_", "readonly_")[:48]
    name = "lmx_" + identifier(component) + "_" + slug + "_" + hashlib.sha256(key.encode()).hexdigest()[:10]
    alias_declaration(source, name, parameter)
    return "c." + name, {"name": name, "source": source, "role": role}


def supplied_header_implementation(entry):
    """Verify the retained tensor header definition, not merely a body flag.

    These INTERFACE targets supply source implementations. Their application
    must arrange one compatible native implementation unit; that is different
    from owner hooks such as SDL_AppInit, lwIP's clocks or FatFs's disk I/O.
    """
    profiles = {
        "tensors:mint": ("mint.h", "third_party/lmx_c99_compact/vendor/mint/mint.h", [
            "Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.",
            "Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library."]),
        "tensors:utensil": ("utensil.h", "third_party/lmx_c99_compact/vendor/utensil/utensil.h", [
            "Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.",
            "The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library."]),
    }
    profile = profiles.get(entry.get("component"))
    if profile is None or entry.get("canonical_header") != profile[0]:
        return None, []

    def signature_type(source):
        words = _tokens(type_source(source))
        if entry["component"] == "tensors:mint":
            if words[0] == "MTDEF":
                words.pop(0)
            # Pinned mint.h:196-202 defines these defaults. The chosen
            # preprocessing profile stores float in seven public signatures.
            words = ["float" if word == "mt_float" else word for word in words]
        return tuple(words)

    try:
        result = signature_type(entry.get("return_type"))
        arguments = tuple(signature_type(p.get("c_type")) for p in entry.get("parameters", ()))
    except NativeDeclarationError:
        return None, []
    for definition in [entry, *entry.get("declarations", ())]:
        source = definition.get("source", {})
        if not definition.get("body") or source.get("path") != profile[1]:
            continue
        conditions = definition.get("conditions", [])
        if any(re.fullmatch(r"if\s+\(?\s*0\s*\)?", condition) for condition in conditions):
            continue
        if not re.search(r"\b" + re.escape(entry["name"]) + r"\s*\(", definition.get("signature", "")):
            continue
        try:
            if (signature_type(definition.get("return_type")) != result
                    or tuple(signature_type(p.get("c_type")) for p in definition.get("parameters", ())) != arguments):
                continue
        except NativeDeclarationError:
            continue
        evidence = {"source": dict(source), "signature": definition["signature"], "conditions": list(conditions)}
        return evidence, profile[2]
    return None, []


def describe(entry, plan, project=None):
    """Describe the direct C boundary without depending on lowering tables."""
    reasons = []
    implementation, build_requirements = None, []
    availability = entry.get("availability", "")
    if (entry.get("ffi_disposition") == "unimplemented_declaration_contract"
            or availability in {"unimplemented", "declared_unimplemented", "declared_without_implementation"}):
        reasons.append("the retained catalogue marks this declaration as unimplemented in the pinned source/build")
    if availability == "application_implementation_required":
        implementation, build_requirements = supplied_header_implementation(entry)
        if implementation is None:
            if entry.get("component") in {"tensors:mint", "tensors:utensil"}:
                reasons.append("the application supplies the native implementation unit; no compatible retained definition was verified for this exact signature")
            else:
                reasons.append("application/port-owned hook requires an explicit owner implementation")
    contract = plan.get("profile", {}).get("parameter_contract", "")
    if contract == "UNSPECIFIED_C99_REQUIRES_DEFINITION" and not entry.get("body"):
        reasons.append("C99 f() does not establish the argument contract")
    if any(p.get("variadic") or p.get("c_type") == "..." for p in entry.get("parameters", ())):
        reasons.append("variadic arguments require a finite typed specialization")
    resolved_annotation = resolved_export_annotation(entry)
    returned_source = entry.get("return_type")
    if resolved_annotation == "YAML_DECLARE":
        original = _tokens(entry["return_type_original"])
        returned_source = " ".join(original[original.index("(") + 1:-1])
    if entry.get("unresolved") and not resolved_annotation:
        reasons.append("the extracted source declaration is unresolved")
    symbol = entry.get("abi_symbol") or entry["name"]
    if not IDENT.fullmatch(symbol):
        reasons.append("the native symbol is not a resolved C identifier")
    header = entry.get("canonical_header", "")
    if not header or not re.fullmatch(r"[A-Za-z_0-9./+\-]+", header):
        reasons.append("select an actual public C header")
    prototype = ""
    if entry.get("declaration_requirement") == "source_export_requires_explicit_prototype_in_typed_shim":
        try:
            prototype = " ".join(_tokens(entry.get("signature")))
            if not re.search(r"\b" + re.escape(symbol) + r"\s*\(", prototype):
                raise NativeDeclarationError("source prototype has a different native symbol")
        except NativeDeclarationError as error:
            reasons.append("source prototype: " + str(error))
    fields, aliases, used, resolutions = [], OrderedDict(), set(), {}
    for position, source in enumerate(entry.get("parameters", ())):
        name = source.get("name") or "arg" + str(position)
        # A typed DATA field is an ordinary name. In particular end, copy,
        # include and merge are values here, not receiver invocations; their
        # occurrence inside c.fn(...) does not acquire a statement role.
        if not IDENT.fullmatch(name):
            name = "arg_" + identifier(name)
        while name in used:
            name += "_"
        used.add(name)
        parameter = plan.get("parameters", [])[position]
        if source.get("variadic") or source.get("c_type") == "...":
            # This DATA value carries typed LMX values/groups. It is not one
            # C scalar and does not remove finite-specialization requirements.
            fields.append({"name": name, "type": "[]lmx", "c_name": source.get("name", ""), "c_type": "..."})
            resolutions[name] = type_resolution.contract(source, entry, "[]lmx", project=project)
            continue
        try:
            resolution = None
            retained = parameter.get("abi", {}).get("source_type_resolution")
            if retained:
                resolution = type_resolution.resolve_parameter(source, entry, project)
                if resolution != retained:
                    raise NativeDeclarationError("retained type normalization no longer matches its source evidence")
            try:
                typ, alias = type_requirement((resolution or {}).get("resolved_c_type", source.get("c_type")), entry["component"], parameter=True, abi=parameter.get("abi"))
            except NativeDeclarationError:
                if resolution:
                    raise
                resolution = type_resolution.resolve_parameter(source, entry, project)
                if not resolution:
                    raise
                typ, alias = type_requirement(resolution["resolved_c_type"], entry["component"], parameter=True, abi=parameter.get("abi"))
            fields.append({"name": name, "type": typ, "c_name": source.get("name", ""), "c_type": source.get("c_type", "")})
            if alias:
                aliases[alias["name"]] = alias
            if resolution:
                resolutions[name] = type_resolution.contract(source, entry, typ, resolution, project)
        except NativeDeclarationError as error:
            reasons.append("argument " + (source.get("name") or str(position)) + ": " + str(error))
    if (any(value["kind"] == "source_normalization" for value in resolutions.values())
            or plan.get("profile", {}).get("native_body_status") == "NOT_GENERATED_TYPE_CONTRACT_ONLY"):
        reasons.append(type_resolution.TYPE_ONLY_REASON)
    returned = None
    try:
        returned, alias = type_requirement(returned_source, entry["component"], abi=plan.get("return", {}).get("abi"))
        if alias:
            aliases[alias["name"]] = alias
    except NativeDeclarationError as error:
        reasons.append("result: " + str(error))
    published = readable_record({
        "component": entry["component"], "symbol": symbol, "native_header": header,
        "targets": entry.get("targets", []), "source": entry.get("source", {}),
        "data": fields, "return": returned, "native_aliases": list(aliases.values()),
        "parameter_mapping": [{"name": field["name"], "c_type": field["c_type"]} for field in fields],
    })
    return {"data": published["data"], "return": published["return"],
            "native_types": published["native_types"], "native_gate": "c." + symbol,
            "native_symbol": symbol, "native_header": header, "native_prototype": prototype, "aliases": list(aliases.values()),
            "native_return_source": returned_source or "",
            "native_implementation": implementation, "native_build_requirements": build_requirements,
            "type_resolution": resolutions,
            "requirements": list(dict.fromkeys(reasons)), "native_status": "SOURCE_REQUIREMENTS" if reasons else "DIRECT_C_SOURCE_NOT_RUN",
            "native_resolution": "exact_return_wrapper:" + resolved_annotation if resolved_annotation else "retained_declaration",
            "mode": "direct_scalar" if plan.get("adapter_mode") == "direct_scalar" and not reasons else "direct_native"}


def facts_text(component, records):
    """Human-readable declaration facts, owned by the corresponding bindings."""
    from lmx_declarations import single
    q = lambda s: json.dumps(s, ensure_ascii=False)
    aliases = OrderedDict()
    for record in records:
        for alias in record["native_aliases"]:
            previous = aliases.setdefault(alias["name"], alias)
            if previous != alias:
                raise ValueError("native alias collision")
    lines = ["C99Native_" + identifier(component) + ":", "    " + single("component", "[]char", q(component)), "    Types:"]
    for name, alias in sorted(aliases.items()):
        lines += ["        " + name + ":", "            " + single("source", "[]char", q(alias["source"])), "            " + single("role", "[]char", q(alias["role"]))]
    lines += ["    Entries:"]
    for record in records:
        lines += ["        " + record["id"] + ":"]
        facts = {"symbol": record["native_symbol"], "header": record["native_header"],
                 "signature": record["source_signature"], "source": record["source"]["path"],
                 "availability": record["availability"], "status": record["native_status"]}
        if record.get("native_resolution"):
            facts["resolution"] = record["native_resolution"]
        if record.get("native_return_source"):
            facts["return_source"] = record["native_return_source"]
        implementation = record.get("native_implementation")
        if implementation:
            facts.update(implementation_source=implementation["source"]["path"],
                         implementation_line=str(implementation["source"]["line"]),
                         implementation_signature=implementation["signature"])
        if record.get("native_prototype"):
            facts["prototype"] = record["native_prototype"]
        lines += ["            " + single(key, "[]char", q(value)) for key, value in facts.items()]
        lines += ["            " + single("line", "size_t", str(record["source"]["line"]))]
        for label, values in (("Aliases", [a["name"] for a in record["native_aliases"]]),
                              ("Conditions", record["conditions"]), ("Targets", record["targets"]),
                              ("Requirements", record.get("requirements", [])),
                              ("BuildRequirements", record.get("native_build_requirements", [])),
                              ("ImplementationConditions", implementation["conditions"] if implementation else [])):
            if values:
                lines.append("            " + label + ":")
                lines += ["                " + single("item" + str(i), "[]char", q(value)) for i, value in enumerate(values)]
    return "\n".join(lines) + "\n"


def read_facts(path):
    from lmx_declarations import inspection_line
    result = {"Types": {}, "Entries": {}}
    table = row = subtable = None
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        # Read the generated named-leaf spelling and retained source facts.
        # This metadata reader never evaluates an LMX declaration.
        normalized = inspection_line(line)
        if normalized != line:
            line = normalized.replace(" := ", " ", 1)
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.fullmatch(r"C99Native_\w+:", line):
            continue
        match = re.fullmatch(r'    \[\]char: component (".*")', line)
        if match:
            result["component"] = json.loads(match[1]); continue
        match = re.fullmatch(r"    (Types|Entries):", line)
        if match:
            table = match[1]; row = subtable = None; continue
        match = re.fullmatch(r"        ([A-Za-z_]\w*):", line)
        if match and table:
            if match[1] in result[table]:
                raise ValueError("duplicate native declaration")
            row = result[table][match[1]] = {}; subtable = None; continue
        match = re.fullmatch(r'            \[\]char: (\w+) (".*")', line)
        if match and row is not None:
            row[match[1]] = json.loads(match[2]); continue
        match = re.fullmatch(r"            size_t: line ([0-9]+)", line)
        if match and row is not None:
            row["line"] = int(match[1]); continue
        match = re.fullmatch(r"            (Aliases|Conditions|Targets|Requirements|BuildRequirements|ImplementationConditions):", line)
        if match and row is not None:
            subtable = row[match[1]] = []; continue
        match = re.fullmatch(r'                \[\]char: item([0-9]+) (".*")', line)
        if match and subtable is not None and int(match[1]) == len(subtable):
            subtable.append(json.loads(match[2])); continue
        raise ValueError("unsupported native declaration fact: " + line)
    if not result.get("component"):
        raise ValueError("native declaration component is missing")
    return result


def emit_header(facts, selected):
    if not selected:
        raise ValueError("select at least one exact native entry")
    entries = [facts["Entries"][eid] for eid in selected]
    if any(entry.get("status") == "SOURCE_REQUIREMENTS" or entry.get("Requirements") for entry in entries):
        raise ValueError("selected native entry still has source requirements")
    headers = sorted({entry["header"] for entry in entries})
    for header in headers:
        if not re.fullmatch(r"[A-Za-z_0-9./+\-]+", header):
            raise ValueError("unsafe or unresolved upstream header")
    names = sorted({name for entry in entries for name in entry.get("Aliases", ())})
    guard = "LMX_NATIVE_" + identifier(facts["component"]).upper() + "_H"
    lines = ["#ifndef " + guard, "#define " + guard]
    lines += ['#include "' + header + '"' for header in headers]
    for entry in entries:
        if entry.get("prototype"):
            prototype = " ".join(_tokens(entry["prototype"]))
            if not re.search(r"\b" + re.escape(entry["symbol"]) + r"\s*\(", prototype):
                raise ValueError("source prototype does not declare the selected native symbol")
            lines.append(prototype + ";")
    for name in names:
        alias = facts["Types"][name]
        if alias.get("role") not in {"parameter", "result"}:
            raise ValueError("unknown native declaration role")
        lines.append(alias_declaration(alias["source"], name, alias["role"] == "parameter"))
    lines += ["#endif", ""]
    return "\n".join(lines)


def emit_profile(root, selected, output):
    """Materialize the native include set for explicitly selected LMX methods.

    Unselected component headers remain empty. The L2 producer must select the
    same reachable methods; this does not compile every catalogue method or
    silently enable any upstream configuration macro.
    """
    root, output = Path(root), require_build_output(output)
    index = json.loads(gzip.decompress((root / "bindings/index.json.gz").read_bytes()))
    admitted = index["entries"]
    absent = [eid for eid in selected if eid not in admitted]
    if absent:
        raise ValueError("entries have no fixed native wrapper: " + ", ".join(absent))
    packages = {admitted[eid]["adapter_file"] for eid in selected}
    files = {row["native_facts"]: [] for row in admitted.values() if row["adapter_file"] in packages}
    for eid in selected:
        files[admitted[eid]["native_facts"]].append(eid)
    generated = {}
    for filename, entries in sorted(files.items()):
        facts = read_facts(root / filename)
        if entries:
            source = emit_header(facts, entries)
        else:
            guard = "LMX_NATIVE_" + identifier(facts["component"]).upper() + "_H"
            source = "#ifndef " + guard + "\n#define " + guard + "\n#endif\n"
        path = output / "lmx_native" / (Path(filename).stem + ".h")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")
        generated[str(path)] = {"entries": entries, "sha256": hashlib.sha256(source.encode()).hexdigest()}
    return generated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--facts", type=Path)
    source.add_argument("--catalog-root", type=Path)
    parser.add_argument("--entry", action="append", required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    if args.catalog_root:
        if not args.output_dir or args.output:
            parser.error("--catalog-root requires --output-dir")
        print(json.dumps(emit_profile(args.catalog_root, args.entry, args.output_dir), sort_keys=True))
        return
    if not args.output or args.output_dir:
        parser.error("--facts requires --output")
    try:
        output = require_build_output(args.output)
    except ValueError as error:
        parser.error(str(error))
    header = emit_header(read_facts(args.facts), args.entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(header, encoding="utf-8")
    print(json.dumps({"output": str(output), "entries": args.entry, "sha256": hashlib.sha256(header.encode()).hexdigest()}))


if __name__ == "__main__":
    main()

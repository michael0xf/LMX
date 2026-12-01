#!/usr/bin/env python3
"""Callback declarations for LMX signature drafts, derived from the C census.

COMPLETE means that the ordered callback formals/result can be described. It
does not select a platform ABI, admit a native thread, install a trampoline or
prove any C/LMX implementation. In particular an indirect pointer to a callback
slot is not an ordinary callable value. Original declarations, conditional
variants and calling-convention macro evidence are retained independently of
the ordinary LMX type model.

This is a deliberately restricted declarator reader, sharing the census token
and parameter reader. A macro invocation which resembles a typedef is never
accepted merely because the old census classified it as ``callback``.
"""
from __future__ import annotations

from copy import deepcopy
from collections import OrderedDict
from functools import lru_cache
from pathlib import Path
import re

import build_adapter_drafts as adapters
import extract_inventory as census


IDENTIFIER = re.compile(r"[A-Za-z_]\w*\Z")
QUALIFIERS = {"const", "volatile", "restrict", "__restrict", "__restrict__"}
STORAGE = {"typedef", "extern", "static", "register", "inline", "__inline", "__inline__"}
CONVENTION_WORDS = {
    "__cdecl", "__stdcall", "__fastcall", "__thiscall", "__vectorcall",
    "_cdecl", "_stdcall", "cdecl", "stdcall", "fastcall", "__pascal",
}


def _tokens(text):
    return [(m[0], m.start(), m.end()) for m in census.TOKEN.finditer(text)]


def _pairs(tokens):
    pairs, stack = {}, []
    closing = {")": "(", "]": "[", "}": "{"}
    for position, token in enumerate(tokens):
        value = token[0]
        if value in {"(", "[", "{"}:
            stack.append((value, position))
        elif value in closing:
            if not stack or stack[-1][0] != closing[value]:
                return None
            _, begin = stack.pop()
            pairs[begin] = position
    return None if stack else pairs


def _scope(project, source):
    """Search macro evidence only in this retained vendor, not another ABI."""
    project = Path(project).resolve()
    relative = Path(source)
    parts = relative.parts
    if "vendor" in parts:
        position = parts.index("vendor")
        if position + 1 < len(parts):
            return project.joinpath(*parts[:position + 2])
    return (project / relative).parent


@lru_cache(maxsize=1024)
def _macro_definitions(project, source, name, functionlike=False):
    project_path = Path(project)
    origin = project_path / source
    scope = _scope(project_path, source)
    paths = {origin}
    if scope.is_dir():
        paths.update(scope.rglob("*.h"))
        paths.update(scope.rglob("*.h.in"))
    expression = re.compile(r"^\s*#\s*define\s+" + re.escape(name) + r"(?!\w)(.*)", re.S)
    facts = []
    for path in sorted(paths):
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8", errors="replace")
        # Most headers have no definition of the requested name.
        if not re.search(r"#\s*define\s+" + re.escape(name) + r"(?!\w)", raw):
            continue
        conditions = census.conditions_by_line(raw)
        for start, _, directive in census.logical_preprocessor(raw):
            match = expression.match(directive)
            if not match or match[1].startswith("(") != functionlike:
                continue
            line = raw.count("\n", 0, start) + 1
            replacement = census.normalize(census.clean_comments(match[1]).replace("\\\n", " "))
            parameters = None
            if functionlike:
                close = replacement.find(")")
                if close < 0:
                    continue
                parameters = [x.strip() for x in replacement[1:close].split(",")]
                replacement = replacement[close + 1:].strip()
            facts.append({
                "name": name, "replacement": replacement,
                "source": {"path": path.relative_to(project_path).as_posix(), "line": line},
                "conditions": list(conditions.get(line, ())),
                **({"parameters": parameters} if functionlike else {}),
            })
    return tuple(facts)


def _macro_shape(name, project, source, seen=()):
    """Retain every branch; only a uniform pointer count is inferred."""
    if name in CONVENTION_WORDS:
        return {"pointer_count": 0, "evidence": [], "unresolved": []}
    if not project or name in seen:
        return {"pointer_count": None, "evidence": [], "unresolved": [name]}
    facts = _macro_definitions(str(Path(project).resolve()), source, name)
    if not facts:
        return {"pointer_count": None, "evidence": [], "unresolved": [name]}
    counts, evidence, unresolved = set(), list(facts), set()
    for fact in facts:
        count = 0
        if re.fullmatch(r"__attribute__\s*\(\s*\(\s*(?:__)?(?:cdecl|stdcall|fastcall|thiscall|vectorcall)(?:__)?\s*\)\s*\)", fact["replacement"]):
            counts.add(0)
            continue
        for token in _tokens(fact["replacement"]):
            value = token[0]
            if value == "*":
                count += 1
            elif IDENTIFIER.fullmatch(value):
                nested = _macro_shape(value, project, source, seen + (name,))
                evidence.extend(nested["evidence"])
                unresolved.update(nested["unresolved"])
                if nested["pointer_count"] is None:
                    count = None
                    break
                count += nested["pointer_count"]
            else:
                # A compiler attribute is ABI evidence, not a proven pointer
                # macro. The original tokens still accompany the contract.
                unresolved.add(name)
                count = None
                break
        counts.add(count)
    unique = []
    for fact in evidence:
        if fact not in unique:
            unique.append(fact)
    return {"pointer_count": next(iter(counts)) if len(counts) == 1 else None,
            "evidence": unique, "unresolved": sorted(unresolved)}


def _return_spelling(tokens):
    return census.render([t for t in tokens if t[0] not in STORAGE])


def _annotations(tokens, project, source):
    """Admit only trailing compiler attributes or proved attribute macros."""
    pairs = _pairs(tokens)
    if pairs is None:
        return None
    cursor, descriptions = 0, []
    while cursor < len(tokens):
        name = tokens[cursor][0]
        if not IDENTIFIER.fullmatch(name):
            return None
        functionlike = cursor + 1 < len(tokens) and tokens[cursor + 1][0] == "("
        end = pairs[cursor + 1] + 1 if functionlike else cursor + 1
        facts = []
        if name not in {"__attribute__", "__attribute", "__declspec"}:
            facts = list(_macro_definitions(str(Path(project).resolve()), source, name, functionlike)) if project else []
            if not facts or any(f["replacement"] and not re.match(r"(?:__attribute__?|__declspec)\s*\(", f["replacement"]) for f in facts):
                return None
        descriptions.append({"text": census.render(tokens[cursor:end]), "macro_evidence": facts})
        cursor = end
    return descriptions


def _expand_declaration_macro(text, name, project, source):
    """Expand one retained, unambiguous declaration macro with exact tokens.

    This covers Z7_BRANCH_CONV_DECL((*z7_Func_BranchConv)), whose macro name
    was historically the census identity. It does not expand token pasting,
    variadic macros, arbitrary expressions or select a conditional profile.
    """
    if not project:
        return None
    facts = _macro_definitions(str(Path(project).resolve()), source, name, True)
    if not facts:
        return None
    choices = {(tuple(f["parameters"]), f["replacement"]) for f in facts}
    if len(choices) != 1:
        return {"status": "PARTIAL", "reasons": ["DECLARATION_MACRO_REQUIRES_SELECTED_PROFILE"], "macro_evidence": list(facts)}
    formal, replacement = next(iter(choices))
    if not all(IDENTIFIER.fullmatch(x) for x in formal) or "#" in replacement:
        return {"status": "PARTIAL", "reasons": ["DECLARATION_MACRO_REQUIRES_PREPROCESSING"], "macro_evidence": list(facts)}
    tokens = _tokens(text)
    pairs = _pairs(tokens)
    if pairs is None:
        return None
    positions = [i for i in range(len(tokens) - 1) if tokens[i][0] == name and tokens[i + 1][0] == "("]
    if len(positions) != 1:
        return None
    begin = positions[0]
    end = pairs[begin + 1]
    actual = census.split_balanced(tokens[begin + 2:end])
    if len(actual) != len(formal):
        return {"status": "PARTIAL", "reasons": ["DECLARATION_MACRO_ARITY_MISMATCH"], "macro_evidence": list(facts)}
    mapping = dict(zip(formal, actual))
    substituted = []
    for token in _tokens(replacement):
        substituted.extend(mapping.get(token[0], [token]))
    prefix = tokens[:begin]
    # Retained linkage markers do not name a C result type. All forms in
    # these headers delimit C linkage, and the selected profile is C99.
    linkage_evidence = []
    clean_prefix = []
    for token in prefix:
        if token[0] in {"EXTERN_C_BEGIN", "EXTERN_C_END", "__BEGIN_DECLS", "__END_DECLS"}:
            definitions = _macro_definitions(str(Path(project).resolve()), source, token[0])
            if definitions and all(f["replacement"] in {"", 'extern "C" {', "}"} for f in definitions):
                linkage_evidence.extend(definitions)
                continue
        clean_prefix.append(token)
    expanded = census.render(clean_prefix + substituted + tokens[end + 1:])
    declared = census.scan_decl(_tokens(expanded), expanded)
    if not declared or declared["kind"] != "callback":
        return {"status": "NOT_CALLBACK", "reasons": ["EXPANDED_MACRO_IS_NOT_CALLBACK"],
                "macro_evidence": list(facts), "expanded_c_signature": expanded}
    if declared["name"] == name and census.normalize(expanded) == census.normalize(text):
        return {"status": "PARTIAL", "reasons": ["RECURSIVE_DECLARATION_MACRO"], "macro_evidence": list(facts)}
    parsed = _read_declarator(expanded, declared["name"], project=project, source=source)
    parsed["source_symbol"] = name
    parsed["declared_target_name"] = declared["name"]
    parsed["original_c_signature"] = text
    parsed["declaration_macro_evidence"] = list(facts) + linkage_evidence
    return parsed


def _returned_callback(tokens, text, *, project=None, source=""):
    """Read f(args) -> function pointer, including (*slot)(args) -> pointer.

    Both ordered signatures are retained. The outer contract returns a typed
    callback value; it does not pretend that the returned callable's arguments
    are arguments of the outer function (the old census did in several GB
    comparison factories and sqlite3_vfs.xDlSym).
    """
    pairs = _pairs(tokens)
    if pairs is None:
        return None
    values = [t[0] for t in tokens]
    cursor = 0
    while cursor < len(tokens):
        if values[cursor] != "(":
            cursor += 1
            continue
        close = pairs[cursor]
        if close + 1 >= len(tokens) or values[close + 1] != "(" or pairs[close + 1] != len(tokens) - 1:
            cursor = close + 1
            continue
        inside = tokens[cursor + 1:close]
        iv = [t[0] for t in inside]
        ip = _pairs(inside)
        if len(iv) < 4 or iv[0] != "*" or ip is None:
            cursor = close + 1
            continue
        actual_name, pointer_depth, begin = None, None, None
        if IDENTIFIER.fullmatch(iv[1]) and iv[2] == "(" and ip[2] == len(iv) - 1:
            actual_name, pointer_depth, begin = iv[1], 0, 2
        elif iv[1] == "(" and ip[1] + 1 < len(iv) and iv[ip[1] + 1] == "(":
            group_end = ip[1]
            if group_end == 4 and iv[2] == "*" and IDENTIFIER.fullmatch(iv[3]) and ip[group_end + 1] == len(iv) - 1:
                actual_name, pointer_depth, begin = iv[3], 1, group_end + 1
        if actual_name is None:
            cursor = close + 1
            continue
        base = _return_spelling(tokens[:cursor])
        if not base or any(x in base for x in "()[]"):
            return None
        return_args = tokens[close + 2:pairs[close + 1]]
        returned_text = "typedef " + base + " (*ReturnedCallback)(" + census.render(return_args) + ")"
        returned = _read_declarator(returned_text, "ReturnedCallback", project=project, source=source)
        if returned["status"] == "NOT_CALLBACK":
            return None
        outer_args = inside[begin + 1:ip[begin]]
        parameters = census.params_from(outer_args)
        prototype = "UNSPECIFIED" if not outer_args else "VARIADIC" if any(p.get("variadic") for p in parameters) else "FIXED"
        reasons = []
        if prototype == "UNSPECIFIED":
            reasons.append("C99_EMPTY_PARAMETER_LIST_REQUIRES_PROTOTYPE")
        elif prototype == "VARIADIC":
            reasons.append("VARIADIC_REQUIRES_FINITE_SPECIALIZATION")
        if returned["status"] != "COMPLETE":
            reasons.append("RETURNED_CALLBACK_REQUIRES_SELECTED_CONTRACT")
        return {"status": "PARTIAL" if reasons else "COMPLETE", "reasons": reasons,
            "c_signature": text, "declared_target_name": actual_name,
            "return_type": base + " ( * ) ( " + census.render(return_args) + " )",
            "parameters": parameters, "prototype_kind": prototype,
            "declarator_kind": "function_returning_callback", "pointer_depth": pointer_depth,
            "array_suffix": "", "declaration_annotations": [],
            "calling_convention": {"tokens": [], "macro_evidence": [], "unresolved_macros": [], "selected_abi": "NOT_SELECTED"},
            "returned_callback": returned}
    return None


def _read_declarator(text, name, *, project=None, source="", parameter=False):
    # A member-name macro can change an identifier without changing this
    # function-pointer type. Preserve all spellings/conditions rather than
    # choosing the public/private C field spelling of MBEDTLS_PRIVATE.
    member = re.search(r"\(\s*\*\s*([A-Za-z_]\w*)\s*\(\s*([A-Za-z_]\w*)\s*\)\s*\)", text)
    if member and project and member[1] == name:
        facts = _macro_definitions(str(Path(project).resolve()), source, name, True)
        choices = []
        for fact in facts:
            if len(fact["parameters"]) != 1:
                break
            formal = fact["parameters"][0]
            replacement = fact["replacement"]
            if replacement == formal:
                choices.append({"name": member[2], "source": fact["source"], "conditions": fact["conditions"]})
            elif re.fullmatch(r"[A-Za-z_]\w*\s*##\s*" + re.escape(formal), replacement):
                choices.append({"name": replacement.split("##")[0].strip() + member[2], "source": fact["source"], "conditions": fact["conditions"]})
            else:
                break
        else:
            if choices:
                expanded = text[:member.start()] + "( * " + member[2] + " )" + text[member.end():]
                parsed = _read_declarator(expanded, member[2], project=project, source=source, parameter=parameter)
                parsed.update(original_c_signature=text, declared_target_name=member[2],
                              member_name_variants=choices, declaration_macro_evidence=list(facts))
                return parsed
    tokens = _tokens(text)
    if tokens and tokens[-1][0] == ";":
        tokens = tokens[:-1]
    # The historical scanner occasionally attached preceding declaration
    # macros to a later typedef. The typedef keyword establishes its own
    # declaration; keep the original string as evidence, inspect its suffix.
    typedefs = [i for i, t in enumerate(tokens) if t[0] == "typedef"]
    if typedefs and typedefs[-1] > 0 and not any(t[0] in {"{", "}"} for t in tokens[:typedefs[-1]]):
        tokens = tokens[typedefs[-1]:]
    pairs = _pairs(tokens)
    result = {"status": "NOT_CALLBACK", "reasons": [], "c_signature": text}
    if pairs is None:
        return {**result, "reasons": ["UNBALANCED_C_DECLARATOR"]}
    values = [t[0] for t in tokens]
    if any(v in {"=", "==", "!=", "{", "}", "#", "##", ";"} for v in values):
        return {**result, "reasons": ["NOT_A_CALLBACK_DECLARATION"]}
    composed = _returned_callback(tokens, text, project=project, source=source)
    if composed is not None:
        return composed
    # Locate one complete top-level declarator. An arbitrary macro call with
    # trailing typedef material (CRYPTO_ALIGN/Ppmd_Ref_Type) fails this test.
    cursor, candidates = 0, []
    while cursor < len(tokens):
        if values[cursor] != "(":
            cursor += 1
            continue
        end = pairs[cursor]
        if end + 1 < len(tokens) and values[end + 1] == "(":
            args_begin, args_end = end + 1, pairs[end + 1]
            inside = values[cursor + 1:end]
            names = [i for i in range(cursor + 1, end) if values[i] == name]
            if name and names:
                name_position = names[-1]
            elif parameter and not any(IDENTIFIER.fullmatch(v) and v not in QUALIFIERS | CONVENTION_WORDS for v in inside):
                name_position = None
            else:
                cursor = end + 1
                continue
            annotations = _annotations(tokens[args_end + 1:], project, source)
            if annotations is None:
                cursor = args_end + 1
                continue
            if name_position is not None:
                group_prefix = values[cursor + 1:name_position]
                group_suffix = values[name_position + 1:end]
            else:
                group_prefix, group_suffix = inside, []
            # A callback array has an underlying target signature too, but
            # its storage is explicitly an array and cannot use a scalar
            # callback factory. No array bound is evaluated here.
            if group_suffix and group_suffix[0] != "[":
                cursor = args_end + 1
                continue
            convention = [v for v in group_prefix if v not in QUALIFIERS and v != "*"]
            if not all(IDENTIFIER.fullmatch(v) for v in convention):
                cursor = args_end + 1
                continue
            is_typedef = "typedef" in values[:cursor]
            if "*" not in group_prefix and not is_typedef and not parameter:
                cursor = args_end + 1
                continue
            candidates.append((cursor, args_begin, args_end, group_prefix.count("*"),
                               convention, group_suffix, "parenthesized", annotations))
        elif cursor > 0 and name is not None and values[cursor - 1] == name:
            annotations = _annotations(tokens[end + 1:], project, source)
            if annotations is None:
                cursor = end + 1
                continue
            if "typedef" not in values[:cursor - 1] and not parameter:
                cursor = end + 1
                continue
            candidates.append((cursor - 1, cursor, end, 0, [], [], "function_type", annotations))
        cursor = end + 1
    if len(candidates) != 1:
        return {**result, "reasons": ["CALLBACK_DECLARATOR_NOT_UNIQUE" if candidates else "NOT_A_COMPLETE_CALLBACK_DECLARATOR"]}
    prefix_end, args_begin, args_end, pointer_count, convention, array_suffix, kind, annotations = candidates[0]
    if kind == "function_type":
        expanded = _expand_declaration_macro(text, name, project, source)
        if expanded is not None:
            return expanded
    return_type = _return_spelling(tokens[:prefix_end])
    if not return_type or any(v in return_type for v in ("(", ")", "[", "]")):
        return {**result, "reasons": ["CALLBACK_RETURN_DECLARATOR_REQUIRES_RESOLUTION"]}
    # These words can appear before a non-parenthesized function typedef.
    prefix_conventions = [v for v in return_type.split() if v in CONVENTION_WORDS]
    convention += prefix_conventions
    return_type = " ".join(v for v in return_type.split() if v not in CONVENTION_WORDS)
    if not return_type:
        return {**result, "reasons": ["CALLBACK_RETURN_TYPE_MISSING"]}
    args = tokens[args_begin + 1:args_end]
    parameters = census.params_from(args)
    prototype = "UNSPECIFIED" if not args else "VARIADIC" if any(p.get("variadic") for p in parameters) else "FIXED"
    reasons = []
    if prototype == "UNSPECIFIED":
        reasons.append("C99_EMPTY_PARAMETER_LIST_REQUIRES_PROTOTYPE")
    elif prototype == "VARIADIC":
        reasons.append("VARIADIC_REQUIRES_FINITE_SPECIALIZATION")
    if any(not p.get("c_type") or p.get("c_type") == "void" for p in parameters):
        reasons.append("INVALID_OR_UNRESOLVED_CALLBACK_PARAMETER")
    if any(not re.search(r"[A-Za-z_]\w*", p.get("c_type", "")) and not p.get("variadic") for p in parameters):
        return {**result, "reasons": ["CALLBACK_PARAMETER_TYPE_MISSING"]}
    facts, missing = [], set()
    for word in convention:
        shape = _macro_shape(word, project, source)
        for fact in shape["evidence"]:
            if fact not in facts:
                facts.append(fact)
        missing.update(shape["unresolved"])
        if pointer_count is not None:
            pointer_count = None if shape["pointer_count"] is None else pointer_count + shape["pointer_count"]
    if pointer_count is None:
        reasons.append("CALLING_CONVENTION_POINTER_SHAPE_REQUIRES_PROFILE")
    if pointer_count is not None and pointer_count > 1:
        reasons.append("INDIRECT_CALLBACK_TYPE_REQUIRES_SLOT_ADAPTER")
    return {
        "status": "PARTIAL" if reasons else "COMPLETE", "reasons": reasons,
        "c_signature": text, "return_type": return_type, "parameters": parameters,
        "prototype_kind": prototype, "declarator_kind": kind,
        "pointer_depth": pointer_count,
        "array_suffix": " ".join(array_suffix),
        "declaration_annotations": annotations,
        "calling_convention": {"tokens": convention, "macro_evidence": facts,
                               "unresolved_macros": sorted(missing), "selected_abi": "NOT_SELECTED"},
    }


def _plan(entry, placement, aliases, parsed, plan=None):
    """Preserve reviewed semantic annotations when the census agrees."""
    source_parameters = entry.get("parameters", [])
    matches = (census.normalize(entry.get("return_type") or "") == census.normalize(parsed["return_type"])
               and len(source_parameters) == len(parsed["parameters"]) and all(
        census.normalize(a.get("declaration", "")) == census.normalize(b.get("declaration", ""))
        for a, b in zip(source_parameters, parsed["parameters"])))
    if plan is not None and matches:
        return deepcopy(plan["parameters"]), deepcopy(plan["return"])
    source = deepcopy(entry)
    source.update(classification="callback", publish_candidate=False, pub_candidate=False,
                  signature=parsed["c_signature"], return_type=parsed["return_type"],
                  parameters=deepcopy(source_parameters if matches else parsed["parameters"]))
    typed = adapters.make_plan(source, placement, aliases or {})
    return typed["parameters"], typed["return"]


def callback_contract(entry, placement, aliases=None, project=None, plan=None):
    """Describe one named callback record; no source/catalogue is mutated.

    ``plan`` may be its existing typed plan, preserving reviewed scalar alias
    and domain-resource evidence. Every variant remains in ``variants``;
    incompatible formal/return/calling-convention shapes require selection.
    """
    result = {"id": entry["id"], "component": entry["component"],
              "symbol": entry["name"], "source": deepcopy(entry.get("source", {})),
              "conditions": deepcopy(entry.get("conditions", [])),
              "classification": entry.get("classification", "callback"),
              "status": "NOT_CALLBACK", "reasons": [],
              "factory_eligible": False,
              "c_signature": entry.get("signature", ""),
              "native_admission": "NOT_GRANTED", "lmx_execution": "NOT_RUN"}
    if entry.get("classification") != "callback":
        result["reasons"] = ["NOT_A_CALLBACK_CATALOGUE_ENTRY"]
        return result
    parsed = _read_declarator(entry.get("signature", ""), entry["name"],
                              project=project, source=entry.get("source", {}).get("path", ""))
    result.update(parsed)
    if parsed["status"] == "NOT_CALLBACK" or "parameters" not in parsed:
        return result
    parameters, returned = _plan(entry, placement, aliases, parsed, plan)
    result["parameters"], result["return"] = parameters, returned
    variants, shapes = [], set()
    for declaration in entry.get("declarations", []):
        parsed_variant = _read_declarator(declaration.get("signature", ""), entry["name"],
            project=project, source=declaration.get("source", entry.get("source", {})).get("path", ""))
        variants.append({"c_signature": declaration.get("signature", ""),
            "source": deepcopy(declaration.get("source", {})),
            "conditions": deepcopy(declaration.get("conditions", [])),
            "status": parsed_variant["status"], "reasons": parsed_variant["reasons"]})
        if parsed_variant["status"] == "NOT_CALLBACK" or "parameters" not in parsed_variant:
            shapes.add(("unresolved_variant", declaration.get("signature", "")))
        else:
            shapes.add((parsed_variant["return_type"],
                tuple(p.get("c_type") for p in parsed_variant["parameters"]),
                parsed_variant["prototype_kind"],
                tuple(parsed_variant["calling_convention"]["tokens"]),
                parsed_variant["pointer_depth"], parsed_variant["array_suffix"]))
    result["variants"] = variants
    if len(shapes) > 1:
        result["status"] = "PARTIAL"
        result["reasons"].append("CALLBACK_VARIANTS_REQUIRE_SELECTED_CONTRACT")
    result["factory_eligible"] = (result["status"] == "COMPLETE"
        and result.get("pointer_depth") in (0, 1) and not result.get("array_suffix"))
    return result


def _unwrap(value, fallback):
    if isinstance(value, (tuple, list)) and len(value) == 2:
        return value[0], value[1]
    return value, fallback


_LOOKUP_CACHE = OrderedDict()


def _callback_name_index(lookup, placement, aliases, project):
    """One bounded index per supplied mapping, including expanded typedefs."""
    key = (id(lookup), str(Path(project).resolve()) if project else "")
    cached = _LOOKUP_CACHE.get(key)
    if cached is not None and cached[0] is lookup:
        _LOOKUP_CACHE.move_to_end(key)
        return cached[1]
    names = {}
    for reference, value in lookup.items():
        entry, own_placement = _unwrap(value, placement)
        if entry.get("classification") != "callback" or not re.search(r"\btypedef\b", entry.get("signature", "")):
            continue
        # Simple pointer typedefs already have canonical names. Declaration
        # macros are few and require expansion before finding their true name.
        name = entry["name"]
        if "(*" not in entry.get("signature", "").replace(" ", "") and re.search(r"\btypedef\s+" + re.escape(name) + r"\s*\(", entry.get("signature", "")):
            contract = callback_contract(entry, own_placement, aliases, project)
            name = contract.get("declared_target_name", name)
            if contract["status"] == "NOT_CALLBACK":
                continue
        names.setdefault((entry["component"], name), []).append(reference)
    _LOOKUP_CACHE[key] = (lookup, names)
    while len(_LOOKUP_CACHE) > 8:
        _LOOKUP_CACHE.popitem(last=False)
    return names


def _slot_shape(parameter, contract, type_name=None):
    """Count pointer indirection outside a function-pointer typedef."""
    spelling = parameter.get("c_type") or ""
    if type_name:
        tokens = [t[0] for t in _tokens(spelling)]
        if tokens.count(type_name) != 1:
            return {"slot_kind": "unresolved", "indirection": None,
                    "reasons": ["CALLBACK_TYPE_NAME_NOT_UNIQUE_IN_PARAMETER"]}
        remaining = [v for v in tokens if v != type_name and v not in QUALIFIERS]
        if any(v in {"(", ")"} for v in remaining):
            return {"slot_kind": "unresolved", "indirection": None,
                    "reasons": ["NESTED_CALLBACK_SLOT_DECLARATOR"]}
        if "[" in remaining:
            return {"slot_kind": "callback_array", "indirection": None,
                    "reasons": ["CALLBACK_ARRAY_EXTENT_AND_LIFETIME_REQUIRED"]}
        if any(v != "*" for v in remaining):
            return {"slot_kind": "unresolved", "indirection": None,
                    "reasons": ["CALLBACK_SLOT_QUALIFIER_REQUIRES_PROFILE"]}
        base = contract.get("pointer_depth")
        if base is None:
            return {"slot_kind": "unresolved", "indirection": None,
                    "reasons": ["CALLBACK_TYPE_POINTER_DEPTH_UNKNOWN"]}
        depth = base + len(remaining)
        # A function-type parameter without an explicit star adjusts to one
        # function pointer under C's ordinary parameter rule.
        depth = max(1, depth)
    else:
        if contract.get("array_suffix"):
            return {"slot_kind": "callback_array", "indirection": None,
                    "reasons": ["CALLBACK_ARRAY_EXTENT_AND_LIFETIME_REQUIRED"]}
        depth = contract.get("pointer_depth")
        if depth is None:
            return {"slot_kind": "unresolved", "indirection": None,
                    "reasons": ["CALLBACK_TYPE_POINTER_DEPTH_UNKNOWN"]}
        depth = max(1, depth)
    return {"slot_kind": "direct_callback_value" if depth == 1 else "callback_pointer_cell",
            "indirection": depth - 1,
            "reasons": [] if depth == 1 else ["CALLBACK_SLOT_DIRECTION_OWNERSHIP_REQUIRED"]}


def callback_slots(entry, placement, callback_entries_by_id, aliases=None, project=None):
    """Return callback-bearing parameter slots, including inline declarators.

    Lookup values may be entries or ``(entry, placement)`` pairs. A referenced
    callback typedef is resolved only inside the enclosing component. Each
    result distinguishes direct callable values from pointers to output/inout
    slots and callback arrays; the latter never acquire ``factory_eligible``.
    """
    results = []
    names = adapters.lmx_names(entry.get("parameters", []))
    type_names = _callback_name_index(callback_entries_by_id, placement, aliases, project)
    for position, parameter in enumerate(entry.get("parameters", [])):
        refs = parameter.get("callback_type_refs", [])
        inferred_refs = False
        if not refs:
            type_identifiers = {t[0] for t in _tokens(parameter.get("c_type") or "") if IDENTIFIER.fullmatch(t[0])}
            refs = sorted({reference for type_name in type_identifiers
                           for reference in type_names.get((entry["component"], type_name), ())})
            inferred_refs = bool(refs)
        inline_shape = bool(re.search(r"\([^)]*\*[^)]*\)\s*\(", parameter.get("declaration", "")))
        if not refs and not parameter.get("callback") and not inline_shape:
            continue
        descriptor = {"id": entry["id"] + "_parameter_" + str(position),
            "entry_id": entry["id"], "component": entry["component"],
            "position": position, "c_name": parameter.get("name", ""),
            "lmx_name": names[position], "c_type": parameter.get("c_type"),
            "declaration": parameter.get("declaration", ""),
            "source": deepcopy(entry.get("source", {})), "callback_type_refs": list(refs),
            "inferred_callback_type_refs": inferred_refs,
            "target_catalog_id": None,
            "status": "PARTIAL", "reasons": [], "contracts": [], "factory_eligible": False}
        if refs:
            shapes = []
            for reference in refs:
                candidate = callback_entries_by_id.get(reference)
                if candidate is None:
                    descriptor["reasons"].append("CALLBACK_TYPE_REFERENCE_MISSING")
                    continue
                callback, callback_placement = _unwrap(candidate, placement)
                if callback.get("component") != entry["component"]:
                    descriptor["reasons"].append("CROSS_COMPONENT_CALLBACK_TYPE_REFERENCE")
                    continue
                contract = callback_contract(callback, callback_placement, aliases, project)
                descriptor["contracts"].append(contract)
                shapes.append(_slot_shape(parameter, contract, contract.get("declared_target_name", callback["name"])))
            if len(shapes) == 1:
                shape = shapes[0]
                if len(refs) == 1 and descriptor["contracts"][0]["status"] != "NOT_CALLBACK":
                    descriptor["target_catalog_id"] = refs[0]
                descriptor.update({k: v for k, v in shape.items() if k != "reasons"})
                descriptor["reasons"].extend(shape["reasons"])
            else:
                descriptor.update(slot_kind="unresolved", indirection=None)
                descriptor["reasons"].append("CALLBACK_TYPE_REFERENCE_NOT_UNIQUE")
        else:
            parsed = _read_declarator(parameter.get("declaration", ""),
                parameter.get("name") if parameter.get("name_in_source", True) else None,
                project=project, source=entry.get("source", {}).get("path", ""), parameter=True)
            if parsed["status"] == "NOT_CALLBACK":
                descriptor.update(status="NOT_CALLBACK", reasons=parsed["reasons"],
                                  slot_kind="not_callback", indirection=None)
                results.append(descriptor)
                continue
            callback = {**entry, "id": descriptor["id"], "name": parameter.get("name", names[position]),
                "classification": "callback", "signature": parsed["c_signature"],
                "return_type": parsed["return_type"], "parameters": parsed["parameters"],
                "declarations": [], "variant_count": 1,
                "publish_candidate": False, "pub_candidate": False}
            typed_parameters, typed_return = _plan(callback, placement, aliases, parsed)
            contract = {**parsed, "id": callback["id"], "component": entry["component"],
                "symbol": callback["name"], "source": deepcopy(entry.get("source", {})),
                "conditions": deepcopy(entry.get("conditions", [])),
                "parameters": typed_parameters, "return": typed_return,
                "native_admission": "NOT_GRANTED", "lmx_execution": "NOT_RUN", "variants": []}
            descriptor["contracts"].append(contract)
            shape = _slot_shape(parameter, contract)
            descriptor.update({k: v for k, v in shape.items() if k != "reasons"})
            descriptor["reasons"].extend(shape["reasons"])
        for contract in descriptor["contracts"]:
            descriptor["reasons"].extend(contract["reasons"])
        descriptor["reasons"] = list(dict.fromkeys(descriptor["reasons"]))
        descriptor["status"] = "COMPLETE" if descriptor["contracts"] and not descriptor["reasons"] else "PARTIAL"
        descriptor["factory_eligible"] = (descriptor["status"] == "COMPLETE" and descriptor.get("slot_kind") == "direct_callback_value")
        results.append(descriptor)
    return results

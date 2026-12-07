#!/usr/bin/env python3
"""Small, evidenced C type normalizations; never native-call admission.

The raw declaration remains the source identity. Only retained annotation
definitions, exact one-step declaration macros and proved C line splices are
resolved. Unknown or profile-dependent macros keep their source requirement.
"""
from __future__ import annotations

from functools import lru_cache
import hashlib
from pathlib import Path
import re

import extract_inventory as census


PROJECT = Path(__file__).resolve().parents[3]
IDENT = re.compile(r"[A-Za-z_]\w*\Z")
SDL_HEADER = "third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h"
SDL_ANNOTATIONS = {
    "SDL_IN_BYTECAP": "_In_bytecount_",
    "SDL_INOUT_Z_CAP": "_Inout_z_cap_",
    "SDL_OUT_Z_CAP": "_Out_z_cap_",
    "SDL_OUT_CAP": "_Out_cap_",
    "SDL_OUT_BYTECAP": "_Out_bytecap_",
    "SDL_OUT_Z_BYTECAP": "_Out_z_bytecap_",
    "SDL_PRINTF_FORMAT_STRING": "_Printf_format_string_",
    "SDL_SCANF_FORMAT_STRING": "_Scanf_format_string_impl_",
}
TYPE_ONLY_REASON = "source types are resolved; a native adapter body and its admission have not been generated for this retained contract"


def tokens(text):
    return [(m[0], m.start(), m.end()) for m in census.TOKEN.finditer(text)]


def pairs(words):
    found, stack = {}, []
    for i, token in enumerate(words):
        value = token[0]
        if value in ("(", "["):
            stack.append((value, i))
        elif value in (")", "]"):
            if not stack or stack[-1][0] != (")" == value and "(" or "["):
                return None
            _, start = stack.pop()
            found[start] = i
    return None if stack else found


def source_fact(project, path, line):
    raw = (Path(project) / path).read_bytes()
    return {"path": path, "line": line, "sha256": hashlib.sha256(raw).hexdigest()}


@lru_cache(maxsize=256)
def macro_definitions(project, source):
    """Retain all branches in the declaration's own public header."""
    path = Path(project) / source
    if not path.is_file():
        return {}
    raw = path.read_text(encoding="utf-8", errors="replace")
    conditions = census.conditions_by_line(raw)
    facts = {}
    spliced, offsets = census.splice_source(raw)
    for start, _, logical in census.logical_preprocessor(census.clean_comments(spliced)):
        match = re.match(r"\s*#\s*define\s+([A-Za-z_]\w*)(.*)", logical, re.S)
        if not match:
            continue
        name, tail = match.groups()
        parameters = None
        if tail.startswith("("):
            end = tail.find(")")
            if end < 0:
                continue
            parameters = [p.strip() for p in tail[1:end].split(",")]
            tail = tail[end + 1:]
        line = raw.count("\n", 0, offsets[start]) + 1
        fact = {"macro": name, "parameters": parameters,
                "replacement": census.normalize(tail),
                "source": source_fact(project, source, line),
                "conditions": list(conditions.get(line, ()))}
        facts.setdefault(name, []).append(fact)
    return facts


def _annotation(words, entry, project):
    name = words[0][0] if words else ""
    if (entry.get("component") != "platform_extra:sdl3" or name not in SDL_ANNOTATIONS
            or entry.get("source", {}).get("path") != SDL_HEADER):
        return None
    facts = macro_definitions(str(project), SDL_HEADER).get(name, [])
    if not facts:
        return None
    end = 1
    functionlike = len(words) > 1 and words[1][0] == "("
    if functionlike:
        matched = pairs(words)
        if matched is None or 1 not in matched:
            return None
        end = matched[1] + 1
    for fact in facts:
        if (fact["parameters"] is not None) != functionlike:
            return None
        replacement = fact["replacement"]
        expected = SDL_ANNOTATIONS[name]
        if replacement and not (replacement == expected if not functionlike else
                re.fullmatch(re.escape(expected) + r"\(\s*" + re.escape(fact["parameters"][0]) + r"\s*\)", replacement)):
            return None
    return end, {"kind": "analysis_annotation", "text": census.render(words[:end]), "definitions": facts}


def _macro(words, entry, project):
    matched = pairs(words)
    if (len(words) < 3 or not IDENT.fullmatch(words[0][0]) or words[1][0] != "("
            or matched is None or matched.get(1) != len(words) - 1):
        return None
    source = entry.get("source", {}).get("path", "")
    facts = macro_definitions(str(project), source).get(words[0][0], [])
    if not facts or any(f["parameters"] is None for f in facts):
        return None
    choices = {(tuple(f["parameters"]), f["replacement"]) for f in facts}
    if len(choices) != 1:
        return None
    formal, replacement = next(iter(choices))
    if not formal or not all(IDENT.fullmatch(p) for p in formal) or "#" in replacement:
        return None
    actual = census.split_balanced(words[2:-1])
    if len(actual) != len(formal):
        return None
    substitutions = dict(zip(formal, actual))
    expanded = []
    for token in tokens(replacement):
        expanded.extend(substitutions.get(token[0], [token]))
    if pairs(expanded) is None or census.render(expanded) == census.render(words):
        return None
    return expanded, {"kind": "declaration_macro", "text": census.render(words), "definitions": facts}


@lru_cache(maxsize=32)
def declarations(project, source):
    path = Path(project) / source
    if not path.is_file():
        return []
    raw = path.read_text(encoding="utf-8", errors="replace")
    return [dict(row, line=raw.count("\n", 0, row["offset"]) + 1)
            for row in census.declarations(raw)]


def _splice(source, parameter, entry, project):
    path = entry.get("source", {}).get("path", "")
    if "\\" not in source or not (Path(project) / path).is_file():
        return None
    raw = (Path(project) / path).read_text(encoding="utf-8", errors="replace")
    if not re.search(r"\\\r?\n", raw):
        return None
    selected = [row for row in declarations(str(project), path)
                if row["name"] == entry.get("name")
                and row["line"] == entry.get("source", {}).get("line")]
    if len(selected) != 1:
        return None
    found = [p for p in selected[0]["parameters"] if p["name"] == parameter.get("name")]
    if len(found) != 1 or census.normalize(source.replace("\\", " ")) != found[0]["c_type"]:
        return None
    return found[0]["c_type"], {"kind": "c_line_splice", "source": source_fact(project, path, selected[0]["line"]),
                                  "signature": selected[0]["signature"]}


def resolve_parameter(parameter, entry, project=None):
    """Return a proved normalization or None; raw spelling is never mutated."""
    project = Path(project or PROJECT).resolve()
    source = parameter.get("c_type")
    if not isinstance(source, str) or source == "...":
        return None
    words, evidence = tokens(source), []
    splice = _splice(source, parameter, entry, project)
    if splice:
        fixed, fact = splice
        words = tokens(fixed)
        evidence.append(fact)
    while words:
        result = _annotation(words, entry, project)
        if not result:
            break
        end, fact = result
        evidence.append(fact)
        words = words[end:]
    macro = _macro(words, entry, project)
    if macro:
        words, fact = macro
        evidence.append(fact)
    resolved = census.render(words)
    if not evidence or not resolved:
        return None
    return {"source_c_type": source, "resolved_c_type": resolved,
            "kind": "source_normalization", "evidence": evidence}


def contract(parameter, entry, lmx_type, resolution=None, project=None):
    """Link every added type to its exact language/library implementation input."""
    project = Path(project or PROJECT).resolve()
    source = entry.get("source", {})
    variadic = parameter.get("c_type") == "..."
    result = {"c_name": parameter.get("name", ""), "source_c_type": parameter.get("c_type"),
              "resolved_c_type": (resolution or {}).get("resolved_c_type", parameter.get("c_type")),
              "lmx_type": lmx_type, "kind": "variadic_array" if variadic else "native_type_contract",
              "native_admission": "NOT_GRANTED",
              "backend": {"component": entry["component"], "header": entry.get("canonical_header", ""),
                          "targets": list(entry.get("targets", []))},
              "evidence": list((resolution or {}).get("evidence", []))}
    if source.get("path") and (project / source["path"]).is_file():
        result["backend"]["source"] = source_fact(project, source["path"], source["line"])
    if variadic:
        result["backend"]["carrier"] = {"type": "[]lmx", "source": "docs/spec/L2_spec_en.md", "section": "20"}
        result["requirements"] = ["one ordinary array of lmx links to typed Structures; finite typed C specialization with default argument promotions", "C va_list is a separate native type"]
    elif resolution:
        result["kind"] = "source_normalization"
    return result

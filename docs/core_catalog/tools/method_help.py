#!/usr/bin/env python3
"""Source-derived method help for the native adapter sources.

This module reads declarations and their adjacent documentation. It does not
infer ownership from a parameter name, execute examples, or treat a call shape
as a tested program. Generated files are reviewable projections of pinned input.
"""
from __future__ import annotations

from bisect import bisect_right
from collections import Counter, defaultdict
from functools import lru_cache
import gzip
import hashlib
import html
import json
from pathlib import Path
import posixpath
import re
import subprocess
import textwrap
from urllib.parse import urlsplit

from call_syntax import format_actuals
from package_notation import package_code, package_path, package_type, source_path

FORMAT = "lmx.native-method-help.v1"
TRANSLATION_FORMAT = "lmx.native-method-help-translations.v1"
RUSSIAN_TRANSLATIONS = Path(__file__).resolve().parents[1] / "bindings/method_help.ru.json"
COMMENT = re.compile(r"/\*.*?\*/|(?m:^[ \t]*//[^\n]*(?:\n[ \t]*//[^\n]*)*)", re.S)
PARAM = re.compile(r"^[@\\]param(?:\s*\[([^]]+)\])?\s+([A-Za-z_]\w*)\s*(.*)$")
GNOME_PARAM = re.compile(r"^@([A-Za-z_]\w*):\s*(.*)$")
TAG = re.compile(r"^[@\\]([A-Za-z]+)\b\s*(.*)$")
C_NONCODE = re.compile(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', re.S)
CODE_HEADS = {"return", "if", "else", "for", "while", "switch", "case", "goto", "do", "break", "continue", "throw"}


def declaration_prefix(value):
    """A declaration's type/storage lines may precede its census name line."""
    value = re.sub(r"(?m)^[ \t]*#[^\n]*", "", value).strip()
    if not value:
        return True
    if any(token in CODE_HEADS for token in re.findall(r"[A-Za-z_]\w*", value)):
        return False
    return bool(re.fullmatch(r"[A-Za-z_][A-Za-z_0-9\s*]*", value))


def split_c_parameters(value):
    parts, start, depth = [], 0, 0
    for pos, char in enumerate(value):
        if char in "([":
            depth += 1
        elif char in ")]":
            depth -= 1
        elif char == "," and depth == 0:
            parts.append(value[start:pos].strip())
            start = pos + 1
    parts.append(value[start:].strip())
    if parts == ["void"]:
        return []
    return parts


def parameter_shape(value):
    """Read the named formal of a definition; unsupported forms stay unknown."""
    value = value.strip()
    callback = re.search(r"\(\s*\*\s*([A-Za-z_]\w*)\s*\)", value)
    match = callback or re.search(r"\b([A-Za-z_]\w*)\s*(?:\[[^]]*\]\s*)*$", value)
    if not match:
        return None
    name = match[1]
    begin, end = match.span(1)
    typ = value[:begin] + value[end:]
    if not typ.strip():
        return None
    return name, typ


def normalized_c_type(value):
    value = re.sub(r"\bregister\s+", "", value)
    return re.sub(r"\s+", "", value)


def comment_definition_index(path):
    """Index exact C definitions with their own adjacent comment, never uses."""
    text, offsets, comments, _, _ = source_file(str(path))
    result = defaultdict(list)
    for begin, end, raw in comments:
        own_line = offsets[bisect_right(offsets, begin) - 1]
        if text[own_line:begin].strip():
            continue
        clean = clean_comment(raw)
        if not re.search(r"[A-Za-z]", clean) or re.search(r"copyright|SPDX-License|permission is hereby|redistribution and use", clean, re.I):
            continue
        tail = text[end:end + 8192]
        # Type/storage prefixes contain no statement, assignment or body edge.
        boundary = re.search(r"[;{}=]", tail)
        head = tail[:boundary.start()] if boundary else tail
        for match in re.finditer(r"\b([A-Za-z_]\w*)\s*\(", head):
            name = match[1]
            prefix = head[:match.start()]
            if not prefix.strip() or not declaration_prefix(prefix):
                continue
            depth, position = 1, match.end()
            while position < len(tail) and depth:
                depth += (tail[position] == "(") - (tail[position] == ")")
                position += 1
            if depth or not re.match(r"\s*\{", tail[position:position + 80]):
                continue
            arguments = split_c_parameters(tail[match.end():position - 1])
            shapes = [parameter_shape(arg) for arg in arguments]
            if any(shape is None for shape in shapes):
                continue
            parsed = parse_comment(raw)
            if not any((parsed["description"], parsed["parameters"], parsed["returns"], parsed["notes"])):
                continue
            result[name].append({"parsed": parsed, "parameters": shapes, "path": str(path),
                                 "line": bisect_right(offsets, begin),
                                 "definition_line": bisect_right(offsets, end + match.start())})
            break
    return result


@lru_cache(maxsize=8)
def macro_definitions(path):
    text = source_file(str(path))[0]
    rows, result, pos = text.splitlines(), {}, 0
    while pos < len(rows):
        match = re.match(r"\s*#define\s+([A-Za-z_]\w*)\(([^)]*)\)\s*(.*)", rows[pos])
        if not match:
            pos += 1
            continue
        name, formals, first = match.groups()
        line, body = pos + 1, [first.rstrip().removesuffix("\\")]
        while rows[pos].rstrip().endswith("\\") and pos + 1 < len(rows):
            pos += 1
            body.append(rows[pos].rstrip().removesuffix("\\"))
        result[name] = {"formals": [v.strip() for v in formals.split(",")],
                        "body": "\n".join(body), "line": line}
        pos += 1
    return result


def macro_declaration_comment(path, line, symbol, parameters):
    """Prove simple NAME(suffix) token concatenation at the census invocation.

    The retained liquid-dsp header generates whole families this way. Both the
    name-mangling macro and its ## concatenator are checked, then the exact
    generated prototype and its immediately preceding comments are located.
    """
    text, offsets, _, _, digest = source_file(str(path))
    if not 1 <= line <= len(offsets):
        return None
    written = text[offsets[line - 1]:offsets[line - 1] + 4096].lstrip()
    opening = re.match(r"([A-Z_][A-Z_0-9]*)\s*\(", written)
    if not opening:
        return None
    depth, end = 1, opening.end()
    while end < len(written) and depth:
        depth += (written[end] == "(") - (written[end] == ")")
        end += 1
    invocation = re.fullmatch(r"([A-Z_][A-Z_0-9]*)\s*\((.*)\)", written[:end], re.S) if not depth else None
    if not invocation:
        return None
    macros = macro_definitions(str(path))
    api = macros.get(invocation[1])
    actuals = split_c_parameters(invocation[2])
    if not api or len(api["formals"]) != len(actuals):
        return None
    substitutions = dict(zip(api["formals"], actuals))
    for formal, actual in substitutions.items():
        mangle = macros.get(actual)
        if not mangle or len(mangle["formals"]) != 1:
            continue
        recipe = re.fullmatch(r"\s*([A-Za-z_]\w*)\s*\(\s*([A-Za-z_]\w*)\s*,\s*([A-Za-z_]\w*)\s*\)\s*", mangle["body"])
        concat = macros.get(recipe[1]) if recipe else None
        if not recipe or recipe[3] != mangle["formals"][0] or not concat or len(concat["formals"]) != 2:
            continue
        expected_concat = concat["formals"][0] + "##" + concat["formals"][1]
        if re.sub(r"\s+", "", concat["body"]) != expected_concat or not symbol.startswith(recipe[2]):
            continue
        suffix = symbol[len(recipe[2]):]
        if not re.fullmatch(r"_[A-Za-z_0-9]+", suffix):
            continue
        body = api["body"]
        masked = C_NONCODE.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), body)
        occurrences = list(re.finditer(r"\b" + re.escape(formal) + r"\(\s*" + re.escape(suffix) + r"\s*\)\s*\(", masked))
        if len(occurrences) != 1:
            continue
        match = occurrences[0]
        depth, end = 1, match.end()
        while end < len(masked) and depth:
            depth += (masked[end] == "(") - (masked[end] == ")")
            end += 1
        if depth or not re.match(r"\s*;", masked[end:]):
            continue
        raw_arguments = split_c_parameters(body[match.end():end - 1])
        shapes = [parameter_shape(arg) for arg in raw_arguments]
        if len(shapes) != len(parameters) or any(shape is None for shape in shapes):
            continue
        if [s[0] for s in shapes] != [p.get("name") for p in parameters]:
            continue
        start = max(masked.rfind(";", 0, match.start()), masked.rfind("}", 0, match.start())) + 1
        comments = list(COMMENT.finditer(body, start, match.start()))
        if not comments:
            continue
        prefix = COMMENT.sub(" ", body[start:match.start()])
        prefix = re.sub(r"\b" + re.escape(formal) + r"\(\s*\)", recipe[2], prefix)
        if not declaration_prefix(prefix):
            continue
        joined = "\n".join(clean_comment(c.group()) for c in comments)
        parsed = parse_comment("/*\n" + joined + "\n*/")
        return parsed, api["line"] + body.count("\n", 0, comments[0].start()), digest
    return None


def ident(value):
    return re.sub(r"[^A-Za-z0-9_]", "_", value)


def clean_comment(raw):
    raw = re.sub(r"^/\*[*!]?", "", raw)
    raw = re.sub(r"\*/$", "", raw)
    lines = [re.sub(r"^\s*(?:\* ?|//[/!]?[ ]?)", "", line).rstrip()
             for line in raw.splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


def prose(value):
    value = re.sub(r"[@\\](?:a|b|c|e|p)\s+([\w.*]+)", r"`\1`", value)
    value = re.sub(r"[@\\]ref\s+([\w]+)", r"`\1`", value)
    value = re.sub(r"</?(?:p|br|pre|b|em|code|strong)[^>]*>", " ", value, flags=re.I)
    return html.unescape(value).strip()


def parse_comment(raw):
    """Keep parameter and result claims separate from general prose."""
    lines = clean_comment(raw).splitlines()
    general, returns, notes, parameters, examples = [], [], [], {}, []
    target = general
    code, code_language = None, "c"
    ignored = False
    for raw_line in lines:
        line = raw_line.strip()
        if re.match(r"^[@\\](?:code|verbatim)\b", line):
            code, code_language = [], "c"
            match = re.search(r"\{\.?([^}]+)\}", line)
            if match:
                code_language = match[1]
            continue
        if code is not None:
            if re.match(r"^[@\\]end(?:code|verbatim)\b", line):
                if code:
                    examples.append({"kind": "upstream_documentation", "language": code_language,
                                     "code": "\n".join(code),
                                     "note": "Example included in the pinned source documentation; not executed here."})
                code = None
            else:
                code.append(raw_line)
            continue
        param = PARAM.match(line)
        gnome_param = GNOME_PARAM.match(line)
        if param or gnome_param:
            direction, name, description = param.groups() if param else (None, *gnome_param.groups())
            parameters.setdefault(name, [])
            target = parameters[name]
            if direction:
                description = "[" + direction + "] " + description
            target.append(prose(description))
            ignored = False
            continue
        plain_return = re.match(r"^(?:Returns?|Return value)\s*:\s*(.*)$", line, re.I)
        if plain_return:
            target = returns
            target.append(prose(plain_return[1]))
            ignored = False
            continue
        tag = TAG.match(line)
        if tag:
            name, value = tag.groups()
            name = name.lower()
            if name in ("return", "returns", "retval", "result"):
                target = returns
            elif name in ("brief", "details", "description"):
                target = general
            elif name in ("note", "warning", "attention", "pre", "post", "invariant",
                          "since", "threadsafety", "sa", "see", "deprecated"):
                target = notes
                value = name + ": " + value
            else:
                ignored = name in ("file", "author", "copyright", "defgroup", "ingroup", "addtogroup", "name")
                if not ignored:
                    target = general
            if not ignored:
                target.append(prose(value))
            continue
        if not ignored:
            target.append(prose(raw_line))
    def joined(parts):
        value = "\n".join(parts).strip()
        value = re.sub(r"\n{3,}", "\n\n", value)
        return value
    return {"description": joined(general), "parameters": {k: joined(v) for k, v in parameters.items()},
            "returns": joined(returns), "notes": joined(notes), "examples": examples}


@lru_cache(maxsize=24)
def source_file(path):
    data = Path(path).read_bytes()
    text = data.decode("utf-8", errors="replace")
    offsets = [0] + [m.end() for m in re.finditer("\n", text)]
    comments = []
    for match in C_NONCODE.finditer(text):
        raw = match.group()
        if not raw.startswith(("/*", "//")):
            continue
        if raw.startswith("//") and comments and comments[-1][2].lstrip().startswith("//") and not text[comments[-1][1]:match.start()].strip():
            begin = comments[-1][0]
            comments[-1] = (begin, match.end(), text[begin:match.end()])
        else:
            comments.append((match.start(), match.end(), raw))
    return text, offsets, comments, [m[1] for m in comments], hashlib.sha256(data).hexdigest()


def declaration_comment(path, line, symbol):
    """Only an adjacent comment or a comment naming the exact symbol qualifies.

    An intervening declaration is a boundary. This deliberately refuses the
    tempting but incorrect 'last comment above this line' rule.
    """
    text, offsets, comments, ends, digest = source_file(str(path))
    if not 1 <= line <= len(offsets):
        return None
    start = offsets[line - 1]
    # Census line is the beginning of the declaration, which can span lines.
    stop = offsets[min(len(offsets) - 1, line + 14)] if line + 14 < len(offsets) else len(text)
    declaration = text[start:stop]
    symbol_match = re.search(r"\b" + re.escape(symbol) + r"\s*\(", declaration)
    if symbol_match is None:
        return None
    if re.search(r"[;{}]", declaration[:symbol_match.start()]):
        return None
    candidate = bisect_right(ends, start) - 1
    if candidate >= 0:
        begin, end, raw = comments[candidate]
        gap = text[end:start]
        comment_line_start = offsets[bisect_right(offsets, begin) - 1]
        trailing_previous_declaration = bool(text[comment_line_start:begin].strip())
        # Empty lines, linkage/export macros and preprocessor switches can
        # separate a documentation block from the actual declaration.
        gap = re.sub(r"(?m)^\s*#.*$", "", gap).strip()
        if declaration_prefix(gap) and not trailing_previous_declaration:
            clean = clean_comment(raw)
            if re.search(r"[A-Za-z]", clean) and not re.search(r"copyright|SPDX-License|permission is hereby|redistribution and use", clean, re.I):
                parsed = parse_comment(raw)
                description = parsed["description"]
                # Section dividers do not describe the first following method.
                heading_only = bool(re.search(r"={5,}|-{8,}", description)) and not parsed["parameters"] and len(re.sub(r"[^A-Za-z]", "", description)) < 70
                if not heading_only:
                    return parsed, bisect_right(offsets, begin), digest
    # Some APIs put a short contract directly after the prototype.
    semicolon = declaration.find(";", symbol_match.end())
    if semicolon >= 0:
        tail = declaration[semicolon + 1:].split("\n", 1)[0].strip()
        if tail.startswith("/*") and "*/" in tail:
            return parse_comment(tail[:tail.index("*/") + 2]), line, digest
    return None


def first_paragraph(value):
    value = re.sub(r"^\s*[A-Za-z_]\w*\s*\([^\n]*\)\s*:\s*", "", value)
    parts = [p.strip() for p in value.split("\n\n") if p.strip()]
    return re.sub(r"\s+", " ", parts[0]) if parts else ""


def combine_documentation(left, right):
    result = {}
    for key in ("description", "returns", "notes"):
        parts = list(dict.fromkeys(text for text in (left[key].strip(), right[key].strip()) if text))
        result[key] = "\n\n".join(parts)
    result["parameters"] = dict(right["parameters"])
    result["parameters"].update({name: value for name, value in left["parameters"].items() if value})
    seen, examples = set(), []
    for example in left["examples"] + right["examples"]:
        key = json.dumps(example, sort_keys=True)
        if key not in seen:
            examples.append(example)
            seen.add(key)
    result["examples"] = examples
    return result


def extract_named_parameter_rows(parsed, names):
    """Plain `_arg : meaning` rows occur in several retained C APIs."""
    parsed = dict(parsed, parameters=dict(parsed["parameters"]))
    remaining = []
    for line in parsed["description"].splitlines():
        match = re.match(r"^\s*([A-Za-z_]\w*)\s*:\s*(.+)$", line)
        if match and match[1] in names:
            parsed["parameters"].setdefault(match[1], match[2].strip())
        else:
            remaining.append(line)
    parsed["description"] = "\n".join(remaining).strip()
    return parsed


def usage_occurrences(text):
    """Locate names in usage code without matching comments or string text.

    This indexes occurrences, not a proof of C name resolution. The emitted
    excerpt is explicitly incomplete and links to its whole source program.
    """
    masked = C_NONCODE.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), text)
    offsets = [0] + [m.end() for m in re.finditer("\n", text)]
    result = {}
    for match in re.finditer(r"\b([A-Za-z_]\w*)\s*\(", masked):
        name = match[1]
        if name in {"if", "while", "for", "switch", "sizeof", "return"} or name in result:
            continue
        line = bisect_right(offsets, match.start())
        prefix = masked[offsets[line - 1]:match.start()].strip()
        # Refuse a bare C declaration prefix. Calls at statement start or in
        # an expression (assignment, condition or return) remain eligible.
        if prefix.startswith("#"):
            continue
        if prefix and re.fullmatch(r"[A-Za-z_*\s][A-Za-z_0-9*\s]*", prefix) and not prefix.startswith("return"):
            continue
        depth, end = 1, match.end()
        while end < len(masked) and depth:
            depth += (masked[end] == "(") - (masked[end] == ")")
            end += 1
        if re.match(r"\s*\{", masked[end: end + 120]):
            continue
        result[name] = line
    return result


def declaration_surfaces(entry):
    """Prefer exact compatible declaration surfaces, including header docs."""
    result, seen = [], set()
    parameters = tuple(p.get("c_type") for p in entry.get("parameters", []))
    for surface in [entry, *entry.get("declarations", [])]:
        source = surface.get("source", {})
        key = source.get("path"), source.get("line")
        if not all(key) or key in seen:
            continue
        if surface is not entry and (tuple(p.get("c_type") for p in surface.get("parameters", [])) != parameters or
                                     surface.get("return_type") != entry.get("return_type")):
            continue
        result.append(source)
        seen.add(key)
    return result


def _md(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


class HelpTranslations:
    """Exact-source translations; new prose requires an explicit translation."""

    def __init__(self, translations, source="Russian method-help catalogue", argument_revisions=None):
        if not isinstance(translations, dict) or any(
                not isinstance(key, str) or not key or
                not isinstance(value, str) or not value.strip()
                for key, value in translations.items()):
            raise ValueError(f"Invalid method-help translations in {source}")
        self.translations = translations
        self.argument_revisions = argument_revisions or {}
        self.source = source

    def __call__(self, text):
        if not text:
            return text
        try:
            return self.translations[text]
        except KeyError:
            preview = repr(text if len(text) <= 160 else text[:157] + "...")
            raise ValueError(f"Missing Russian method-help translation in {self.source}: {preview}") from None


@lru_cache(maxsize=4)
def load_translations(path=RUSSIAN_TRANSLATIONS):
    path = Path(path)
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"Missing Russian method-help catalogue: {path}") from None
    if (not isinstance(document, dict) or document.get("format") != TRANSLATION_FORMAT or
            document.get("language") != "ru"):
        raise ValueError(f"Unsupported method-help translation catalogue: {path}")
    return HelpTranslations(document.get("translations"), str(path), document.get("argument_revisions"))


def display_examples(record, compact=False):
    """Keep a call shape visible even when upstream examples fill the card."""
    examples = record.get("examples", [])
    call_shape = next((example for example in examples if example["kind"] == "call_shape"), None)
    if call_shape is None:
        return examples[:1 if compact else 3]
    ordinary = [example for example in examples if example["kind"] != "call_shape"]
    return ordinary[:1 if compact else 2] + [call_shape]


def record_translation_sources(record):
    """Yield prose used by a full card, excluding code, identifiers and URLs."""
    for argument in record.get("arguments", []):
        if argument.get("description") and not argument.get("description_ru"):
            yield argument["description"]
    for field in ("summary", "details", "returns", "notes"):
        if record.get(field):
            yield record[field]
    yield from record.get("native_build_requirements", [])
    if not record["available"]:
        yield from record.get("limitations", [])
    for example in display_examples(record):
        if example.get("note"):
            yield example["note"]
    for source in record.get("sources", []):
        if source.get("label"):
            yield source["label"]


def localized_help_file(path, language):
    """English keeps its existing URL; Russian uses a sibling with the same IDs."""
    base = re.sub(r"\.(?:en|ru)\.md$", ".md", path, flags=re.I)
    return base[:-3] + ".ru.md" if language.lower().startswith("ru") else base


def enrich_binding_contracts(records, bindings):
    """Project exact DATA types and first body locations into copied help rows."""
    available = bindings.get("entries", {})
    unavailable = bindings.get("unavailable", {})
    if available.keys() & unavailable.keys() or set(records) != available.keys() | unavailable.keys():
        raise ValueError("Method help and native binding identities differ")
    result = {}
    for eid, original in records.items():
        admitted = eid in available
        binding = available[eid] if admitted else unavailable[eid]
        if (original.get("id") != eid or original.get("available") != admitted or
                any(original.get(key) != binding.get(key) for key in ("component", "symbol"))):
            raise ValueError("Method-help identity differs from its binding: " + eid)
        data = binding.get("data", [])
        mappings = binding.get("parameter_mapping", [])
        if len(data) != len(mappings):
            raise ValueError("Native parameter mapping differs from DATA: " + eid)
        formals = {}
        for formal, mapping in zip(data, mappings):
            name = mapping.get("c_name")
            if (not name or name in formals or formal.get("name") != mapping.get("name") or
                    not formal.get("type")):
                raise ValueError("Invalid native DATA parameter mapping: " + eid)
            formals[name] = formal, mapping
        arguments, matched = [], set()
        for argument in original.get("arguments", []):
            argument = dict(argument)
            name = argument.get("c_name", argument["name"])
            if name in matched:
                raise ValueError("Duplicate method-help parameter: " + eid + ":" + name)
            if name in formals:
                formal, mapping = formals[name]
                if (argument.get("c_type") != mapping.get("c_type") or
                        admitted and argument["name"] != formal["name"]):
                    raise ValueError("Method-help parameter differs from native DATA: " + eid + ":" + name)
                argument.update(name=formal["name"], type=formal["type"])
                matched.add(name)
            elif admitted:
                raise ValueError("Method-help parameter has no native DATA field: " + eid + ":" + name)
            else:
                # A source declarator needs a retained, exact type mapping.
                argument.update(name=name, type="")
            arguments.append(argument)
        if matched != formals.keys() or admitted and len(arguments) != len(data):
            raise ValueError("Method-help parameters do not cover native DATA: " + eid)
        if admitted and [a["name"] for a in arguments] != [a["name"] for a in data]:
            raise ValueError("Method-help parameter order differs from native DATA: " + eid)
        record = dict(original, arguments=arguments,
                      lmx_return_type=binding.get("return") or
                      ("void" if binding.get("native_return_source", original.get("return_type")) == "void"
                       else original.get("lmx_return_type", "unknown")))
        record.pop("adapter_source", None)
        if admitted:
            path, line, body = (binding.get(key) for key in ("adapter_file", "body_line", "body_path"))
            if (not isinstance(path, str) or not path.startswith("bindings/") or
                    not path.endswith(".lm2") or ".." in path.split("/") or
                    not isinstance(line, int) or isinstance(line, bool) or line < 1 or not body):
                raise ValueError("Missing first native adapter declaration: " + eid)
            record["adapter_source"] = {"path": path, "line": line, "body_path": body}
            if type(binding.get("data_line")) is int and 0 < binding["data_line"] < line:
                record["adapter_source"]["data_line"] = binding["data_line"]
        result[eid] = record
    return result


def source_comment_lines(record):
    """Render a retained method record without re-reading its C headers."""
    lines = ["# Arguments:"]
    for arg in record["arguments"]:
        text = arg["name"] + " (" + arg["c_type"] + ")"
        if arg["description"]:
            text += ": " + re.sub(r"\s+", " ", arg["description"])
        lines.extend("#   " + part for part in textwrap.wrap(text, 110))
    if not record["arguments"]:
        lines.append("#   Unspecified C prototype." if record["argument_contract"] == "unspecified" else "#   None.")
    for requirement in record["native_build_requirements"]:
        lines.extend("# " + part for part in textwrap.wrap("Native build: " + requirement, 112))
    if record["summary"]:
        summary = record["summary"]
        if len(summary) > 340:
            summary = summary[:337].rsplit(" ", 1)[0] + "..."
        lines.extend("# " + part for part in textwrap.wrap(summary, 112))
    if record["returns"]:
        lines.extend("# " + part for part in textwrap.wrap("Result: " + re.sub(r"\s+", " ", record["returns"]), 112))
    lines.append("# Usage and sources: help/" + ident(record["component"]) + ".md#" + record["help_anchor"])
    return lines


def adapter_method_link(record, compact=False):
    """Link to the method body beside its DATA, never to a later alias."""
    label = "`" + record["symbol"] + "`"
    if not record["available"]:
        return label
    location = record.get("adapter_source")
    if not location:
        raise ValueError("Missing first native adapter declaration: " + record["id"])
    path = ("../../docs/core_catalog/" + location["path"] if compact else
            posixpath.relpath(location["path"], posixpath.dirname(record["help_file"])))
    return "[" + label + "](" + path + "#L" + str(location["line"]) + ")"


def reader_document(record, language, compact):
    return ("html/operators/method.md" if compact else
            "docs/core_catalog/" + localized_help_file(record["help_file"], language))


def adapter_source_link(record, language="en", compact=False):
    """Open verified method DATA, or the exact LMX description of a source-only API."""
    if not record["available"]:
        location = record.get("source_catalogue")
        if not location:
            return ""
        if location.get("role") != "description":
            raise ValueError("Invalid source-only LMX description: " + record["id"])
        path, line = location["path"], location["line"]
        label = "Описание LMX: " if language.startswith("ru") else "LMX description: "
    else:
        location = record.get("adapter_source")
        if not location:
            raise ValueError("Missing first native adapter declaration: " + record["id"])
        path = "docs/core_catalog/" + location["path"]
        data_line = location.get("data_line", record.get("typed_adapter", {}).get("data_line"))
        line = (data_line + bool(record["arguments"]) if type(data_line) is int and data_line > 0
                else location["line"])
        label = "LMX adapter: "
    from implementation_help import source_viewer_url
    label += Path(path).name + ":" + str(line)
    url = source_viewer_url(path, line, reader_document(record, language, compact), language)
    return "[" + label + "](" + url + ")"


def source_reference_link(source, record, language, compact, translate):
    """Pair every retained header with this method's verified adapter location."""
    from implementation_help import is_header_source, is_viewer_source, source_viewer_url
    label = (translate(source["label"]) if source.get("label") else
             Path(source["path"]).name + ":" + str(source["line"]))
    path = source.get("path")
    url = (source_viewer_url(path, source["line"], reader_document(record, language, compact), language)
           if path and is_viewer_source(path) else source["url"])
    link = "[" + label + "](" + url + ")"
    if is_header_source(path or urlsplit(url).path) and (adapter := adapter_source_link(record, language, compact)):
        link += " · " + adapter
    return link


def retained_reference_source(reference, record):
    """Resolve upstream provenance only from retained locations and byte proofs."""
    if (reference.get("match") == "byte_identical_upstream_source" and reference.get("source_sha256")
            and reference.get("source_path") is not None and reference.get("source_line") is not None):
        return {"path": reference["source_path"], "line": reference["source_line"],
                "sha256": reference["source_sha256"]}
    sources = list(record.get("sources", []))
    if record.get("source"):
        sources.append(record["source"])
    sources = [source for source in sources if source.get("path") and source.get("line")]
    for source in sources:
        if source.get("url") == reference["url"]:
            return source
    if reference.get("match") != "byte_identical_upstream_source" or not reference.get("source_sha256"):
        return None
    matches = [source for source in sources if source.get("sha256") == reference["source_sha256"]]
    anchor = re.fullmatch(r"L([0-9]+)(?:-L[0-9]+)?", urlsplit(reference["url"]).fragment)
    if anchor:
        matches = [source for source in matches if source["line"] == int(anchor[1])]
    locations = {(source["path"], source["line"]) for source in matches}
    return matches[0] if len(locations) == 1 else None


EXAMPLES = "help/library_examples.json"
GROUP_EXAMPLES = "help/group_examples.json"
CONDITIONS = "help/usage_conditions.json"
READER_INPUTS = (EXAMPLES, GROUP_EXAMPLES, CONDITIONS)


EXAMPLE_TYPE = (r"(?:const:\s*)?(?:(?:@|\[[^\[\]]*\])(?:\([1-9][0-9]*\))?)*"
                r"[A-Za-z_]\w*(?:[.\\][A-Za-z_]\w*)*")
EXAMPLE_DECLARATION = re.compile(r"^\s*(" + EXAMPLE_TYPE + r"):\s+[A-Za-z_]\w*(?:\s|$)")
EXAMPLE_SINGLE = re.compile(r"^\s*(?:const:\s*)?[A-Za-z_]\w*\s+:(?![=:])(" + EXAMPLE_TYPE + r")(?:\s|$)")
EXAMPLE_RETURN_TYPE = re.compile(r"^(\s*)return:\s+(" + EXAMPLE_TYPE + r")\s*$")


def example_type_registry(records):
    """Collect the current public bases, keeping real native contracts intact."""
    from native_type_table import load_table, split_public_type

    table = load_table()
    retired = {key: row["lmxType"] for key, row in table.rows.items()
               if key != row["lmxType"] and key not in table.by_name}
    bases, namespaces = set(table.by_name), set()
    for record in records.values():
        if not record.get("available") or not record.get("binding_path"):
            continue
        # The public method alias is directly inside its library namespace.
        namespace = record["binding_path"].rsplit("\\", 1)[0]
        namespaces.add(namespace)
        types = [record.get("lmx_return_type"),
                 *(argument.get("type") for argument in record.get("arguments", ()))]
        for typ in filter(None, types):
            _, _, base = split_public_type(typ)
            if base and base not in table.by_name:
                bases.add(base if "\\" in base else namespace + "\\" + base)
    return retired, bases, namespaces


def check_example_types(example, record, registry):
    """Reject obsolete TYPEs in authored snippets before either view renders."""
    from native_type_table import split_public_type

    retired, bases, namespaces = registry
    code = example["code"]
    for number, line in enumerate(code):
        match = EXAMPLE_SINGLE.match(line) or EXAMPLE_DECLARATION.match(line)
        typ = match[1] if match else None
        if returned := EXAMPLE_RETURN_TYPE.match(line):
            # A return value inside CODE is not a return TYPE declaration.
            following = next((row for row in code[number + 1:] if row.strip()), "")
            if re.fullmatch(re.escape(returned[1]) + r"[A-Za-z_]\w*:\s*", following):
                typ = returned[2]
        if typ is None:
            continue
        _, _, base = split_public_type(typ)
        base = source_path(base) if base else base
        if base in retired:
            raise ValueError("Obsolete example TYPE in " + record["id"] + ": " + typ +
                             "; use " + retired[base])
        if ("\\" in base and base.rsplit("\\", 1)[0] in namespaces and base not in bases):
            raise ValueError("Example TYPE has no current library declaration in " +
                             record["id"] + ": " + typ)


def check_example(example, record, *, preparation=False):
    """Require a callable adapter and one common fragment for both editions."""
    code = example.get("code")
    if (not isinstance(code, list) or not all(isinstance(line, str) for line in code)
            or not any(line.strip() for line in code)
            or any(not isinstance(example.get(lang), list) or len(example[lang]) != 2
                   or not all(isinstance(text, str) and text.strip() for text in example[lang])
                   for lang in ("ru", "en"))):
        raise ValueError("Review the worked example for " + record["id"])
    path = record.get("binding_path") or ""
    fragment = "\n".join(code)
    if preparation:
        # A declaration without an adapter can illustrate a calculation in
        # LMX, but must never be shown as callable via its short or C name.
        names = {record["symbol"], path.rsplit("\\", 1)[-1]} - {""}
        if record["available"] or any(re.search(r"(?<!\w)" + re.escape(name) + r"\s*\(", fragment)
                                      for name in names):
            raise ValueError("Invalid preparation example for " + record["id"])
    elif not record["available"] or not path or package_path(path) + "(" not in fragment:
        raise ValueError("Missing example call to the adapter for " + record["id"])


def reader_material(inputs, records):
    """Both displays use the same worked examples and C usage conditions."""
    examples = json.loads(inputs[EXAMPLES]) if EXAMPLES in inputs else {}
    group_examples = json.loads(inputs[GROUP_EXAMPLES]) if GROUP_EXAMPLES in inputs else {}
    conditions = json.loads(inputs[CONDITIONS]) if CONDITIONS in inputs else {}
    type_registry = example_type_registry(records)
    if EXAMPLES in inputs and set(examples) != {row["component"] for row in records.values()}:
        raise ValueError("Worked examples must cover exactly the libraries in the method index")
    for component, example in examples.items():
        record = records.get(example.get("method"))
        if not record or record["component"] != component:
            raise ValueError("Review the worked example for " + component)
        check_example(example, record)
        check_example_types(example, record, type_registry)
    for method, example in group_examples.items():
        if method not in records or example.get("method") != method:
            raise ValueError("Group example has no matching method: " + method)
        check_example(example, records[method], preparation=example.get("preparation") is True)
        check_example_types(example, records[method], type_registry)
    return examples, conditions, group_examples


def worked_fragment(example, language):
    lead, result = example["ru" if language.lower().startswith("ru") else "en"]
    return [lead, "", "```lm2", *example["code"], "```", "", result, ""]


def library_example(example, record, language, level=2, compact=False):
    ru = language.startswith("ru")
    anchor = "example-" + record["id"] if compact else "example"
    path = ("../../docs/core_catalog/" + localized_help_file(record["help_file"], language)
            if compact else "")
    title = ("Пример на LMX" if ru else "LMX example") + " · `" + record["symbol"] + "`"
    return ['<a id="' + anchor + '"></a>', "#" * level + " " + title, "",
            *worked_fragment(example, language),
            "[`" + record["symbol"] + "`](" + path + "#" + record["help_anchor"] + ")"]


def example_note(example, translate, language, conditions):
    """Keep example requirements and attribution separate from the build log."""
    note = example["note"]
    ru = language.startswith("ru")
    if example["kind"] == "call_shape":
        return ""
    if note.startswith("Excerpt from the original upstream usage program;"):
        license_text, _, requirement = note.split("License: ", 1)[1].partition(". Execution: NOT_RUN.")
        label = ("Лицензия примера — " if ru else "Example license — ") + license_text + "."
        if requirement:
            key = requirement.removeprefix(" Source prerequisites: ")
            label = conditions[key]["ru" if ru else "en"] + " " + label
        return label
    if note.startswith("Example included in the pinned source documentation;"):
        return ""
    if note.startswith("Source-grounded example from the component help. Expected result: "):
        value = note.split("Expected result: ", 1)[1].split(". Execution:", 1)[0]
        return ("Ожидаемый результат — " if ru else "Expected result — ") + "`" + value + "`."
    if note.startswith("Written LMX example: creates and releases"):
        return ("Подключите расширенный интерфейс Zstandard. Метод создаёт набор параметров, "
                "проверяет код состояния и освобождает набор. Сами данные при этом не сжимаются." if ru else
                "Enable the advanced Zstandard interface. The method creates a parameter set, checks "
                "the status and releases the set. Compression is a separate step.")
    if note.startswith("Written usage example based on the pinned implementation"):
        return ("Перед чтением заполните все используемые поля объекта." if ru else
                "Initialize all fields used by the example before reading them.")
    return translate(note)


def reader_source_prose(value):
    """Restore paragraphs in upstream comments without changing their claims.

    SQLite's doubled comment stars survived the original census. Its summary
    consequently contains the whole comment on one line, including metadata
    for SQLite's own documentation generator. Keep the source record intact;
    remove that presentation markup only in the reader projection.
    """
    preserved_code = []
    if "CAPI3REF:" in value:
        def preserve(match):
            preserved_code.append(match[0])
            return "\ue000" + str(len(preserved_code) - 1) + "\ue001"
        value = re.sub(r"<pre\b[^>]*>.*?</pre>|```.*?```|`[^`\n]*`", preserve, value, flags=re.I | re.S)
        value = re.sub(r"\b(?:CONSTRUCTOR|DESTRUCTOR|METHOD):\s*[A-Za-z_]\w*", "\n\n", value)
        value = re.sub(r"\bKEYWORDS:\s*(?:\{[^}]*\}\s*)+", "\n\n", value)
        value = re.sub(r"^\s*\*+\s*", "", value)
        value = re.sub(r"\s+\*\s+\*(?:\s+\*)*\s*", "\n\n", value)
        value = re.sub(r"\s+\*\s+", " ", value)
        value = re.sub(r"\s+\*$", "", value)
        value = value.replace("CAPI3REF: ", "")
        value = value.replace("^(", "").replace(")^", "")
        value = re.sub(r"(?<!\S)\^(?=[A-Za-z\[<*])", "", value)
        value = re.sub(r"\[\[[^\]]+\]\]", "", value)
        value = re.sub(r"</?(?:dl|ol|ul)[^>]*>", "\n\n", value, flags=re.I)
        value = re.sub(r"<dt[^>]*>", "\n\n#### ", value, flags=re.I)
        value = re.sub(r"</dt>", "\n\n", value, flags=re.I)
        value = re.sub(r"</?dd[^>]*>", "\n\n", value, flags=re.I)
        value = re.sub(r"<li[^>]*>", "\n- ", value, flags=re.I)
        value = re.sub(r"</li>", "\n", value, flags=re.I)
        value = re.sub(r"<h[1-6][^>]*>(.*?)</h[1-6]>", r"\n\n#### \1\n\n", value, flags=re.I)
        value = re.sub(r"\[(\w[^\]|]*)\|([^\]]+)\]",
                       lambda match: match[2].strip() + " (`" + match[1].strip() + "`)", value)
        # SQLite's unqualified bracket references are not Markdown links.
        value = re.sub(r"(?<![A-Za-z0-9_`])\[([A-Za-z_][^]\n]+)\]", lambda match: (
            "`" + match[1] + "`" if re.fullmatch(r"(?:sqlite3_\w+|SQLITE_\w+)(?:\(\))?", match[1])
            else match[1]), value)
    # These labels begin a new subject even when an upstream comment did not
    # include a blank line. Existing Markdown lists, tables and code survive.
    value = re.sub(r"(?<!\n)\s+(?=(?:Note|Warning|See also|Returns?|Примечание|Внимание):)",
                   "\n\n", value)
    paragraphs = []
    for paragraph in re.split(r"\n\s*\n", value.strip()):
        if len(paragraph) <= 700 or re.search(r"(?m)^\s*(?:[-*] |\d+\. |```|\||<|#)", paragraph):
            paragraphs.append(paragraph)
            continue
        # A long borrowed description may have no source paragraph markers.
        # Preserve complete sentences and keep each small group readable.
        sentences = re.split(r"(?<=[.!?])\s+(?=[A-ZА-ЯЁ])", paragraph)
        group = []
        for sentence in sentences:
            if group and (len(group) == 3 or len(" ".join(group + [sentence])) > 600):
                paragraphs.append(" ".join(group))
                group = []
            group.append(sentence)
        if group:
            paragraphs.append(" ".join(group))
    result = "\n\n".join(part.strip() for part in paragraphs if part.strip())
    result = "\n".join(line.rstrip() for line in result.splitlines())
    for number, code in enumerate(preserved_code):
        result = result.replace("\ue000" + str(number) + "\ue001", code)
    return result


def reader_description(record, translate):
    """Return the purpose first and keep source qualifications together."""
    summary = reader_source_prose(translate(record["summary"])) if record["summary"] else ""
    detail = []
    if summary:
        parts = summary.split("\n\n")
        if len(parts) > 1 or len(summary) > 600:
            first = parts[0]
            if len(first) > 600:
                sentences = re.split(r"(?<=[.!?])\s+(?=[A-ZА-ЯЁ])", first)
                first = sentences[0]
            detail.append(summary)
            summary = first
    for key in ("details", "notes"):
        if record.get(key):
            detail.append(reader_source_prose(translate(record[key])))
    if "CAPI3REF:" in record["summary"]:
        # Keep the library's original specification available. The existing
        # translated title supplies the short purpose; a machine translation
        # of the long C comment would obscure its technical qualifications.
        detail = [reader_source_prose(record["summary"])]
        detail.extend(reader_source_prose(record[key]).removeprefix("* ")
                      for key in ("details", "notes") if record.get(key))
    return summary, "\n\n".join(detail)


def render_markdown(record, language="en", compact=False, translations=None, conditions=None,
                    group_example=None, worked=()):
    """Render source facts; compact output follows an existing Arguments block."""
    ru = language.lower().startswith("ru")
    translate = (translations if translations is not None else load_translations()) if ru else lambda value: value
    lines = []
    typed = record.get("typed_adapter")
    summary, source_detail = reader_description(record, translate)
    if not compact:
        anchors = dict.fromkeys([record["help_anchor"], *record.get("legacy_help_anchors", [])])
        lines += ['<a id="' + anchor + '"></a>' for anchor in anchors]
        lines += ["## `" + record["symbol"] + "`", ""]
        if typed:
            lines += [typed["ru" if ru else "en"], ""]
        if summary:
            lines += [summary, ""]
        lines += ["### " + ("Аргументы" if ru else "Arguments"), ""]
        if record["arguments"]:
            lines += ["| " + ("Имя | Тип LMX | Назначение" if ru else "Name | LMX type | Meaning") + " |", "|---|---|---|"]
            for arg in record["arguments"]:
                description = arg.get("description_ru") if ru else None
                if description and isinstance(translate, HelpTranslations):
                    description = translate.argument_revisions.get(description, description)
                description = description or translate(arg["description"]) or "—"
                if inferred_meaning(arg):
                    description += " †"
                typ = "`" + _md(package_type(arg["type"])) + "`" if arg.get("type") else "—"
                lines.append("| `" + _md(arg["name"]) + "` | " + typ + " | " + _md(description) + " |")
        elif record.get("argument_contract") == "unspecified":
            lines.append("C-объявление не задаёт прототип аргументов." if ru else "The C declaration does not specify an argument prototype.")
        else:
            lines.append("Без аргументов." if ru else "No arguments.")
        if record.get("argument_contract") == "variadic":
            lines += ["", "Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs)." if ru else "The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs)."]
        lines.append("")
        if record.get("lmx_return_type") not in (None, "", "void", "unknown"):
            lines += [("**Тип результата LMX:** `" if ru else "**LMX result type:** `") +
                      _md(package_type(record["lmx_return_type"])) + "`.", ""]
        if typed:
            actuals = [arg["name"] for arg in record["arguments"]]
            if "selector" in typed:
                actuals.insert(1, typed["selector"])
            lines += ["```c", typed["target"] + "(" + ", ".join(actuals) + ");", "```", ""]
        else:
            lines += ["```c", record["signature"], "```", ""]
    elif typed:
        lines += [typed["ru" if ru else "en"], ""]
    if compact and summary:
        lines += [summary, ""]
    if record.get("native_build_requirements"):
        lines += ["**Условия сборки**" if ru else "**Build requirements**", ""]
        lines += ["- " + translate(requirement) for requirement in record["native_build_requirements"]]
        lines.append("")
    if record["returns"]:
        lines += [("**Результат:** " if ru else "**Result:** ") + reader_source_prose(translate(record["returns"])), ""]
    elif not compact and not typed:
        lines += [("**Нативный результат:** `" if ru else "**Native result:** `") + record["return_type"] + "`.", ""]
    if not record["available"]:
        title = "Форма вызова" if ru else "Call form"
        lines += ["**" + title + " " + adapter_method_link(record, compact) + ":** " + "; ".join(translate(value) for value in record["limitations"]), ""]
    if record.get("examples"):
        for example in display_examples(record, compact):
            title = {"upstream_documentation": "Upstream example", "upstream_excerpt": "Upstream usage excerpt", "written_lmx": "LMX example", "written_c": "C usage example", "call_shape": "Call shape"}.get(example["kind"], "Example")
            if ru:
                title = {"Upstream example": "Пример из документации", "Upstream usage excerpt": "Фрагмент исходного примера", "LMX example": "Пример LMX", "C usage example": "Пример использования C", "Call shape": "Форма вызова"}.get(title, "Пример")
            if example["kind"] == "call_shape":
                title += " " + adapter_method_link(record, compact)
            displayed = "\n".join(line if line.rstrip(" \t").endswith("\\") else line.rstrip(" \t")
                                  for line in example["code"].split("\n"))
            if example["language"] in {"lmx", "lm2", "lm3"}:
                displayed = package_code(displayed, local_roots=example.get("local_roots", ()))
            lines += ["**" + title + ":**", "", "```" + example["language"], displayed, "```", ""]
            if note := example_note(example, translate, language, conditions or {}):
                lines += [note, ""]
    if group_example is not None:
        if group_example["method"] != record["id"]:
            raise ValueError("Group example belongs to a different method: " + record["id"])
        lines.append('<a id="worked-' + record["id"] + '"></a>')
        title = ("Пример на LMX" if ru else "LMX example") + " · `" + record["symbol"] + "`"
        lines += ["**" + title + "**", "", *worked_fragment(group_example, language)]
    if source_detail:
        title = ("Исходная документация SQLite (англ.)" if ru and "CAPI3REF:" in record["summary"] else
                 "Подробности из документации библиотеки" if ru else "Details from the library documentation")
        lines += ["<details>", "<summary>" + title + "</summary>", "", source_detail, "", "</details>", ""]
    from implementation_help import is_header_source, render_links, source_viewer_url
    adapter = adapter_source_link(record, language, compact)
    if typed:
        document = reader_document(record, language, compact)
        url = source_viewer_url(typed["source"], typed["line"], document, language)
        label = Path(typed["source"]).name + ":" + str(typed["line"])
        link = "[" + label + " (" + typed["target"] + ")](" + url + ")"
        if is_header_source(typed["source"]) and adapter:
            link += " · " + adapter
        lines += [("**Реализация C** " if ru else "**C implementation** ") + link, ""]
    elif implementation_links := render_links(record, language, compact, adapter_link=adapter):
        lines += [implementation_links, ""]
    if record.get("sources"):
        # One location can support several evidence roles. Keep every role in
        # the retained record while showing its clickable location only once.
        unique_sources = {}
        for source in record["sources"]:
            unique_sources.setdefault(source["url"], source)
        sources = list(unique_sources.values())
        if compact:
            sources = sources[:2]
        lines += [("Источник: " if ru else "Source: ") + " · ".join(
            source_reference_link(source, record, language, compact, translate) for source in sources), ""]
    if compact:
        lines += [("[Полная справка](" if ru else "[Full method reference](") + "../../docs/core_catalog/" + localized_help_file(record["help_file"], language) + "#" + record["help_anchor"] + ").", ""]
    if record.get("external_references"):
        if compact and record.get("reading_topic"):
            lines += ['<a id="reading-' + record["help_anchor"] + '"></a>', ""]
        lines += [render_external_references(record["external_references"], language,
                                             record=record, compact=compact), ""]
    if worked:
        from worked_examples import render_example
        document = ("html/operators/method.md" if compact else
                    "docs/core_catalog/" + localized_help_file(record["help_file"], language))
        for example in worked:
            if example["method"] != record["id"]:
                raise ValueError("Worked scenario belongs to a different method: " + example["id"])
            lines += render_example(example, language, document)
    return "\n".join(lines)


def inferred_meaning(argument):
    """Distinguish reviewed interpretations from retained source prose."""
    return bool(argument.get("description")) and argument.get("meaning_kind", "").startswith("inferred_")


def render_reference_sources(references, language="en", *, record=None, compact=False):
    """Render retained sources for reading-page footers and independent fixtures."""
    ru = language.lower().startswith("ru")
    labels = ({"devdocs": "DevDocs", "wikipedia": "Википедия", "official": "Документация",
               "upstream": "Репозиторий", "repository": "Репозиторий"} if ru else
              {"devdocs": "DevDocs", "wikipedia": "Wikipedia", "official": "Documentation",
               "upstream": "Repository", "repository": "Repository"})
    links = []
    for reference in references:
        title = (reference.get("title_ru") if ru else None) or reference["title"]
        url = (reference.get("url_ru") if ru else None) or reference["url"]
        source = retained_reference_source(reference, record) if record is not None else None
        if (ru and reference["provider"] == "wikipedia" and url.startswith("https://en.wikipedia.org/")
                and "(англ.)" not in title):
            title += " (англ.)"
        prefix = labels.get(reference["provider"])
        if reference["provider"] == "upstream" and reference.get("kind") in ("distribution", "author_source"):
            prefix = "Исходники автора" if ru else "Author's source"
        from implementation_help import is_viewer_source
        if source and is_viewer_source(source["path"]):
            from implementation_help import source_viewer_url
            url = source_viewer_url(source["path"], source["line"],
                                    reader_document(record, language, compact), language)
            prefix = "Исходник C" if ru else "C source"
            title = Path(source["path"]).name + ":" + str(source["line"]) + " (" + title + ")"
        if prefix:
            title = prefix + ": " + title
        title = title.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")
        url = url.replace("(", "%28").replace(")", "%29")
        link = "[" + title + "](" + url + ")"
        if record is not None:
            from implementation_help import is_header_source
            if (is_header_source(source["path"] if source else urlsplit(url).path)
                    and (adapter := adapter_source_link(record, language, compact))):
                link += " · " + adapter
        links.append(link)
    return ("**По теме:** " if ru else "**Further reading:** ") + " · ".join(links)


def render_external_references(references, language="en", *, record=None, compact=False):
    """Use the shared reading leaf for records projected with the taxonomy.

    Independent API callers and small catalogues without a reading taxonomy
    keep the previous source-list renderer. Production help generation assigns
    a reviewed leaf to every record before calling this function.
    """
    if record is not None and record.get("reading_topic"):
        from reading_links import render_reading_link
        return render_reading_link(record, language, compact=compact)
    return render_reference_sources(references, language, record=record, compact=compact)


def render_help_pages(records, components, languages=("en", "ru"), translations=None, material=None, worked=()):
    """Render the retained index without re-extracting its pinned declarations."""
    examples, conditions, group_examples = material or ({}, {}, {})
    from worked_examples import by_method, index_links
    scenarios = by_method(worked)
    grouped = defaultdict(list)
    for record in records.values():
        grouped[record["component"]].append(record)
    if any(language.lower().startswith("ru") for language in languages) and translations is None:
        translations = load_translations()
    outputs = {}
    for component, rows in sorted(grouped.items()):
        info = components.get(component, {})
        ordered = sorted(rows, key=lambda record: (record["symbol"], record["id"]))
        links = ["[`" + row["symbol"] + "`](#worked-" + row["id"] + ")"
                 for row in ordered if row["id"] in group_examples]
        for language in languages:
            ru = language.lower().startswith("ru")
            if ru:
                version = str(info.get("version") or "сохранённый снимок")
                license_text = translations(info["license"]) if info.get("license") else "см. уведомления в исходниках"
                lines = ["# " + component + " — справка по методам", "",
                         "Закреплённая версия исходников: `" + version + "`. Лицензия: " + license_text + ".", ""]
            else:
                lines = ["# " + component + " — method reference", "",
                         "Pinned source version: `" + str(info.get("version") or "recorded snapshot") +
                         "`. License: " + info.get("license", "see source notices") + ".", ""]
            if example := examples.get(component):
                lines += library_example(example, records[example["method"]], language) + [""]
            practical = [example for example in worked if example["component"] == component]
            if practical:
                lines += ["## Практические примеры" if ru else "## Practical examples", ""]
                lines += ["- " + link for link in index_links(practical, language)] + [""]
            if links:
                lines += ["## Примеры вызовов" if ru else "## Function examples", ""]
                for start in range(0, len(links), 4):
                    lines += [" · ".join(links[start:start + 4]), ""]
            if ru:
                lines += ["## Как читать справку", "",
                          "В форме вызова `input_` обозначает значение из таблицы аргументов. "
                          "До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.", "",
                          "[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).", ""]
            else:
                lines += ["## Reading the reference", "",
                          "In a call shape, a name starting with `input_` stands for a value in the argument table. "
                          "Prepare objects and buffers before calling and keep them alive while the library uses them.", "",
                          "[Argument types and their implementation code](../../types/README.en.md#type-registry).", ""]
            if any(inferred_meaning(argument) for record in ordered for argument in record["arguments"]):
                lines += ["† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием." if ru else
                          "† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.", ""]
            for record in ordered:
                lines += [render_markdown(record, language, translations=translations, conditions=conditions,
                                          group_example=group_examples.get(record["id"]),
                                          worked=scenarios.get(record["id"], ())), ""]
            path = localized_help_file("bindings/help/" + ident(component) + ".md", language)
            outputs[path] = "\n".join(lines).rstrip("\n") + "\n"
    return outputs


def help_coverage(records, source_revision, evidence_issues=()):
    """Count the explanations actually rendered, including reviewed additions."""
    counts, kinds = Counter(), Counter()
    components = set()
    for record in records.values():
        components.add(record["component"])
        counts[record["documentation"]] += 1
        counts["available" if record["available"] else "unavailable"] += 1
        counts["arguments"] += len(record["arguments"])
        meanings = sum(bool(a["description"]) for a in record["arguments"])
        inferred = sum(inferred_meaning(a) for a in record["arguments"])
        counts["arguments_with_meaning"] += meanings
        counts["arguments_with_inferred_meaning"] += inferred
        counts["arguments_with_source_prose"] += meanings - inferred
        counts["arguments_with_lmx_types"] += sum(bool(a.get("type")) for a in record["arguments"])
        counts["arguments_with_reviewed_meaning"] += sum(bool(a.get("meaning_sources")) for a in record["arguments"])
        counts["upstream_examples"] += sum(x["kind"] == "upstream_documentation" for x in record["examples"])
        counts["upstream_usage_excerpts"] += sum(x["kind"] == "upstream_excerpt" for x in record["examples"])
        counts["written_examples"] += sum(x["kind"].startswith("written_") for x in record["examples"])
        kinds.update(a.get("meaning_kind", "declaration_documentation") for a in record["arguments"] if a["description"])
    counts["arguments_without_meaning"] = counts["arguments"] - counts["arguments_with_meaning"]
    return {"format": FORMAT, "methods": len(records), "components": len(components),
            "counts": dict(counts), "meaning_kinds": dict(sorted(kinds.items())), "execution": "NOT_RUN",
            "source_revision": source_revision, "evidence_issues": list(evidence_issues),
            "definition": "Meaning coverage includes retained source prose, reviewed source-based explanations and explicitly marked interpretations from names, types and function context. Inferred meanings are counted separately and excluded from source-prose coverage. Prepared-object contents describe the information held by a value; pointer type alone does not establish ownership or direction. Generated call shapes are not argument meanings.",
            "gaps": [eid for eid, row in sorted(records.items()) if row["documentation"] == "declaration_only"]}


def external_reference_coverage(records):
    """Measure the reading links actually included in both language editions."""
    counts = Counter(methods=len(records), methods_with_links=0, links=0,
                     russian_wikipedia_links=0, english_wikipedia_fallbacks=0)
    providers = Counter()
    for record in records.values():
        references = record.get("external_references", [])
        counts["methods_with_links"] += bool(references)
        counts["links"] += len(references)
        for reference in references:
            providers[reference["provider"]] += 1
            if reference["provider"] == "wikipedia":
                russian = reference.get("url_ru") or reference["url"]
                if russian.startswith("https://ru.wikipedia.org/"):
                    counts["russian_wikipedia_links"] += 1
                elif russian.startswith("https://en.wikipedia.org/"):
                    counts["english_wikipedia_fallbacks"] += 1
    return dict(counts, providers=dict(sorted(providers.items())))


class MethodHelp:
    def __init__(self, project_root, catalog_root):
        self.project = Path(project_root).resolve()
        self.root = Path(catalog_root).resolve()
        self.records = {}
        sources_path = self.project / "third_party/lmx_c99_compact/SOURCES.json"
        self.components = {c["id"]: c for c in json.loads(sources_path.read_text())["components"]}
        self.supplements_path = self.root / "bindings/method_help_sources.json"
        supplement = json.loads(self.supplements_path.read_text()) if self.supplements_path.exists() else {}
        self.supplements = supplement.get("methods", {})
        self.web_sources = supplement.get("web_sources", [])
        self.topics = {}
        topics_path = self.root / "help/library_topics.json"
        if topics_path.exists():
            self.topics = {t["call_id"]: t for t in json.loads(topics_path.read_text())["topics"]}
        self.revision = supplement.get("source_revision", "")
        if not re.fullmatch(r"[0-9a-f]{40}", self.revision):
            raise ValueError("Method help requires an explicit source_revision in method_help_sources.json")
        tree = subprocess.run(["git", "ls-tree", "-r", "-z", self.revision, "--", "third_party/"],
                              cwd=self.project, check=True, capture_output=True).stdout.decode("utf-8")
        self.pinned_blobs = {}
        for row in tree.split("\0"):
            if row:
                metadata, path = row.split("\t", 1)
                self.pinned_blobs[path] = metadata.split()[2]
        self.verified_sources = set()
        self.evidence_issues = []
        self.definition_indexes = {}
        self.usage = defaultdict(list)
        manifest_path = self.project / "third_party/lmx_c99_compact/examples/UPSTREAM_SOURCES.json"
        if manifest_path.is_file():
            manifest = json.loads(manifest_path.read_text())
            libraries = manifest["libraries"]
            for item in manifest["files"]:
                library = libraries.get(item.get("component"), {})
                component = library.get("source_id")
                path = "third_party/lmx_c99_compact/" + item["path"]
                full = self.project / path
                if item.get("origin_kind") != "upstream_original" or not component or full.suffix not in (".c", ".cc", ".cpp") or not full.is_file():
                    continue
                data = full.read_bytes()
                actual_sha256 = hashlib.sha256(data).hexdigest()
                if actual_sha256 != item["sha256"]:
                    self.evidence_issues.append({"path": path, "expected_sha256": item["sha256"],
                                                "actual_sha256": actual_sha256,
                                                "status": "modified_retained_example_not_used_as_upstream"})
                    continue
                content = data.decode("utf-8", errors="replace")
                rows = content.splitlines()
                for symbol, line in usage_occurrences(content).items():
                    self.usage[(component, symbol)].append({"path": path, "line": line, "rows": rows,
                                                          "license": item.get("license", "see source notices"),
                                                          "prerequisites": item.get("runtime_prerequisites", [])})

    def source_url(self, path, line, component):
        info = self.components.get(component, {})
        for prefix in info.get("paths", []):
            full = "third_party/lmx_c99_compact/" + prefix.rstrip("/") + "/"
            if not path.startswith(full):
                continue
            for url in info.get("urls", []):
                match = re.search(r"https://(?:codeload\.)?github\.com/([^/]+)/([^/]+)/(?:tar\.gz|releases|archive|tree)", url)
                if match and info.get("commit"):
                    return "https://github.com/" + match[1] + "/" + match[2] + "/blob/" + info["commit"] + "/" + path[len(full):] + "#L" + str(line)
        return "https://github.com/michael0xf/LMX/blob/" + self.revision + "/" + path + "#L" + str(line)

    def _source(self, path, line, component, role):
        full = self.project / path
        if full.is_file() and path not in self.verified_sources:
            data = full.read_bytes()
            blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
            if self.pinned_blobs.get(path) != blob:
                raise ValueError("Primary source differs from method-help source_revision; review and update the pin: " + path)
            self.verified_sources.add(path)
        digest = source_file(str(full))[4] if full.is_file() else ""
        return {"path": path, "line": line, "sha256": digest,
                "url": self.source_url(path, line, component), "role": role}

    def implementation_comment(self, entry):
        component = entry["component"]
        if component not in self.definition_indexes:
            index = defaultdict(list)
            paths = set()
            for relative in self.components.get(component, {}).get("paths", []):
                root = self.project / "third_party/lmx_c99_compact" / relative
                paths.update(root.rglob("*.c"))
            for path in sorted(paths):
                for name, rows in comment_definition_index(path).items():
                    index[name].extend(rows)
            self.definition_indexes[component] = index
        matches = []
        expected = tuple(normalized_c_type(p.get("c_type", "")) for p in entry.get("parameters", []))
        for row in self.definition_indexes[component].get(entry["name"], []):
            observed = tuple(normalized_c_type(typ) for _, typ in row["parameters"])
            if observed != expected:
                continue
            parsed = dict(row["parsed"])
            parsed["parameters"] = {target["name"]: parsed["parameters"].get(origin, "")
                                    for target, (origin, _) in zip(entry.get("parameters", []), row["parameters"])}
            matches.append((parsed, row))
        # Different conditional definitions may have different contracts.
        if matches and len({json.dumps(parsed, sort_keys=True) for parsed, _ in matches}) == 1:
            return matches[0]
        return None

    def register(self, entry, binding, available=True):
        eid, component, symbol = entry["id"], entry["component"], entry["name"]
        binding["help_file"] = "bindings/help/" + ident(component) + ".md"
        binding["help_anchor"] = "method-" + eid
        source = entry.get("source", {})
        source_path, source_line = source.get("path", ""), source.get("line", 1)
        sources = [self._source(source_path, source_line, component, "native_declaration")] if source_path else []
        supplied = binding.get("native_implementation")
        if supplied:
            location = supplied["source"]
            sources.append(self._source(location["path"], location["line"], component, "supplied_implementation"))
        parsed = {"description": "", "parameters": {}, "returns": "", "notes": "", "examples": []}
        candidates = []
        for surface in declaration_surfaces(entry):
            full = self.project / surface["path"]
            found = declaration_comment(full, surface["line"], symbol) if full.is_file() else None
            if found:
                own, doc_line, _ = found
                score = sum(bool(v) for v in own["parameters"].values()) * 200 + bool(own["returns"]) * 150 + min(100, len(own["description"]))
                candidates.append((score, own, surface["path"], doc_line))
        if candidates:
            _, parsed, doc_path, doc_line = max(candidates, key=lambda item: item[0])
            sources.insert(0, self._source(doc_path, doc_line, component, "declaration_documentation"))
        if not candidates and source_path and full.is_file():
            generated = macro_declaration_comment(self.project / source_path, source_line, symbol, entry.get("parameters", []))
            if generated:
                parsed, doc_line, _ = generated
                sources.insert(0, self._source(source_path, doc_line, component, "macro_declaration_documentation"))
        implementation = self.implementation_comment(entry)
        if implementation:
            own, row = implementation
            combined = combine_documentation(parsed, own)
            if combined != parsed:
                parsed = combined
                doc_path = Path(row["path"]).relative_to(self.project).as_posix()
                sources.insert(0, self._source(doc_path, row["line"], component, "implementation_documentation"))
        parsed = extract_named_parameter_rows(parsed, {p.get("name") for p in entry.get("parameters", [])})
        supplement = self.supplements.get(component + "|" + symbol, {})
        for evidence in supplement.get("sources", []):
            value = self._source(evidence["path"], evidence["line"], component, evidence.get("role", "reviewed_source"))
            if evidence.get("sha256") and value["sha256"] != evidence["sha256"]:
                raise ValueError("Method help evidence changed: " + evidence["path"])
            sources.insert(0, value)
        description = supplement.get("description", parsed["description"])
        summary = first_paragraph(description)
        paragraphs = [p.strip() for p in description.split("\n\n") if p.strip()]
        details = "\n\n".join(paragraphs[1:])
        native_formals = binding.get("data", [])
        arguments = []
        for pos, parameter in enumerate(entry.get("parameters", [])):
            formal = native_formals[pos] if pos < len(native_formals) else {}
            c_name = parameter.get("name") or "arg" + str(pos)
            arguments.append({"name": formal.get("name", c_name), "type": formal.get("type", ""),
                              "c_name": c_name, "c_type": parameter.get("c_type") or parameter.get("declaration", ""),
                              "description": supplement.get("parameters", {}).get(c_name, parsed["parameters"].get(c_name, ""))})
        examples = list(supplement.get("examples", parsed["examples"]))
        if self.usage.get((component, symbol)):
            occurrence = min(self.usage[(component, symbol)], key=lambda x: len(x["rows"]))
            start, stop = max(0, occurrence["line"] - 6), min(len(occurrence["rows"]), occurrence["line"] + 7)
            evidence = self._source(occurrence["path"], occurrence["line"], component, "upstream_usage")
            sources.append(evidence)
            note = "Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: " + occurrence["license"] + ". Execution: NOT_RUN."
            if occurrence["prerequisites"]:
                note += " Source prerequisites: " + "; ".join(occurrence["prerequisites"])
            examples.append({"kind": "upstream_excerpt", "language": "c",
                             "code": textwrap.dedent("\n".join(occurrence["rows"][start:stop])), "note": note,
                             "source": evidence, "start_line": start + 1, "end_line": stop})
        path = binding.get("public_path") or binding.get("alias_path") or binding.get("body_path", "")
        topic = self.topics.get(eid)
        if topic and topic.get("direct_cases") and available:
            case = topic["direct_cases"][0]
            if len(case["args_lmx"]) == len(arguments):
                examples.append({"kind": "written_lmx", "language": "lm2",
                                 "code": path + "(" + format_actuals(case["args_lmx"]) + ")",
                                 "note": "Source-grounded example from the component help. Expected result: " + case.get("expected_lmx", topic.get("expected_lmx", "see the component check")) + ". Execution: NOT_RUN."})
        if available and path:
            examples.append({"kind": "call_shape", "language": "lm2", "code": path + "(" + format_actuals("input_" + a["name"] for a in arguments) + ")",
                             "note": "Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes." if arguments else "This operation takes no arguments. Its native build profile and documented prerequisites still apply."})
        record = {"id": eid, "component": component, "symbol": symbol,
                  "binding_path": path, "arguments": arguments,
                  "return_type": binding.get("native_return_source") or entry.get("return_type") or "unknown", "lmx_return_type": binding.get("return") or ("void" if entry.get("return_type") == "void" else "unknown"),
                  "argument_contract": "variadic" if "..." in entry.get("signature", "") else "unspecified" if re.search(r"\b" + re.escape(symbol) + r"\s*\(\s*\)", entry.get("signature", "")) else "fixed",
                  "summary": summary, "details": details,
                  "returns": supplement.get("returns", parsed["returns"]),
                  "notes": supplement.get("notes", parsed["notes"]),
                  "examples": examples, "sources": sources, "available": available,
                  "signature": entry.get("signature", ""), "conditions": entry.get("conditions", []),
                  "limitations": binding.get("requirements", binding.get("reasons", [])),
                  "native_build_requirements": list(binding.get("native_build_requirements", [])),
                  "native_implementation": supplied,
                  "help_file": binding["help_file"], "help_anchor": binding["help_anchor"],
                  "documentation": "reviewed_supplement" if supplement else "declaration_comment" if any((parsed["description"], parsed["parameters"], parsed["returns"], parsed["notes"])) else "declaration_only"}
        self.records[eid] = record
        return record

    def comment_lines(self, entry, binding):
        record = self.register(entry, binding)
        return source_comment_lines(record)

    def add_unavailable(self, entry, binding):
        return self.register(entry, binding, available=False)

    def output_files(self, languages=("en", "ru"), translations=None):
        from argument_help import enrich_argument_meanings, load_argument_help
        from external_references import enrich_external_references, load_external_references
        from implementation_help import INDEX, prepare_index, load_index, enrich_records
        self.records = enrich_argument_meanings(self.records, load_argument_help(self.root))
        displayed = enrich_external_references(self.records, self.components,
                                               load_external_references(self.root))
        from reading_links import attach_reading_topics, load_reading_topics
        displayed = attach_reading_topics(displayed, load_reading_topics(self.root))
        if getattr(self, "retained_only", False):
            implementations = load_index(self.root, displayed, required=True, verify_sources=False)
        else:
            implementations, _ = prepare_index(self.project, displayed, self.components, self.revision)
        displayed = enrich_records(displayed, implementations)
        from typed_adapters import load_adapters, project_help
        displayed = project_help(displayed, load_adapters(
            self.root, verify_sources=not getattr(self, "retained_only", False)))
        coverage = help_coverage(displayed, self.revision, self.evidence_issues)
        coverage["external_references"] = external_reference_coverage(displayed)
        coverage["implementations"] = implementations["coverage"]
        if getattr(self, "retained_only", False):
            coverage["source_validation"] = "RETAINED_SOURCE_FACTS_NOT_RESCANNED"
        if any(language.lower().startswith("ru") for language in languages) and translations is None:
            translations = load_translations(self.root / "bindings/method_help.ru.json")
        inputs = {key: (self.root / key).read_bytes() for key in READER_INPUTS
                  if (self.root / key).is_file()}
        from worked_examples import load_examples
        outputs = render_help_pages(displayed, self.components, languages, translations,
                                    reader_material(inputs, displayed), load_examples(
                                        self.root, displayed,
                                        verify_native_sources=not getattr(self, "retained_only", False)))
        outputs[INDEX.as_posix()] = gzip.compress(json.dumps(implementations, ensure_ascii=False,
            sort_keys=True, separators=(",", ":")).encode("utf-8"), mtime=0)
        document = {"format": FORMAT, "entries": dict(sorted(self.records.items())), "coverage": coverage,
                    "web_sources": self.web_sources}
        outputs["bindings/help/index.json.gz"] = gzip.compress(json.dumps(document, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(), mtime=0)
        outputs["bindings/help/coverage.json"] = json.dumps(coverage, ensure_ascii=False, indent=2) + "\n"
        return outputs


class RetainedMethodHelp(MethodHelp):
    """Render saved explanations during an explicit bindings-only projection.

    The retained C declaration, documentation and source-location hashes remain
    evidence from their recorded revision. This class checks identity and never
    presents a missing vendor checkout as a new verification of those facts.
    """
    retained_only = True

    def __init__(self, project_root, catalog_root, components):
        self.project = Path(project_root).resolve()
        self.root = Path(catalog_root).resolve()
        document = json.loads(gzip.decompress((self.root / "bindings/help/index.json.gz").read_bytes()))
        if document.get("format") != FORMAT:
            raise ValueError("Unsupported retained method-help index")
        self.retained = document["entries"]
        self.records = {}
        self.components = {component.cid: component.info for component in components}
        self.revision = document["coverage"]["source_revision"]
        self.evidence_issues = document["coverage"].get("evidence_issues", [])
        self.web_sources = document.get("web_sources", [])

    def register(self, entry, binding, available=True):
        record = self.retained.get(entry["id"])
        if record is None or any(record.get(key) != value for key, value in (
                ("id", entry["id"]), ("component", entry["component"]),
                ("symbol", entry["name"]), ("signature", entry.get("signature", "")),
                ("available", available))):
            raise ValueError("Retained method help differs from source declaration: " + entry["id"])
        record = dict(record)
        record["binding_path"] = binding.get("public_path") or binding.get("alias_path") or binding.get("body_path", "")
        binding["help_file"], binding["help_anchor"] = record["help_file"], record["help_anchor"]
        self.records[entry["id"]] = record
        return record

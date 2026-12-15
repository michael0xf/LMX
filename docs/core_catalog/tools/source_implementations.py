#!/usr/bin/env python3
"""Locate retained native implementations without compiling or guessing a path.

The index is scoped by SOURCES.json components.  A result needs a definition
with a body, or a source-defined macro/alias; calls, prototypes, callback fields,
tests and examples are never implementation evidence.  All conditional source
variants are retained: these links do not assert which variant was built.

Usage from a renderer::

    resolver = SourceImplementationResolver(project, records, components=components,
                                             revision=source_revision)
    locations = resolver.resolve_entry(record)

``source_files`` records every inspected input hash.  ``report()`` describes
coverage and unresolved methods.  No files are changed by this module unless
its explicit command-line output option is used.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
import gzip
import hashlib
from itertools import islice, product
import json
from pathlib import Path
import re
import subprocess

from extract_inventory import (COMMENT, IGNORE_NAMES, TOKEN, clean_comments,
                               logical_preprocessor, params_from, scan_decl)


FORMAT = "lmx.native-implementations.v1"
PREFIX = "third_party/lmx_c99_compact/"
SOURCE_SUFFIXES = (".c", ".h", ".h.in", ".h.generic", ".inc", ".inl")
EXCLUDED_DIRECTORY = re.compile(r"(?:tests?|test[^/]*|examples?|samples?|demos?|bench[^/]*|fuzz[^/]*|tools?|programs?)", re.I)
IDENTIFIER = re.compile(r"\b([A-Za-z_]\w*)\s*\(")
PAREN_NAME = re.compile(r"\(\s*([A-Za-z_]\w*)\s*\)\s*\(")
BOUNDARY = re.compile(r"[;{}]")
CONTROL = set("return if else for while switch case do goto sizeof _Alignof __alignof__".split())
C_KEYWORDS = set("auto break case char const continue default do double else enum extern float for goto if inline int long register restrict return short signed sizeof static struct switch typedef union unsigned void volatile while _Bool _Complex _Imaginary _Atomic _Noreturn _Thread_local".split())


def _rows(records):
    return list(records.values()) if isinstance(records, dict) else list(records)


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def _mask(value):
    return re.sub(r"[^\r\n]", " ", value)


def _balanced(code, opening, left="(", right=")"):
    depth = 1
    pattern = re.compile("[" + re.escape(left + right) + "]")
    for match in pattern.finditer(code, opening + 1):
        depth += 1 if match[0] == left else -1
        if depth == 0:
            return match.start() + 1
    return None


class SourceText:
    """C phase-2, comments/directives and physical positions, without an AST.

    Mapping only splice boundaries avoids a per-character Python integer array
    for large amalgamations.  No preprocessor branch is selected or executed.
    """
    def __init__(self, raw):
        self.raw = raw
        self.text = raw.decode("utf-8", errors="replace") if isinstance(raw, bytes) else raw
        self.lines = [0] + [m.end() for m in re.finditer("\n", self.text)]
        parts, last, removed, size = [], 0, 0, 0
        self.splice_positions, self.splice_removed = [], []
        for match in re.finditer(r"\\\r?\n", self.text):
            part = self.text[last:match.start()]
            parts.append(part)
            size += len(part)
            removed += match.end() - match.start()
            self.splice_positions.append(size)
            self.splice_removed.append(removed)
            last = match.end()
        parts.append(self.text[last:])
        self.spliced = "".join(parts)
        clean = clean_comments(self.spliced)
        self.directives = list(logical_preprocessor(clean))
        masked = COMMENT.sub(lambda m: _mask(m[0]), self.spliced)
        parts, last = [], 0
        for begin, end, _ in self.directives:
            parts.extend((masked[last:begin], _mask(masked[begin:end])))
            last = end
        parts.append(masked[last:])
        self.code = "".join(parts)
        self.boundaries = [m.start() for m in BOUNDARY.finditer(self.code)]
        self.branch_events = [(0, ())]
        stack = []
        for begin, _, directive in self.directives:
            match = re.match(r"\s*#\s*(if|ifdef|ifndef|elif|else|endif)\b", directive)
            if match:
                line = self.line(begin)
                if match[1] in ("if", "ifdef", "ifndef"):
                    stack.append((line, 0))
                elif match[1] in ("else", "elif") and stack:
                    stack[-1] = (stack[-1][0], stack[-1][1] + 1)
                elif match[1] == "endif" and stack:
                    stack.pop()
                self.branch_events.append((line, tuple(stack)))
        self.linkage_spans = []
        for match in re.finditer(r'\bextern\s*"C"\s*\{', clean):
            opening = match.end() - 1
            self.linkage_spans.append((opening, _balanced(self.code, opening, "{", "}") or len(self.code)))

    def physical(self, offset):
        i = bisect_right(self.splice_positions, offset) - 1
        return offset + (self.splice_removed[i] if i >= 0 else 0)

    def line(self, offset):
        return bisect_right(self.lines, self.physical(offset))

    def conditions(self, selected):
        selected = sorted(set(selected))
        result, stack, cursor = {}, [], 0
        for begin, _, value in self.directives:
            line = self.line(begin)
            while cursor < len(selected) and selected[cursor] < line:
                result[selected[cursor]] = [branch for _, branch in stack]
                cursor += 1
            match = re.match(r"\s*#\s*(if|ifdef|ifndef|elif|else|endif)\b(.*)", value, re.S)
            if match:
                op, expression = match[1], match[2].strip()
                if op in ("if", "ifdef", "ifndef"):
                    stack.append((op + " " + expression, op + " " + expression))
                elif op in ("elif", "else") and stack:
                    initial = stack[-1][0]
                    stack[-1] = (initial, op + (" " + expression if expression else " (" + initial + ")"))
                elif op == "endif" and stack:
                    stack.pop()
        while cursor < len(selected):
            result[selected[cursor]] = [branch for _, branch in stack]
            cursor += 1
        return result


@dataclass(frozen=True)
class Definition:
    symbol: str
    line: int
    end_line: int
    signature: str
    parameter_types: tuple
    declaration_kind: str
    match_kind: str = "direct_definition"


def _tokens(value):
    return [(m[0], m.start(), m.end()) for m in TOKEN.finditer(value)]


def _knr_parameters(value, names):
    """A complete K&R name/declaration vector; never treat a call as a body."""
    if not names or any(not re.fullmatch(r"[A-Za-z_]\w*", n) for n in names):
        return None
    if not value.strip().endswith(";") or any(x in CONTROL for x in re.findall(r"[A-Za-z_]\w*", value)):
        return None
    found = {}
    for item in value.split(";"):
        if not item.strip():
            continue
        if "=" in item or "{" in item or "}" in item:
            return None
        parts = _macro_arguments(item)
        base = None
        for index, part in enumerate(parts):
            if index:
                if base is None:
                    return None
                part = base + " " + part
            tokens = _tokens(part)
            parsed = params_from(tokens)
            if len(parsed) != 1 or not parsed[0].get("name_in_source"):
                return None
            parameter = parsed[0]
            if parameter["name"] not in names or parameter["name"] in found:
                return None
            found[parameter["name"]] = parameter["c_type"]
            if index == 0:
                before = []
                for token, _, _ in tokens:
                    if token == parameter["name"] or token == "*":
                        break
                    if token in ("(", ")", "[", "]"):
                        return None
                    before.append(token)
                base = " ".join(before)
    return tuple(found[n] for n in names) if set(found) == set(names) else None


def scan_definitions(source, targets=None):
    """Find own bodies even when conditional branches unbalance a TU scanner.

    Candidate signatures are independently checked by the retained declarator
    parser.  This local proof avoids accepting an ordinary call/prototype while
    allowing SQLite's alternative conditional bodies and K&R vendor sources.
    """
    if not isinstance(source, SourceText):
        source = SourceText(source)
    code = source.code
    candidates = [(m[1], m.start(1), code.find("(", m.start(1), m.end()), None)
                  for m in IDENTIFIER.finditer(code)
                  if m[1] not in IGNORE_NAMES | C_KEYWORDS and (targets is None or m[1] in targets)]
    candidates.extend((m[1], m.start(1), m.end() - 1, (m.start(), m.end() - 1))
                      for m in PAREN_NAME.finditer(code)
                      if m[1] not in C_KEYWORDS and (targets is None or m[1] in targets))
    seen = set()
    for symbol, position, opening, parenthesized in sorted(candidates, key=lambda row: row[1]):
        prior = bisect_right(source.boundaries, position) - 1
        begin = source.boundaries[prior] + 1 if prior >= 0 else 0
        prefix = code[begin:position]
        if not prefix.strip() or re.search(r"[=+/?;{}]|->", prefix):
            continue
        if any(word in CONTROL for word in re.findall(r"[A-Za-z_]\w*", prefix)):
            continue
        closing = _balanced(code, opening)
        if closing is None:
            continue
        tail = re.search(r"[;{}=]", code[closing:closing + 16384])
        if tail is None or tail[0] in ("}", "="):
            continue
        body = closing + tail.start()
        knr = None
        if tail[0] == ";":
            bare_names = [part.strip() for part in code[opening + 1:closing - 1].split(",")]
            brace = code.find("{", closing, min(len(code), closing + 8192))
            if brace < 0:
                continue
            knr = _knr_parameters(code[closing:brace], bare_names)
            if knr is None:
                continue
            body = brace
            signature = code[begin:closing]
        else:
            signature = code[begin:body]
        if not prefix.strip() and knr is None:
            continue
        if parenthesized:
            start, stop = parenthesized
            signature = code[begin:start] + " " + symbol + code[stop:closing if knr is not None else body]
        declaration = scan_decl(_tokens(signature), signature, body=True)
        if not declaration or declaration["kind"] == "callback" or declaration["name"] != symbol:
            continue
        key = (symbol, position)
        if key in seen:
            continue
        seen.add(key)
        end = _balanced(code, body, "{", "}")
        yield Definition(symbol, source.line(position), source.line(end - 1) if end else source.line(body),
                         declaration["signature"],
                         knr if knr is not None else tuple(p["c_type"] for p in declaration["parameters"]),
                         declaration["kind"], "knr_definition" if knr is not None else "direct_definition")


def _excluded(path):
    parts = Path(path).parts
    if any(EXCLUDED_DIRECTORY.fullmatch(part) for part in parts[:-1]):
        return True
    stem = Path(path).stem.lower()
    return bool(re.search(r"(?:^|[_-])(?:test|tests|bench|benchmark|fuzz|example|demo)(?:[_-]|$)", stem)
                or stem.endswith(("_autotest", "_benchmark")))


def _parameter_type(value):
    value = re.sub(r"\b(?:register|restrict|__restrict|__restrict__)\b", " ", value)
    value = re.sub(r"\[[^]\n]*\]", "*", value, count=1)
    if "*" not in value:
        value = re.sub(r"\b(?:const|volatile)\b", " ", value)
    else:
        value = re.sub(r"(?<=\*)\s*(?:(?:const|volatile)\s*)+$", "", value)
    value = re.sub(r"\bsigned\s+int\b", "int", value)
    value = re.sub(r"\b(short|long|long long)\s+int\b", r"\1", value)
    value = re.sub(r"\bunsigned\b(?!\s+(?:char|short|long|int))", "unsigned int", value)
    return re.sub(r"\s+", "", value)


def signature_match(record, definition):
    """Reject provable mismatches; don't pretend to resolve unknown typedefs."""
    arguments = record.get("arguments", [])
    if len(definition.parameter_types) != len(arguments):
        return None
    expected = tuple(_parameter_type(a.get("c_type", "")) for a in arguments)
    actual = tuple(_parameter_type(t) for t in definition.parameter_types)
    if expected == actual:
        return "normalized_parameter_types"
    primitive = {"void", "char", "signedchar", "unsignedchar", "short", "unsignedshort", "int", "unsignedint",
                 "long", "unsignedlong", "longlong", "unsignedlonglong", "float", "double", "longdouble", "_Bool"}
    for want, found in zip(expected, actual):
        if "&" in found or "::" in found:
            return None  # C++ overloads in a shared C header are separate APIs.
        wbase = re.sub(r"(?:const|volatile)|\*|\[[^]]*\]", "", want)
        fbase = re.sub(r"(?:const|volatile)|\*|\[[^]]*\]", "", found)
        if "(" not in want + found:
            if wbase in primitive and fbase in primitive and want != found:
                return None
            if wbase == fbase and wbase and want.count("*") != found.count("*"):
                return None
    return "symbol_component_and_arity_typedefs_unresolved"


def _macro_arguments(text):
    if not text.strip():
        return []
    args, start, depth = [], 0, 0
    for index, value in enumerate(text):
        if value in "([{":
            depth += 1
        elif value in ")]}":
            depth -= 1
        elif value == "," and depth == 0:
            args.append(text[start:index].strip())
            start = index + 1
    args.append(text[start:].strip())
    return args


def _macro_bindings(macro, arguments):
    parameters = macro["parameters"]
    if parameters is None:
        return None
    variadic = bool(parameters and parameters[-1] == "...")
    if len(arguments) != len(parameters) and not (variadic and len(arguments) >= len(parameters) - 1):
        # An empty argument of a one-argument naming macro is valid C.
        if parameters and len(parameters) == 1 and not arguments:
            arguments = [""]
        else:
            return None
    bindings = dict(zip(parameters, arguments))
    if variadic:
        bindings.pop("...", None)
        bindings["__VA_ARGS__"] = ",".join(arguments[len(parameters) - 1:])
    return bindings


def _expand_name(expression, environment, depth=0, blocked=()):
    """A deliberately small macro evaluator for identifier concatenation only.

    Ordinary arguments expand before substitution; operands adjacent to ## do
    not.  No arithmetic, arbitrary C evaluation or guessed prefix is supported.
    Returns (identifier, exact macro-definition chain) alternatives.
    """
    expression = expression.strip()
    if depth > 12 or re.search(r"[^A-Za-z_0-9\s(),#]", expression):
        return []
    if not expression:
        return [("", [])]
    if "##" in expression:
        pieces = [part.strip() for part in expression.split("##")]
        if all(re.fullmatch(r"[A-Za-z_0-9]*", part) for part in pieces):
            return [("".join(pieces), [])]
        return []
    if re.fullmatch(r"[A-Za-z_0-9]+", expression):
        definitions = [m for m in environment.get(expression, []) if m["parameters"] is None]
        if not definitions or expression in blocked:
            return [(expression, [])]
        result = []
        for macro in definitions:
            for value, proof in _expand_name(macro["replacement"], environment, depth + 1, blocked + (expression,)):
                result.append((value, [macro] + proof))
        return result[:32]
    match = re.fullmatch(r"([A-Za-z_]\w*)\s*\((.*)\)", expression, re.S)
    if not match or match[1] in blocked:
        return []
    arguments = _macro_arguments(match[2])
    result = []
    for macro in environment.get(match[1], []):
        bindings = _macro_bindings(macro, arguments)
        if bindings is None:
            continue
        choices = []
        for parameter, value in bindings.items():
            pasted = re.search(r"(?:##\s*\b" + re.escape(parameter) + r"\b|\b" + re.escape(parameter) + r"\b\s*##)", macro["replacement"])
            options = [(value, [])] if pasted else _expand_name(value, environment, depth + 1, blocked)
            if not options:
                break
            choices.append((parameter, options))
        else:
            for variant in islice(product(*(options for _, options in choices)), 32):
                values = {key: selected[0] for (key, _), selected in zip(choices, variant)}
                replacement = re.sub(r"\b[A-Za-z_]\w*\b", lambda m: values.get(m[0], m[0]), macro["replacement"])
                proofs = [macro] + [proof for selected in variant for proof in selected[1]]
                for value, extra in _expand_name(replacement, environment, depth + 1, blocked + (match[1],)):
                    result.append((value, proofs + extra))
    return result[:32]


class SourceImplementationResolver:
    """One deterministic component scan, then inexpensive per-entry lookups."""
    def __init__(self, project, records, *, components=None, revision=None):
        self.project = Path(project).resolve()
        self.records = {row["id"]: row for row in _rows(records)}
        self.source_files = {}
        self._file_blobs, self._source_cache = {}, {}
        self._locations = defaultdict(list)
        self._rejected = defaultdict(list)
        self._definitions = defaultdict(lambda: defaultdict(list))
        self._macros = defaultdict(lambda: defaultdict(list))
        self._paths = defaultdict(set)
        self._includes, self._file_macros, self._file_calls = {}, {}, {}
        self._branch_events, self._undefs = {}, defaultdict(list)
        self._file_last_lines = {}
        self._curried_files = set()
        self._include_cache, self._closure_cache = {}, {}
        self._compatible_cpp = {}
        self._library_source_evidence = {}
        self._revision, self._head = revision, None
        self._trees = {}
        self._scan_counts = Counter()
        manifest_path = self.project / PREFIX / "SOURCES.json"
        manifest = json.loads(self._read(manifest_path.relative_to(self.project).as_posix())) if manifest_path.is_file() else {}
        if components is None:
            components = manifest.get("components", [])
        self.components = {c["id"]: c for c in _rows(components)}
        try:
            self._head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.project, stderr=subprocess.DEVNULL).decode().strip()
        except (OSError, subprocess.CalledProcessError):
            pass
        for rev in dict.fromkeys(value for value in (revision, self._head) if value):
            try:
                output = subprocess.check_output(["git", "ls-tree", "-r", "-z", rev, "--", "third_party"], cwd=self.project, stderr=subprocess.DEVNULL)
                self._trees[rev] = {name.decode(): meta.split()[2].decode()
                                    for row in output.split(b"\0") if row
                                    for meta, name in [row.split(b"\t", 1)] if meta.split()[1] == b"blob"}
            except (OSError, subprocess.CalledProcessError):
                self._trees[rev] = {}
        self._scan()
        self._resolve_namespaces()
        self._resolve_compatible_sources()

    def _read(self, relative):
        data = (self.project / relative).read_bytes()
        self.source_files[relative] = _sha(data)
        self._file_blobs[relative] = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        return data

    def _proof(self, relative, line, role):
        proof = {"path": relative, "line": line, "sha256": self.source_files[relative], "role": role,
                 "revision": None, "provenance": "worktree_sha256"}
        for rev, files in self._trees.items():
            if files.get(relative) == self._file_blobs[relative]:
                proof.update(revision=rev, provenance="git_blob_verified")
                break
        return proof

    def _component_files(self, component, records):
        paths = set()
        for value in self.components.get(component, {}).get("paths", []):
            candidate = PREFIX + value.removeprefix(PREFIX)
            paths.add(candidate)
        native_paths = {source.get("path", "") for record in records for source in record.get("sources", [])
                        if source.get("path", "").startswith(PREFIX)}
        for relative in native_paths:
            paths.add(relative)
            match = re.match(re.escape(PREFIX) + r"(?:vendor|extensions)/[^/]+/", relative)
            if match:
                paths.add(match[0])
            if relative.startswith(PREFIX + "include/"):
                paths.add(PREFIX + "src")
        library_sources = self._sdl_test_library_sources() if component == "platform_extra:sdl3" else set()
        files = set(library_sources)
        for relative in paths:
            candidate = (self.project / relative).resolve()
            if not candidate.is_relative_to(self.project) or not candidate.exists():
                continue
            for path in candidate.rglob("*") if candidate.is_dir() else (candidate,):
                if not path.is_file():
                    continue
                rel = path.relative_to(self.project).as_posix()
                if rel.endswith(SOURCE_SUFFIXES) and not _excluded(rel):
                    files.add(rel)
        return sorted(files)

    def _sdl_test_library_sources(self):
        """SDL3_test is an explicit library, distinct from SDL test programs."""
        from source_implementation_namespaces import _cmake_comments
        recipe = PREFIX + "vendor/sdl3/CMakeLists.txt"
        if not (self.project / recipe).is_file():
            return set()
        text = _cmake_comments(self._read(recipe).decode())
        patterns = [
            r"(?m)^\s*add_library\s*\(\s*SDL3_test\s+STATIC\s*\)",
            r'(?m)^\s*file\s*\(\s*GLOB\s+TEST_SOURCES\s+"\$\{SDL3_SOURCE_DIR\}/src/test/\*\.c"[^\n]*\)',
            r"(?m)^\s*target_sources\s*\(\s*SDL3_test\s+PRIVATE\s+\$\{TEST_SOURCES\}\s*\)",
        ]
        matches = [re.search(pattern, text) for pattern in patterns]
        if not all(matches):
            return set()
        proofs = [self._proof(recipe, text.count("\n", 0, match.start()) + 1, "declared_library_source_group") for match in matches]
        result = set()
        directory = self.project / PREFIX / "vendor/sdl3/src/test"
        for path in sorted(directory.glob("SDL_test_*.c")):
            relative = path.relative_to(self.project).as_posix()
            result.add(relative)
            self._library_source_evidence[relative] = proofs
        return result

    def _macro_records(self, relative, source):
        for begin, _, directive in source.directives:
            match = re.match(r"\s*#\s*define\s+([A-Za-z_]\w*)(\(([^\n]*?)\))?[ \t]*(.*?)\s*$", directive, re.S)
            if match:
                yield {"name": match[1], "parameters": None if match[2] is None else [v.strip() for v in match[3].split(",") if v.strip()],
                       "replacement": match[4].strip(), "path": relative, "line": source.line(begin)}

    def _scan(self):
        groups = defaultdict(list)
        for record in self.records.values():
            groups[record["component"]].append(record)
        parsed_cache = {}
        for component, records in sorted(groups.items()):
            targets = {record["symbol"] for record in records}
            files = self._component_files(component, records)
            self._paths[component].update(files)
            # All definitions are indexed once per file.  Aliases can refer to
            # a target absent from the public method list.
            for relative in files:
                if relative not in parsed_cache:
                    source = SourceText(self._read(relative))
                    definitions = list(scan_definitions(source))
                    macros = list(self._macro_records(relative, source))
                    conditions = source.conditions([d.line for d in definitions] + [m["line"] for m in macros])
                    for macro in macros:
                        macro["conditions"] = conditions.get(macro["line"], [])
                    self._file_macros[relative] = macros
                    self._branch_events[relative] = source.branch_events
                    self._file_last_lines[relative] = len(source.text.splitlines()) + 1
                    for begin, _, directive in source.directives:
                        match = re.match(r"\s*#\s*undef\s+([A-Za-z_]\w*)\b", directive)
                        if match:
                            self._undefs[match[1]].append({"path": relative, "line": source.line(begin), "name": match[1]})
                    self._file_calls[relative] = {m[1] for m in IDENTIFIER.finditer(source.code)}
                    self._includes[relative] = [((m[1] or m[2]), source.line(begin)) for begin, _, directive in source.directives
                                                for m in [re.match(r'\s*#\s*include\s*(?:"([^"\n]+)"|<([^>\n]+)>)', directive)] if m]
                    if re.search(r"\b[A-Za-z_]\w*\s*\([^;{}()]*\)\s*\(", source.code):
                        self._curried_files.add(relative)
                    parsed_cache[relative] = (definitions, conditions, macros)
                    self._scan_counts["files_scanned"] += 1
                definitions, conditions, macros = parsed_cache[relative]
                for definition in definitions:
                    self._definitions[component][definition.symbol].append((relative, definition, conditions.get(definition.line, [])))
                for macro in macros:
                    self._macros[component][macro["name"]].append(macro)
            for record in records:
                self._resolve(record)
            self._resolve_generated(component, records)

    def _location(self, record, relative, definition, conditions, *, match_kind=None, evidence=()):
        kind = "c_source" if relative.endswith(".c") else "header_inline" if definition.declaration_kind == "static_inline" else "header_implementation"
        result = {**self._proof(relative, definition.line, "native_implementation"),
                  "end_line": definition.end_line, "symbol": definition.symbol,
                  "implementation_kind": kind, "match_kind": match_kind or definition.match_kind,
                  "conditions": conditions, "signature": definition.signature}
        if evidence:
            result["evidence"] = list(evidence)
        if relative in self._library_source_evidence:
            result.setdefault("evidence", []).extend(self._library_source_evidence[relative])
        result["signature_match"] = signature_match(record, definition)
        return result

    def _resolve(self, record):
        component, symbol = record["component"], record["symbol"]
        if symbol in C_KEYWORDS:
            self._rejected[record["id"]].append({"reason": "catalog_symbol_is_c_keyword"})
            return
        arguments = record.get("arguments", [])
        candidates = self._definitions[component].get(symbol, [])
        for relative, definition, conditions in candidates:
            if relative in self._library_source_evidence and not symbol.startswith("SDLTest_"):
                continue
            if signature_match(record, definition) is None:
                self._rejected[record["id"]].append({"reason": "definition_signature_mismatch", "path": relative, "line": definition.line})
                continue
            if (relative.endswith(".c") and definition.declaration_kind in ("static_header_function", "static_inline")
                    and not re.search(r"\bstatic\b", record.get("signature", ""))
                    and not any(s.get("path") == relative for s in record.get("sources", []))):
                self._rejected[record["id"]].append({"reason": "private_static_definition", "path": relative, "line": definition.line})
                continue
            self._locations[record["id"]].append(self._location(record, relative, definition, conditions))
        if not self._locations[record["id"]]:
            self._resolve_alias(record)

    def _resolve_alias(self, record):
        component = record["component"]
        public_headers = {source.get("path") for source in record.get("sources", [])
                          if source.get("role") == "native_declaration"}
        queue, seen = [(record["symbol"], [])], set()
        while queue:
            symbol, evidence = queue.pop(0)
            if symbol in seen or len(evidence) >= 8:
                continue
            seen.add(symbol)
            for macro in self._macros[component].get(symbol, []):
                if macro["parameters"] is not None or not re.fullmatch(r"[A-Za-z_]\w*", macro["replacement"]):
                    continue
                # A private translation unit's local rename is not a public
                # alias.  The define must survive to the end of a retained
                # declaration header, as a consumer of that header sees it.
                if not any(header in self._paths[component] and self._valid_macro_use(
                        component, macro, header, header, self._file_last_lines[header]) for header in public_headers):
                    continue
                target = macro["replacement"]
                proof = {**self._proof(macro["path"], macro["line"], "explicit_symbol_alias"), "from": symbol, "to": target,
                         "conditions": macro.get("conditions", [])}
                proofs = evidence + [proof]
                definitions = self._definitions[component].get(target, [])
                for relative, definition, conditions in definitions:
                    if signature_match(record, definition) is not None:
                        self._locations[record["id"]].append(self._location(record, relative, definition, conditions,
                                                                            match_kind="object_macro_alias", evidence=proofs))
                if not definitions:
                    queue.append((target, proofs))

    def _included(self, component, relative):
        key = (component, relative)
        if key not in self._include_cache:
            allowed = self._paths[component]
            result = []
            for name, line in self._includes.get(relative, []):
                exact = (self.project / relative).parent.joinpath(name).resolve()
                target = exact.relative_to(self.project).as_posix() if exact.is_relative_to(self.project) else ""
                if target not in allowed:
                    candidates = [p for p in allowed if p.endswith("/" + name)]
                    target = candidates[0] if len(candidates) == 1 else ""
                if target:
                    result.append((target, line))
            self._include_cache[key] = result
        return self._include_cache[key]

    def _include_paths(self, component, relative):
        key = (component, relative)
        if key in self._closure_cache:
            return self._closure_cache[key]
        result, pending = {relative: []}, [relative]
        while pending:
            current = pending.pop()
            for target, line in self._included(component, current):
                if target in result:
                    continue
                result[target] = result[current] + [(current, line, target)]
                pending.append(target)
        self._closure_cache[key] = result
        return result

    def _constraints(self, paths, relative, line):
        result = {}
        if relative not in paths:
            return None
        for path, at in [(p, n) for p, n, _ in paths[relative]] + [(relative, line)]:
            events = self._branch_events.get(path, [(0, ())])
            index = bisect_right([event[0] for event in events], at) - 1
            for beginning, branch in events[index][1]:
                key = (path, beginning)
                if key in result and result[key] != branch:
                    return None
                result[key] = branch
        return result

    @staticmethod
    def _compatible_constraints(*constraints):
        seen = {}
        for values in constraints:
            if values is None:
                return False
            for key, branch in values.items():
                if key in seen and seen[key] != branch:
                    return False
                seen[key] = branch
        return True

    def _valid_macro_use(self, component, macro, context, relative, line):
        """Definition must reach this use in order, without an intervening kill.

        Inclusion-event tuples preserve source order across nested includes.
        Branch identities reject opposite #if/#else arms without evaluating
        build flags.  Unknown intervening redefinitions are rejected.
        """
        paths = self._include_paths(component, context)
        if macro["path"] not in paths or relative not in paths:
            return False
        order = lambda path, at: tuple(edge[1] for edge in paths[path]) + (at,)
        defined, used = order(macro["path"], macro["line"]), order(relative, line)
        if defined >= used:
            return False
        origin = self._constraints(paths, macro["path"], macro["line"])
        destination = self._constraints(paths, relative, line)
        if not self._compatible_constraints(origin, destination):
            return False
        for event in self._macros[component].get(macro["name"], []) + self._undefs.get(macro["name"], []):
            if event["path"] not in paths:
                continue
            changed = order(event["path"], event["line"])
            if defined < changed < used and self._compatible_constraints(origin, destination, self._constraints(paths, event["path"], event["line"])):
                return False
        return True

    def _signature_view(self, component, definition, context, relative):
        """Apply only uniquely active literal type macros in this source view."""
        evidence, types = [], list(definition.parameter_types)
        for _ in range(4):
            replacements = {}
            for name in sorted(set(re.findall(r"\b[A-Za-z_]\w*\b", " ".join(types)))):
                macros = [m for m in self._macros[component].get(name, []) if m["parameters"] is None
                          and re.fullmatch(r"[A-Za-z_]\w*(?:\s+[A-Za-z_]\w*)*", m["replacement"])
                          and self._valid_macro_use(component, m, context, relative, definition.line)]
                choices = {m["replacement"] for m in macros}
                if len(choices) == 1 and name not in choices:
                    replacements[name] = next(iter(choices))
                    evidence.extend(macros[:1])
            if not replacements:
                break
            types = [re.sub(r"\b[A-Za-z_]\w*\b", lambda m: replacements.get(m[0], m[0]), value) for value in types]
        return Definition(definition.symbol, definition.line, definition.end_line, definition.signature,
                          tuple(types), definition.declaration_kind, definition.match_kind), evidence

    def _include_proofs(self, edges):
        return [{**self._proof(path, line, "implementation_include"), "includes": target} for path, line, target in edges]

    def _macro_proofs(self, macros):
        result, seen = [], set()
        for macro in macros:
            key = (macro["path"], macro["line"])
            if key in seen:
                continue
            seen.add(key)
            result.append({**self._proof(*key, "implementation_macro"), "macro": macro["name"],
                           "conditions": macro.get("conditions", [])})
        return result

    def _resolve_generated(self, component, records):
        targets = {r["symbol"]: r for r in records if not self._locations[r["id"]] and r["symbol"] not in C_KEYWORDS}
        if not targets:
            return
        self._resolve_width_macros(component, targets)
        files = self._paths[component]
        body_generators = {m["name"] for values in self._macros[component].values() for m in values if "{" in m["replacement"]}
        for _ in range(8):
            extra = {m["name"] for values in self._macros[component].values() for m in values
                     if m["parameters"] is not None and any(call[1] in body_generators for call in IDENTIFIER.finditer(m["replacement"]))}
            if extra <= body_generators:
                break
            body_generators.update(extra)
        included_by = defaultdict(list)
        for path in sorted(files):
            for target, line in self._included(component, path):
                included_by[target].append((path, line))
        # Object-like renames in an actual including translation unit, e.g.
        # decFloatToBCD -> decSingleToBCD or FUNC_TRANSFORM -> pffft_transform.
        for macro_list in self._macros[component].values():
            for macro in macro_list:
                public = macro["replacement"]
                if macro["parameters"] is not None or public not in targets:
                    continue
                row = targets[public]
                forward = self._include_paths(component, macro["path"])
                for relative, definition, conditions in self._definitions[component].get(macro["name"], []):
                    reverse = self._include_paths(component, relative)
                    edges = forward.get(relative) if relative in forward else reverse.get(macro["path"])
                    context = macro["path"] if relative in forward else relative
                    if edges is None or not self._valid_macro_use(component, macro, context, relative, definition.line):
                        continue
                    viewed, type_macros = self._signature_view(component, definition, context, relative)
                    if signature_match(row, viewed) is None:
                        continue
                    proofs = self._macro_proofs([macro] + type_macros) + self._include_proofs(edges)
                    self._locations[row["id"]].append(self._location(row, relative, viewed, conditions,
                                                                     match_kind="included_object_macro_rename", evidence=proofs))
        # A template with naming macros is meaningful only in a concrete
        # source inclusion context.  Other translation units' defines never
        # leak into this environment.
        for relative in sorted(files):
            curried = relative in self._curried_files
            if not curried and not self._file_calls.get(relative, set()).intersection(body_generators):
                continue
            contexts = [(relative, [])]
            if relative.endswith(".c"):
                contexts.extend((parent, [(parent, line, relative)]) for parent, line in included_by.get(relative, [])
                                if parent.endswith(".c"))
            source = SourceText(self._read(relative))
            for context, instance_edges in contexts:
                closure = self._include_paths(component, context)
                environment = defaultdict(list)
                for path in sorted(closure):
                    for macro in self._file_macros.get(path, []):
                        environment[macro["name"]].append(macro)
                # The source's own macros are included when it is itself a
                # template reached through a context.
                for name in list(environment):
                    own = [m for m in environment[name] if m["path"] == context]
                    if own:
                        environment[name] = own
                for match in IDENTIFIER.finditer(source.code):
                    name = match[1]
                    macros = [m for m in environment.get(name, []) if m["parameters"] is not None]
                    if not macros:
                        continue
                    opening = source.code.find("(", match.start(), match.end())
                    end = _balanced(source.code, opening)
                    if end is None:
                        continue
                    arguments = _macro_arguments(source.code[opening + 1:end - 1])
                    after = re.match(r"\s*\(", source.code[end:])
                    if after and curried:
                        self._resolve_named_template(source, relative, match, end, after, environment,
                                                     targets, instance_edges, component, context)
                    for macro in macros:
                        if macro["name"] not in body_generators:
                            continue
                        self._resolve_body_template(source, relative, match, arguments, macro, targets,
                                                    closure.get(macro["path"], []) + instance_edges, component, context, environment)

    def _resolve_named_template(self, source, relative, match, macro_end, after, environment, targets, include_edges, component, context):
        opening = macro_end + after.end() - 1
        closing = _balanced(source.code, opening)
        if closing is None:
            return
        tail = re.match(r"\s*\{", source.code[closing:])
        if not tail:
            return
        body = closing + tail.end() - 1
        prior = bisect_right(source.boundaries, match.start()) - 1
        begin = source.boundaries[prior] + 1 if prior >= 0 else 0
        prefix = source.code[begin:match.start()]
        if not prefix.strip() or re.search(r"[=+/?;{}]|->", prefix) or any(w in CONTROL for w in re.findall(r"[A-Za-z_]\w*", prefix)):
            return
        expression = source.code[match.start():macro_end]
        for symbol, macros in _expand_name(expression, environment):
            row = targets.get(symbol)
            if row is None or not all(self._valid_macro_use(component, m, context, relative, source.line(match.start())) for m in macros):
                continue
            signature = prefix + " " + symbol + source.code[opening:body]
            declaration = scan_decl(_tokens(signature), signature, True)
            if not declaration or declaration["name"] != symbol or declaration["kind"] == "callback":
                continue
            end = _balanced(source.code, body, "{", "}")
            definition = Definition(symbol, source.line(match.start()), source.line(end - 1) if end else source.line(body),
                                    declaration["signature"], tuple(p["c_type"] for p in declaration["parameters"]), declaration["kind"])
            definition, type_macros = self._signature_view(component, definition, context, relative)
            if signature_match(row, definition) is None:
                continue
            proofs = self._macro_proofs(macros + type_macros) + self._include_proofs(include_edges)
            location = self._location(row, relative, definition, source.conditions([definition.line]).get(definition.line, []),
                                      match_kind="expanded_name_macro", evidence=proofs)
            location["source_symbol_expression"] = expression.strip()
            self._locations[row["id"]].append(location)

    def _body_expansions(self, macro, arguments, environment, valid, depth=0):
        if depth > 8 or not valid(macro):
            return
        bindings = _macro_bindings(macro, arguments)
        if bindings is None:
            return
        replacement = re.sub(r"\b[A-Za-z_]\w*\b", lambda m: bindings.get(m[0], m[0]), macro["replacement"])
        for _ in range(8):
            expanded = re.sub(r"\b([A-Za-z_0-9]+)\s*##\s*([A-Za-z_0-9]+)\b", r"\1\2", replacement)
            if expanded == replacement:
                break
            replacement = expanded
        if "##" in replacement:
            return
        if "{" in replacement:
            yield replacement, [macro]
            return
        # A wrapper such as SIMPLE_GET_SET(x) -> SIMPLE_GET(x) SIMPLE_SET(x).
        # Only a complete sequence of macro calls is expanded, never arbitrary
        # C expressions or a guessed family name.
        cursor, calls = 0, []
        while cursor < len(replacement):
            call = re.match(r"[\s;]*([A-Za-z_]\w*)\s*\(", replacement[cursor:])
            if not call:
                if replacement[cursor:].strip(" \t\r\n;"):
                    return
                break
            opening = cursor + call.end() - 1
            closing = _balanced(replacement, opening)
            if closing is None:
                return
            calls.append((call[1], _macro_arguments(replacement[opening + 1:closing - 1])))
            cursor = closing
        for name, args in calls:
            for child in environment.get(name, []):
                if child["parameters"] is not None:
                    for text, proofs in self._body_expansions(child, args, environment, valid, depth + 1):
                        yield text, [macro] + proofs

    def _resolve_body_template(self, source, relative, match, arguments, macro, targets, include_edges, component, context, environment):
        # A standalone top-level invocation is an instantiation.  A macro call
        # inside another function cannot claim that function's implementation.
        before = source.code[:match.start()]
        linkage_depth = sum(begin < match.start() < end for begin, end in source.linkage_spans)
        if before.count("{") - before.count("}") != linkage_depth:
            return
        line_start = source.code.rfind("\n", 0, match.start()) + 1
        if source.code[line_start:match.start()].strip():
            return
        if not self._valid_macro_use(component, macro, context, relative, source.line(match.start())):
            return
        valid = lambda item: self._valid_macro_use(component, item, context, relative, source.line(match.start()))
        for replacement, expansion_macros in self._body_expansions(macro, arguments, environment, valid):
            for generated in scan_definitions(replacement, targets):
                row = targets[generated.symbol]
                if signature_match(row, generated) is None:
                    continue
                line = source.line(match.start())
                definition = Definition(generated.symbol, line, line, generated.signature, generated.parameter_types, generated.declaration_kind)
                body_proofs = []
                for item in expansion_macros:
                    body_proofs.extend({**proof, "role": "macro_body_definition" if "{" in item["replacement"] else "implementation_macro"}
                                       for proof in self._macro_proofs([item]))
                location = self._location(row, relative, definition, source.conditions([line]).get(line, []),
                                          match_kind="function_body_macro", evidence=body_proofs + self._include_proofs(include_edges))
                location["implementation_kind"] = "c_macro_instantiation" if relative.endswith(".c") else "header_macro"
                location["source_symbol_expression"] = macro["name"]
                self._locations[row["id"]].append(location)

    def _resolve_width_macros(self, component, targets):
        if component != "knowledge_extra:pcre2":
            return
        macros = self._macros[component]
        compact = lambda value: re.sub(r"\s+", "", value)
        for symbol, row in targets.items():
            match = re.fullmatch(r"(pcre2_\w+)_(8|16|32)", symbol)
            if not match:
                continue
            source_symbol, width = match.groups()
            aliases = [m for m in macros.get(source_symbol, []) if m["parameters"] is None
                       and compact(m["replacement"]) == "PCRE2_SUFFIX(" + source_symbol + "_)"]
            for alias in aliases[:1]:
                file_macros = self._file_macros[alias["path"]]
                proof_chain = [alias]
                for name, expected_parameters, replacements in (
                    ("PCRE2_JOIN", ["a", "b"], {"a##b"}),
                    ("PCRE2_GLUE", ["a", "b"], {"PCRE2_JOIN(a,b)"}),
                    ("PCRE2_SUFFIX", ["a"], {"PCRE2_GLUE(a,PCRE2_LOCAL_WIDTH)", "PCRE2_GLUE(a,PCRE2_CODE_UNIT_WIDTH)"}),
                ):
                    found = [m for m in file_macros if m["name"] == name and m["parameters"] == expected_parameters
                             and compact(m["replacement"]) in replacements]
                    if not found:
                        break
                    proof_chain.extend(found)
                else:
                    for relative, definition, conditions in self._definitions[component].get(source_symbol, []):
                        if not relative.endswith(".c") or signature_match(row, definition) is None:
                            continue
                        location = self._location(row, relative, definition, conditions, match_kind="width_macro_definition",
                                                  evidence=self._macro_proofs(proof_chain))
                        location["configuration"] = "PCRE2_CODE_UNIT_WIDTH=" + width
                        self._locations[row["id"]].append(location)

    def _resolve_namespaces(self):
        try:
            from source_implementation_namespaces import namespace_routes
        except ImportError:
            return
        targets = {(r["component"], r["symbol"]): r for r in self.records.values()}
        for route in namespace_routes(self.project, self._read):
            row = targets.get((route["component"], route["symbol"]))
            if row is None or self._locations[row["id"]]:
                continue
            for relative, definition, conditions in self._definitions[row["component"]].get(route["source_symbol"], []):
                if route.get("source_paths") and relative not in route["source_paths"]:
                    continue
                if signature_match(row, definition) is None:
                    continue
                proofs = [{**self._proof(proof["path"], proof["line"], proof["role"]),
                           **{k: v for k, v in proof.items() if k not in ("path", "line", "role")}}
                          for proof in route["evidence"]]
                location = self._location(row, relative, definition, conditions,
                                          match_kind=route.get("match_kind", "build_namespace_rename"), evidence=proofs)
                if route.get("note"):
                    location["note"] = route["note"]
                self._locations[row["id"]].append(location)

    def _resolve_compatible_sources(self):
        relative = PREFIX + "vendor/lodepng/lodepng.cpp"
        recipe = PREFIX + "extensions/graphics/CMakeLists.txt"
        targets = {r["symbol"]: r for r in self.records.values() if r["component"] == "graphics:lodepng"}
        if not targets or not all((self.project / p).is_file() for p in (relative, recipe)):
            return
        text = self._read(recipe).decode()
        expected = 'configure_file("${_gfx_vendor}/lodepng/lodepng.cpp" "${_gfx_view}/lodepng.c" COPYONLY)'
        if expected not in text or '_gfx_library(lodepng "${_gfx_view}/lodepng.c")' not in text:
            return
        source = SourceText(self._read(relative))
        definitions = list(scan_definitions(source, targets))
        conditions = source.conditions(d.line for d in definitions)
        proof = self._proof(recipe, text.count("\n", 0, text.index(expected)) + 1, "retained_c_compatible_copy_recipe")
        for definition in definitions:
            row = targets[definition.symbol]
            if signature_match(row, definition) is None:
                continue
            location = self._location(row, relative, definition, conditions.get(definition.line, []),
                                      match_kind="verified_c_compatible_copy", evidence=[proof])
            location["implementation_kind"] = "c_compatible_source"
            self._locations[row["id"]].append(location)

    def resolve_entry(self, record):
        """Return independent dictionaries; renderers may add presentation data."""
        locations = self._locations.get(record["id"], [])
        unique = {(value["path"], value["line"], value["symbol"], value["match_kind"]): value for value in locations}
        return json.loads(json.dumps(sorted(unique.values(), key=lambda x: (x["implementation_kind"] != "c_source", x["path"], x["line"], x["match_kind"]))))

    def report(self):
        counts, by_component, unresolved = Counter(), defaultdict(Counter), []
        multiple = []
        for entry_id, record in sorted(self.records.items()):
            locations = self.resolve_entry(record)
            kinds = {value["implementation_kind"] for value in locations}
            category = ("c_source" if "c_source" in kinds else "c_macro_instantiation" if "c_macro_instantiation" in kinds
                        else "c_compatible_source" if "c_compatible_source" in kinds
                        else "header_body" if kinds & {"header_inline", "header_implementation"}
                        else "header_macro" if kinds else "unresolved")
            counts[category] += 1
            by_component[record["component"]][category] += 1
            if len({(loc["path"], loc["line"]) for loc in locations}) > 1:
                multiple.append(entry_id)
            if not locations:
                reason = "no_retained_component_sources" if not self._paths[record["component"]] else self._rejected[entry_id][0]["reason"] if self._rejected[entry_id] else "no_verified_definition"
                unresolved.append({"id": entry_id, "component": record["component"], "symbol": record["symbol"], "reason": reason})
        return {"format": FORMAT, "methods": len(self.records), "coverage": dict(sorted(counts.items())),
                "multiple_implementations": len(multiple), "multiple_ids": multiple,
                "components": {key: dict(sorted(value.items())) for key, value in sorted(by_component.items())},
                "unresolved": unresolved, "inputs": dict(sorted(self.source_files.items())),
                "input_fingerprint": _sha(_json(self.source_files)), "scan": dict(self._scan_counts),
                "limitations": ["Source links do not prove a selected build or executable native admission.",
                                "Conditional/platform variants are retained without evaluating the preprocessor.",
                                "No source location is synthesized from a function name or a neighbouring call."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--records", type=Path)
    parser.add_argument("--revision")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    path = args.records or args.project / "docs/core_catalog/bindings/help/index.json.gz"
    raw = path.read_bytes()
    document = json.loads(gzip.decompress(raw) if path.suffix == ".gz" else raw)
    records = document.get("entries", document)
    revision = args.revision or document.get("coverage", {}).get("source_revision")
    resolver = SourceImplementationResolver(args.project, records, revision=revision)
    output = {"format": FORMAT, "entries": {key: resolver.resolve_entry(record) for key, record in sorted(resolver.records.items())},
              "report": resolver.report()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(_json(output) + b"\n")
    print(json.dumps({key: output["report"][key] for key in ("methods", "coverage", "multiple_implementations", "scan", "input_fingerprint")}, ensure_ascii=False))


if __name__ == "__main__":
    main()

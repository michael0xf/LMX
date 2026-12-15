#!/usr/bin/env python3
"""Recover argument meanings from the retained, pinned native sources.

This is a documentation refresh tool, not a C compiler.  It only associates an
own comment with an exact symbol and a matching ordered native signature.  A
second route follows a body consisting of one unchanged forwarding call.  The
source path, physical line and content hash are retained for every result.
Existing argument meanings always win.  No meaning is guessed from a name.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
import gzip
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess


NONCODE = re.compile(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', re.S)
IDENTIFIER = re.compile(r"\b([A-Za-z_]\w*)\s*\(")
CONTROL = {"return", "if", "else", "for", "while", "switch", "case", "goto", "do", "break", "continue", "throw", "sizeof"}
TYPES = r"(?:unsigned\s+|signed\s+|const\s+|struct\s+|enum\s+)*(?:[A-Za-z_]\w*)(?:\s*\*|\s*\[[^]]*\])*"
PARAM_TAG = re.compile(r"^[@\\]param(?:\s*\[([^]]+)\])?\s+([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)\s*(.*)$")
ROW = re.compile(r"^([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)(?:\[[^]]*\])?\s*(?::|--?)(?:\s+(.*))?$")
GNOME = re.compile(r"^@([A-Za-z_]\w*):\s*(.*)$")
TABLE_ROW = re.compile(r"^(\*?[A-Za-z_]\w*(?:\s*,\s*\*?[A-Za-z_]\w*)*)\s+(" + TYPES + r")\s+(.+)$")
SECTION = re.compile(r"^(Given(?: and [Rr]eturned)?|Returned|Input(?:[ /]output)?|Output)(?:\s*\([^)]*\))?\s*:\s*(\([^)]*\))?\s*$", re.I)
END_SECTION = re.compile(r"^(?:Notes?|References?|Called|Copyright|This revision|Licensing|Modified|Author|See also|Returns?|Return value|On return|Tech(?:nical)? details|Parameters?|Arguments?|In|Out|Input|Output)\s*[:(]", re.I)


def _rows(records):
    return list(records.values()) if isinstance(records, dict) else list(records)


def _space(text):
    text = re.sub(r"[@\\](?:a|b|c|e|p)\s+([\w.*]+)", r"`\1`", text)
    text = re.sub(r"[@\\]ref\s+([\w]+)", r"`\1`", text)
    text = re.sub(r"</?(?:p|br|b|em|code|strong)[^>]*>", " ", text, flags=re.I)
    return re.sub(r"\s+", " ", html.unescape(text)).strip().rstrip("\\").strip()


def _type(value):
    value = re.sub(r"\bregister\s+", "", value)
    # A one-dimensional formal array is adjusted to a pointer by C itself.
    # Keep multidimensional declarators and callback types conservative.
    if value.count("[") == 1 and "(" not in value:
        value = re.sub(r"\[[^]]*\]", "*", value)
    return re.sub(r"\s+", "", value)


def _parameters(text):
    parts, start, depth = [], 0, 0
    for pos, char in enumerate(text):
        if char in "([":
            depth += 1
        elif char in ")]":
            depth -= 1
        elif char == "," and depth == 0:
            parts.append((start, pos, text[start:pos].strip()))
            start = pos + 1
    parts.append((start, len(text), text[start:].strip()))
    return [] if len(parts) == 1 and parts[0][2] in {"void", ""} else parts


def _shape(text, expected=None):
    if expected and _type(text) == _type(expected):
        return None, text
    callback = re.search(r"\(\s*\*\s*([A-Za-z_]\w*)\s*\)", text)
    function = re.search(r"\b([A-Za-z_]\w*)\s*\([^;{}]*\)\s*$", text)
    match = callback or function or re.search(r"\b([A-Za-z_]\w*)\s*(?:\[[^]]*\]\s*)*$", text)
    if not match:
        return None
    start, end = match.span(1)
    typ = text[:start] + text[end:]
    if not typ.strip():
        return None
    return match[1], typ


def _balanced(text, opening, limit=24000):
    depth, pos, end = 1, opening + 1, min(len(text), opening + limit)
    while pos < end and depth:
        depth += (text[pos] == "(") - (text[pos] == ")")
        pos += 1
    return pos if depth == 0 else None


def _clean_lines(raw, line):
    """Clean C comment margins without losing physical source line numbers."""
    result = []
    for offset, value in enumerate(raw.splitlines()):
        value = re.sub(r"^\s*/\*+[!]?[ ]?", "", value)
        value = re.sub(r"\*/\s*$", "", value)
        value = re.sub(r"^\s*//[/!]?[ ]?", "", value)
        value = re.sub(r"^\s*\*+[ ]?", "", value)
        result.append((line + offset, value.rstrip()))
    return result


def _direction(section):
    section = section.lower().replace(" ", "")
    if "givenandreturned" in section or "input/output" in section or "inputoutput" in section:
        return "in,out"
    return "out" if section in {"returned", "output"} else "in"


def _group_meaning(names, description):
    """Split only relationships explicitly named in a source table row."""
    if len(names) == 1:
        return {names[0]: description}
    if len(names) == 2 and re.search(r"2-part|two-part", description, re.I):
        return {name: f"{part} part of {description}; the date is `{names[0]} + {names[1]}`."
                for name, part in zip(names, ("First", "Second"))}
    if len(names) == 2:
        for first, second in (("right ascension", "declination"), ("longitude", "latitude"),
                              ("RA", "Dec"), ("azimuth", "elevation"),
                              ("hour angle", "declination"), ("cosine", "sine"),
                              ("longitude", "obliquity"), ("hour", "minute")):
            pattern = re.compile(r"^(.*?)\b" + re.escape(first) + r"\s*(?:and|,)\s*" + re.escape(second) + r"\b(.*)$", re.I)
            match = pattern.match(description)
            if match:
                return {names[0]: match[1] + first + match[2], names[1]: match[1] + second + match[2]}
    if len(names) == 3:
        calendar = re.match(r"^year,\s*month,\s*day\b(.*)$", description, re.I)
        if calendar:
            return {name: word + calendar[1] for name, word in zip(names, ("year", "month", "day"))}
    # Retain the source's joint meaning, with its explicit member position.
    return {name: f"{description} (argument {position + 1} of the source group `{', '.join(names)}`)."
            for position, name in enumerate(names)}


def parse_argument_comment(lines, names, *, structured_subjects=False):
    """Read labelled argument prose, including SOFA/ERFA and Burkardt tables.

    Input is (physical line number, cleaned line) pairs.  Unknown member names
    stop a parameter continuation; a structure's fields never become methods'
    arguments merely because they appear below its row.
    """
    names = set(names)
    typed_usage = _typed_usage_contracts(lines, names)
    lower = defaultdict(list)
    for name in names:
        lower[name.lower()].append(name)
    result, pending, section, section_context, parameter_section, erfa_section = {}, None, None, "", False, False
    fenced, example_section = False, False

    def flush():
        nonlocal pending
        if not pending:
            return
        description = _space(" ".join(pending["lines"])).lstrip("| ")
        if re.search(r"[A-Za-z]", description):
            for name, meaning in _group_meaning(pending["names"], description).items():
                if name in names:
                    result.setdefault(name, {"description": meaning, "line": pending["line"],
                                             "direction": pending.get("direction")})
        pending = None

    for number, raw in lines:
        value = raw.strip().rstrip("\\").strip()
        indentation = len(raw) - len(raw.lstrip())
        if value.startswith("```") or re.match(r"^[@\\](?:code|endcode|verbatim|endverbatim)\b", value):
            flush()
            fenced = not fenced
            continue
        if fenced:
            continue
        if re.match(r"^(?:Example(?:s| usage)?|Usage example|Sample code)\s*:|^[@\\]example\b", value, re.I):
            flush()
            example_section = True
            continue
        if not value:
            flush()
            continue
        if re.search(r"^(?:Copyright|SPDX-License|TERMS AND CONDITIONS|Permission is hereby)", value, re.I):
            flush()
            break
        head = SECTION.match(value)
        if head:
            flush()
            example_section = False
            section = None if "function value" in value.lower() else _direction(head[1])
            section_context = head[2] or ""
            erfa_section = head[1].lower().startswith(("given", "returned"))
            continue
        if re.fullmatch(r"(?:Parameters?|Arguments?)\s*:?", value, re.I):
            flush()
            parameter_section = True
            example_section = False
            continue
        if example_section:
            continue
        if re.fullmatch(r"Return Value|Returns|Remarks|Thread Safety|Callback Safety|See Also", value, re.I):
            flush()
            parameter_section = False
            section = None
            continue
        if re.fullmatch(r"[-=]{3,}", value):
            flush()
            continue
        tag = PARAM_TAG.match(value)
        gnome = GNOME.match(value)
        row = ROW.match(value)
        if (row and pending and row[1] not in names
                and re.fullmatch(r"[A-Z][A-Z0-9]*_[A-Z0-9_]+", row[1])
                and indentation > pending["indentation"]):
            # Named enum choices belong to the indented parameter contract.
            # Return/error alternatives at a shallower level end that contract.
            pending["lines"].append(value)
            continue
        aligned = re.match(r"^([A-Za-z_]\w*)[ \t]{2,}(.+)$", value) if parameter_section else None
        table = TABLE_ROW.match(value) if section and erfa_section else None
        if table:
            # A continuation such as "the table to be reset" is ordinary
            # English, not another typed field.  ERFA's records use these C
            # type spellings (including its explicitly named native structs).
            base_type = re.findall(r"[A-Za-z_]\w*", re.sub(r"\[[^]]*\]", "", table[2]))[-1]
            if base_type not in {"double", "float", "int", "char", "long", "short", "bool", "void"} and not base_type.startswith("era") and not base_type.endswith("_t"):
                table = None
        matched, description, direction = [], None, None
        if tag:
            matched, description, direction = re.split(r"\s*,\s*", tag[2]), tag[3], tag[1]
        elif gnome:
            matched, description = [gnome[1]], gnome[2]
        elif row:
            matched, description = re.split(r"\s*,\s*", row[1]), row[2] or ""
        elif aligned:
            matched, description = [aligned[1]], aligned[2]
        elif table:
            matched = [name.lstrip("*") for name in re.split(r"\s*,\s*", table[1])]
            description, direction = table[3], section
            if section_context:
                description += " " + section_context
        else:
            # miniaudio's underlined Parameters sections use a name on its
            # own line, followed by indented prose.
            paragraph = re.fullmatch(r"([A-Za-z_]\w*)\s*(?:\((in|out|in/out)(?:,\s*optional)?\))?", value, re.I) if parameter_section else None
            # HDF5's implementation contracts spell the native declaration,
            # then an explicit IN/OUT label on the same line.
            typed_direction = re.match(r"^(.*?)\s*;?\s+(IN/OUT|IN|OUT)\s*:\s*(.+)$", value)
            if paragraph:
                matched, description = [paragraph[1]], ""
                direction = (paragraph[2] or "").lower().replace("/", ",")
            elif typed_direction:
                description = ""  # Even an unknown formal ends the prior row.
                shape = _shape(typed_direction[1])
                if shape and shape[0] in names:
                    matched, description = [shape[0]], typed_direction[3]
                    direction = typed_direction[2].lower().replace("/", ",")
            # Burkardt uses either "Input, double A[N], ..." or an Input:
            # section followed by "double A[N], ...".
            burkardt = re.match(r"^(?:(Input(?:/output)?|Output)\s*,\s*)?(.*)$", value, re.I)
            content = burkardt[2]
            if description is None and (section or burkardt[1]):
                typed = re.match(r"^(?:const\s+|unsigned\s+|signed\s+|struct\s+)*(?:[A-Za-z_]\w*)\s+\**([A-Za-z_]\w*)(?:\s*\[[^]]*\])*(?:\s*\([^)]*\))?\s*,\s*(.+)$", content)
                if typed and len(lower.get(typed[1].lower(), [])) == 1:
                    matched = list(lower[typed[1].lower()])
                    description = typed[2]
                    while True:
                        extra = re.match(r"^([A-Za-z_]\w*)(?:\s*\[[^]]*\])?\s*,\s*(.+)$", description)
                        if not extra or len(lower.get(extra[1].lower(), [])) != 1:
                            break
                        matched.extend(lower[extra[1].lower()])
                        description = extra[2]
                    direction = _direction(burkardt[1]) if burkardt[1] else section
            if description is None and (parameter_section or structured_subjects):
                # DecNumber uses clear grammatical subjects in its contracts.
                subject = re.match(r"^\*?([A-Za-z_]\w*)\s+(is|are|must be|specifies|contains|receives|holds|points to|gets|will be|should be|indicates|selects)\s+(.+)$", value)
                if subject and subject[1] in names:
                    matched, description = [subject[1]], subject[2] + " " + subject[3]
            if description is None:
                explicit = re.match(r"^[Tt]he (?:parameter|argument) ([A-Za-z_]\w*) (will receive .+)$", value)
                if explicit and explicit[1] in names:
                    matched, description = [explicit[1]], explicit[2]
        if description is not None:
            flush()
            matched = [name for name in matched if name in names]
            if matched:
                pending = {"names": matched, "lines": [description], "line": number,
                           "direction": direction, "indentation": indentation}
            continue
        command = re.match(r"^[@\\]([A-Za-z]+)\b", value)
        block_command = command and command[1] not in {"a", "b", "c", "e", "p", "ref", "link", "endlink", "f"}
        if (END_SECTION.match(value) or re.match(r"^returns?\s+", value, re.I) or block_command
                or (re.match(r"^\d+\)", value) and (not pending or indentation <= pending["indentation"]))):
            flush()
            section = None
            parameter_section = False
            continue
        if pending:
            # Unknown typed table members have already flushed pending above.
            if re.match(r"^(?:[{}]|return\b.*;|(?:if|for|while)\s*\(|[A-Za-z_]\w*\s*(?:=|\+=|-=|->).*[;{}])", value):
                flush()
            else:
                pending["lines"].append(value)
    flush()
    full_text = " ".join(value.strip() for _, value in lines)
    equation_lines = []
    for _, value in lines:
        if "This computes" in value:
            equation_lines = [value[value.index("This computes"):].strip()]
            continue
        if equation_lines:
            if not value.strip() or re.match(r"\s*\*?(?:" + "|".join(re.escape(name) for name in names) + r")\s+(?:is|are|gets)\b", value):
                break
            equation_lines.append(value.strip())
    if equation_lines:
        equation_text = _space(" ".join(equation_lines)).rstrip(".")
        for meaning in result.values():
            if re.match(r"is [A-Z](?:\b|,)", meaning["description"]):
                meaning["description"] += ". " + equation_text + "."
    if re.search(r"All (?:the )?(?:angular )?arguments are (?:angles )?in radians", full_text, re.I):
        for meaning in result.values():
            if not re.search(r"\brad(?:ian)?s?\b", meaning["description"]):
                meaning["description"] += " (radians)"
    # Some sources spread one 2-part date across two separate table rows.
    ordered = list(result)
    for first, second in zip(ordered, ordered[1:]):
        a, b = result[first], result[second]
        if a["description"].endswith("...") and b["description"].startswith("..."):
            whole = a["description"][:-3].rstrip() + " " + b["description"][3:].lstrip()
            if "2-part" in whole and a.get("direction") == b.get("direction"):
                split = _group_meaning([first, second], whole)
                a["description"], b["description"] = split[first], split[second]
    for name, meaning in typed_usage.items():
        # A later callback contract can reuse a function's parameter names.
        # Refine the first own row, never replace it with the callback's row.
        if name not in result or meaning["line"] <= result[name]["line"]:
            result[name] = meaning
    return result


def _typed_usage_contracts(lines, names):
    """Read explicit C-declaration + IN/OUT rows across source line wrapping.

    The HDF5 retained USAGE tables sometimes wrap a native type and its formal
    onto separate physical lines, or put the next declaration on the end of
    the previous prose line.  The semicolon and IN/OUT marker prove the row
    boundary; plain mentions of a formal are not considered boundaries.
    """
    if not names:
        return {}
    # Unknown formals also delimit rows. Some retained tables use a colon or
    # no punctuation instead of a semicolon after the native declaration.
    marker = re.compile(r"\b(?:const\s+)?(?:struct\s+)?[A-Za-z_]\w*\s+\**([A-Za-z_]\w*)\s*[;:]?\s+(IN/OUT|IN|OUT)\s*:\s*")
    paragraphs, part = [], []
    for number, value in lines:
        if not value.strip() or re.fullmatch(r"(?:RETURNS?|DESCRIPTION|NOTES?|PURPOSE|USAGE)", value.strip(), re.I):
            if part:
                paragraphs.append(part)
            part = []
        else:
            part.append((number, value.strip()))
    if part:
        paragraphs.append(part)
    result = {}
    for paragraph in paragraphs:
        text, positions = "", []
        for number, value in paragraph:
            positions.append((len(text), number))
            text += value + " "
        matches = list(marker.finditer(text))
        if len(matches) < 2:
            continue
        for index, match in enumerate(matches):
            end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
            description = _space(text[match.end():end])
            if not description or match[1] not in names:
                continue
            number = max((position for position in positions if position[0] <= match.start()), default=positions[0])[1]
            result.setdefault(match[1], {"description": description, "line": number, "direction": match[2].lower().replace("/", ",")})
    return result


def _commented_parameter_declaration(value):
    if not value.rstrip().endswith((",", ";")):
        return False
    parts = _parameters(value.rstrip().rstrip(",;"))
    shapes = [_shape(part[2]) for part in parts]
    return bool(shapes) and all(shape and ("*" in shape[1] or re.match(r"^(?:const\s+)?(?:unsigned\s+|signed\s+)?(?:int|char|double|float|short|long|[A-Za-z_]\w*_t)\b", shape[1])) for shape in shapes)


def _documented_shapes(raw, symbol, arguments):
    """Recover names from an exact documented prototype of unnamed formals."""
    text = "\n".join(value for _, value in _clean_lines(raw, 1))
    found = []
    for match in re.finditer(r"\b" + re.escape(symbol) + r"\s*\(", text):
        opening = text.find("(", match.start(), match.end())
        end = _balanced(text, opening)
        if end is None or not re.match(r"\s*;", text[end:]):
            continue
        shapes = _same_signature(_parameters(text[opening + 1:end - 1]), arguments)
        if shapes and all(shape[0] for shape in shapes):
            found.append(shapes)
    if found and all(value == found[0] for value in found):
        return found[0]
    return None


def _source_text(path):
    return _source_data(path.read_bytes())


def _source_data(data):
    """Lex source bytes without assuming they came from a filesystem path."""
    text = data.decode("utf-8", errors="replace")
    offsets = [0] + [match.end() for match in re.finditer("\n", text)]
    comments = []

    def mask(match):
        token = match.group()
        if token.startswith(("/*", "//")):
            comments.append((match.start(), match.end(), token))
        return re.sub(r"[^\n]", " ", token)

    masked = NONCODE.sub(mask, text)
    # Consecutive line/block comments form one documentation block.  This also
    # handles DecNumber's one block comment per physical line.
    merged = []
    for begin, end, raw in comments:
        own_line = offsets[bisect_right(offsets, begin) - 1]
        previous_own_line = offsets[bisect_right(offsets, merged[-1][0]) - 1] if merged else 0
        if (merged and not text[merged[-1][1]:begin].strip()
                and not text[own_line:begin].strip()
                and not text[previous_own_line:merged[-1][0]].strip()):
            old_begin, _, _ = merged.pop()
            merged.append((old_begin, end, text[old_begin:end]))
        else:
            merged.append((begin, end, raw))
    return data, text, masked, offsets, merged, comments


def _prefix_ok(prefix):
    prefix = re.sub(r"(?m)^\s*#[^\n]*(?:\\\n[^\n]*)*", "", prefix).strip()
    if not prefix or any(word in CONTROL for word in re.findall(r"[A-Za-z_]\w*", prefix)):
        return False
    # Export/type wrappers may contain parentheses.  A declaration prefix
    # contains no assignment, body/statement boundary or arithmetic expression.
    return bool(re.fullmatch(r"[A-Za-z_][A-Za-z_0-9\s*(),]*", prefix))


def _declarations(source, targets):
    _, text, masked, offsets, comments, inline = source
    ends = [comment[1] for comment in comments]
    starts = [comment[0] for comment in comments]
    # Documentation can be much longer than a small look-behind window (the
    # retained miniaudio device configuration is one such contract).  Work
    # from real C statement/body boundaries after comments and literals have
    # been masked; a documentation paragraph must not hide its declaration.
    boundaries = [match.start() for match in re.finditer(r"[;{}]", masked)]
    for match in IDENTIFIER.finditer(masked):
        symbol = match[1]
        if symbol not in targets:
            continue
        opening = masked.find("(", match.start(), match.end())
        end = _balanced(masked, opening)
        if end is None:
            continue
        tail = re.match(r"\s*([;{])", masked[end:end + 18000])
        if not tail:
            continue
        previous_boundary = bisect_right(boundaries, match.start()) - 1
        boundary = boundaries[previous_boundary] + 1 if previous_boundary >= 0 else 0
        if not _prefix_ok(masked[boundary:match.start()]):
            continue
        parts = _parameters(masked[opening + 1:end - 1])
        attached = []
        previous = bisect_right(ends, match.start()) - 1
        if previous >= 0:
            begin, finish, raw = comments[previous]
            own_line = offsets[bisect_right(offsets, begin) - 1]
            if not text[own_line:begin].strip() and not masked[finish:boundary].strip() and _prefix_ok(masked[finish:match.start()]):
                attached.append((begin, finish, raw, "preceding_argument_documentation"))
        body = end + tail.end() - 1
        first_after = bisect_right(starts, end - 1)
        for begin, finish, raw in comments[first_after:]:
            if begin >= body:
                break
            if not masked[end:begin].strip():
                attached.append((begin, finish, raw, "post_signature_argument_documentation"))
        if tail[1] == "{":
            first_body = bisect_right(starts, body)
            if first_body < len(comments):
                begin, finish, raw = comments[first_body]
                if not masked[body + 1:begin].strip():
                    attached.append((begin, finish, raw, "body_argument_documentation"))
        yield {"symbol": symbol, "position": match.start(), "line": bisect_right(offsets, match.start()),
               "opening": opening, "end": end, "body": body if tail[1] == "{" else None,
               "parts": parts, "comments": attached}


def _pinned_files(project, revision):
    output = subprocess.check_output(["git", "ls-tree", "-r", "-z", revision, "--", "third_party/"], cwd=project)
    result = {}
    for row in output.split(b"\0"):
        if not row:
            continue
        metadata, name = row.split(b"\t", 1)
        fields = metadata.split()
        if fields[1] == b"blob":
            result[name.decode("utf-8")] = fields[2].decode("ascii")
    return result


def _substitute(value, substitutions):
    for _ in range(4):
        changed = re.sub(r"\b[A-Za-z_]\w*\b", lambda match: substitutions.get(match[0], match[0]), value)
        if changed == value:
            break
        value = changed
    return value


def _same_signature(parts, arguments, substitutions=None):
    if len(parts) != len(arguments):
        return None
    shapes = [_shape(part[2], argument.get("c_type", "")) for part, argument in zip(parts, arguments)]
    if any(shape is None for shape in shapes):
        return None
    if any(_type(_substitute(shape[1], substitutions or {})) != _type(argument.get("c_type", "")) for shape, argument in zip(shapes, arguments)):
        return None
    return shapes


def _verified_source(project, path, pinned, revision, role, line=1):
    relative = path.relative_to(project).as_posix()
    data = path.read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if pinned.get(relative) != blob:
        raise ValueError(f"Source differs from pinned revision {revision}: {relative}")
    return {"path": relative, "line": line, "sha256": hashlib.sha256(data).hexdigest(), "role": role}


def _include_alias_jobs(project, files, targets, pinned, revision):
    """Follow explicit object-macro renames into directly included C files.

    DecNumber generates its three decimal formats this way.  Neither a shared
    prefix nor a guessed width links functions: the retained #define and
    #include directives provide both links and type substitutions.
    """
    jobs = []
    for path in sorted(files):
        if path.suffix != ".c":
            continue
        raw = path.read_text(errors="replace")
        clean = NONCODE.sub(lambda match: re.sub(r"[^\n]", " ", match[0]) if match[0].startswith(("/*", "//")) else match[0], raw)
        includes = list(re.finditer(r'(?m)^\s*#\s*include\s+"([^"\n]+\.c)"', clean))
        if not includes:
            continue
        definitions = defaultdict(list)
        for match in re.finditer(r"(?m)^\s*#\s*define\s+([A-Za-z_]\w*)[ \t]+([A-Za-z_]\w*)[ \t]*$", clean):
            definitions[match[1]].append((match[2], match.start(), 1 + clean.count("\n", 0, match.start())))
        aliases = {old: values[0] for old, values in definitions.items()
                   if len(values) == 1 and values[0][0] in targets and not re.search(r"#\s*undef\s+" + re.escape(old) + r"\b", clean)}
        if not aliases:
            continue
        substitutions = {old: values[0][0] for old, values in definitions.items() if len(values) == 1}
        type_proofs = []
        for include in re.finditer(r'(?m)^\s*#\s*include\s+"([^"\n]+\.h)"', clean):
            header = path.parent / include[1]
            if not header.is_file():
                continue
            header_text = header.read_text(errors="replace")
            types = defaultdict(list)
            for match in re.finditer(r"(?m)^\s*#\s*define\s+([A-Za-z_]\w*)[ \t]+((?:u?int(?:8|16|32|64)_t)|char|int|long|short)[ \t]*(?://[^\n]*)?$", header_text):
                types[match[1]].append(match[2])
            useful = {name: values[0] for name, values in types.items() if len(values) == 1}
            if useful:
                substitutions.update(useful)
                type_proofs.append(_verified_source(project, header, pinned, revision, "included_native_type_macros"))
        for include in includes:
            included = path.parent / include[1]
            if not included.is_file():
                continue
            local_targets = {old: targets[value] for old, (value, position, _) in aliases.items() if position < include.start()}
            if not local_targets:
                continue
            alias_proofs = {old: [_verified_source(project, path, pinned, revision, "explicit_native_symbol_macro", aliases[old][2]), *type_proofs]
                            for old in local_targets}
            jobs.append((included, local_targets, substitutions, alias_proofs))
    return jobs


def _quadrature_alias_jobs(project, component, targets, pinned, revision):
    """Read the retained CMake symbol list and explicit namespace operation."""
    families = {"base:stroud_rule": ("stroud_rule", "lmx_stroud_"),
                "base:sparse_grid_hw": ("sparse_grid_hw", "lmx_sparse_")}
    if component not in families:
        return []
    module, prefix = families[component]
    root = project / "third_party/lmx_c99_compact"
    build, listing = root / "cmake/Quadrature.cmake", root / "cmake/QuadratureSymbols.cmake"
    build_text, symbols_text = build.read_text(), listing.read_text()
    if f"set(_lmx_prefix {prefix})" not in build_text or 'target_compile_definitions(${_lmx_target} PRIVATE "${_lmx_symbol}=${_lmx_prefix}${_lmx_symbol}")' not in build_text:
        return []
    found = re.search(r"set\(_lmx_quad_" + re.escape(module) + r"_symbols\s+([^)]*)\)", symbols_text, re.S)
    if not found:
        return []
    symbols = found[1].split()
    local_targets = {symbol: targets[prefix + symbol] for symbol in symbols if prefix + symbol in targets}
    proof = _verified_source(project, build, pinned, revision, "explicit_build_symbol_namespace",
                             1 + build_text.count("\n", 0, build_text.index(f"set(_lmx_prefix {prefix})")))
    list_proof = _verified_source(project, listing, pinned, revision, "explicit_build_symbol_list", 1 + symbols_text.count("\n", 0, found.start()))
    path = root / "vendor" / module / (module + ".c")
    return [(path, local_targets, {}, {symbol: [proof, list_proof] for symbol in local_targets})]


def collect_argument_documentation(project_root, records, source_revision):
    """Return only proven meanings missing from the supplied help records.

    The stable source revision is mandatory.  Files differing from that Git
    object are rejected even when their path and symbol match.  All retained
    component C files/headers and each record's explicit source are considered.
    ``related_sources`` accompanies a single-call forwarding proof when used.
    """
    project = Path(project_root).resolve()
    rows = _rows(records)
    wanted = [record for record in rows if any(not argument.get("description") for argument in record.get("arguments", []))]
    components = defaultdict(list)
    all_symbols = defaultdict(list)
    for record in rows:
        all_symbols[(record["component"], record["symbol"])].append(record)
    for record in wanted:
        components[record["component"]].append(record)
    root = project / "third_party/lmx_c99_compact"
    manifest = {component["id"]: component for component in json.loads((root / "SOURCES.json").read_text())["components"]}
    pinned = _pinned_files(project, source_revision)
    output, forwarding = {}, []
    for component, selected in sorted(components.items()):
        targets = defaultdict(list)
        files = set()
        for record in selected:
            targets[record["symbol"]].append(record)
            for source in record.get("sources", []):
                files.add(project / source["path"])
        for directory in manifest.get(component, {}).get("paths", []):
            absolute = root / directory
            if absolute.is_file():
                files.add(absolute)
            elif absolute.is_dir():
                files.update(path for path in absolute.rglob("*") if path.is_file() and (path.suffix in {".c", ".h", ".inc"} or path.name.endswith(".h.in")))
        jobs = [(path, targets, {}, {}) for path in sorted(files)]
        jobs += _include_alias_jobs(project, files, targets, pinned, source_revision)
        jobs += _quadrature_alias_jobs(project, component, targets, pinned, source_revision)
        for path, local_targets, substitutions, alias_proofs in jobs:
            if not path.is_file():
                continue
            relative = path.relative_to(project).as_posix()
            if relative not in pinned:
                continue
            # A cheap exact word prefilter keeps large unrelated tables out of
            # the lexical scanner without one enormous alternation regexp.
            data = path.read_bytes()
            raw_text = data.decode("utf-8", errors="replace")
            if not any(match[1] in local_targets for match in IDENTIFIER.finditer(raw_text)):
                continue
            blob = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
            if blob != pinned[relative]:
                raise ValueError(f"Source differs from pinned revision {source_revision}: {relative}")
            digest = hashlib.sha256(data).hexdigest()
            source = _source_text(path)
            _, text, masked, offsets, _, comments = source
            comment_starts = [comment[0] for comment in comments]
            declarations = list(_declarations(source, local_targets))
            definitions = defaultdict(list)
            for declaration in declarations:
                if declaration["body"] is not None:
                    definitions[declaration["symbol"]].append(declaration)
            for declaration in declarations:
                for record in local_targets[declaration["symbol"]]:
                    arguments = record.get("arguments", [])
                    shapes = _same_signature(declaration["parts"], arguments, substitutions)
                    if shapes is None:
                        continue
                    remap = {shape[0]: argument["c_name"] for shape, argument in zip(shapes, arguments) if shape[0]}
                    named_definition = None
                    if any(not shape[0] for shape in shapes):
                        candidates = []
                        for definition in definitions[declaration["symbol"]]:
                            named = _same_signature(definition["parts"], arguments, substitutions)
                            if named and all(shape[0] for shape in named):
                                candidates.append((named, definition["line"]))
                        # Names from an implementation may explain an unnamed
                        # public formal only under the complete ordered type
                        # contract. Conflicting conditional definitions do not
                        # provide a unique positional name mapping.
                        if candidates and all(item[0] == candidates[0][0] for item in candidates):
                            named, line = candidates[0]
                            extra = {shape[0]: argument["c_name"]
                                     for shape, argument, original in zip(named, arguments, shapes)
                                     if not original[0]}
                            if all(name not in remap or remap[name] == target for name, target in extra.items()):
                                remap.update(extra)
                                named_definition = {"path": relative, "line": line, "sha256": digest,
                                                    "role": "verified_named_definition"}
                    extracted = {}
                    for begin, _, raw, role in declaration["comments"]:
                        documented = _documented_shapes(raw, record["symbol"], arguments)
                        if documented:
                            for shape, argument in zip(documented, arguments):
                                if shape[0] not in remap or remap[shape[0]] == argument["c_name"]:
                                    remap[shape[0]] = argument["c_name"]
                        lines = _clean_lines(raw, bisect_right(offsets, begin))
                        # DecNumber has a documented, consistently aligned
                        # operand contract under an exact "function -- ..."
                        # heading.  Elsewhere a wrapped prose line beginning
                        # "x is ..." may be a return condition or a fragment;
                        # accept that syntax only in a Parameters section.
                        structured = record["component"] == "base:decnumber" and any(
                            re.search(r"\b" + re.escape(declaration["symbol"]) + r"\s+--\s+", value)
                            for _, value in lines)
                        parsed = parse_argument_comment(lines, remap, structured_subjects=structured)
                        for name, meaning in parsed.items():
                            extracted.setdefault(remap[name], {**meaning, "role": role})
                    # A comment directly following one formal on the same line
                    # belongs to that formal (PDFio's I/O/- convention).
                    for index, (shape, part) in enumerate(zip(shapes, declaration["parts"])):
                        formal_start = declaration["opening"] + 1 + part[0]
                        formal_end = declaration["opening"] + 1 + part[1]
                        code_end = formal_start + len(masked[formal_start:formal_end].rstrip())
                        physical_end = text.find("\n", code_end)
                        if physical_end < 0:
                            physical_end = len(text)
                        first_inline = bisect_right(comment_starts, code_end - 1)
                        last_inline = bisect_right(comment_starts, physical_end)
                        for begin, finish, raw in comments[first_inline:last_inline]:
                            if re.sub(r"[,)]", "", text[code_end:begin]).strip():
                                continue
                            inline_segments, inline_end = [(bisect_right(offsets, begin), raw)], finish
                            next_comment = bisect_right(comment_starts, begin)
                            while next_comment < len(comments):
                                next_begin, next_end, next_raw = comments[next_comment]
                                if (next_begin >= declaration["end"] or masked[inline_end:next_begin].strip().strip(",").strip()
                                        or text[inline_end:next_begin].count("\n") > 1):
                                    break
                                next_clean = _space(" ".join(value for _, value in _clean_lines(next_raw, bisect_right(offsets, next_begin))))
                                if _commented_parameter_declaration(next_clean):
                                    break
                                inline_segments.append((bisect_right(offsets, next_begin), next_raw))
                                inline_end = next_end
                                next_comment += 1
                            clean_parts = []
                            for segment_line, segment in inline_segments:
                                part = _space(" ".join(value for _, value in _clean_lines(segment, segment_line)))
                                if not part.startswith("="):
                                    clean_parts.append(part)
                            clean = _space(" ".join(clean_parts))
                            inline = re.match(r"^(I/O|IN/OUT|IN|OUT|I|O)\s*[-:]\s*(.+)$", clean)
                            if begin >= declaration["end"]:
                                # After ')' an ordinary comment belongs to the
                                # function.  PDFio's explicitly labelled I/O
                                # convention is the narrow exception: the last
                                # formal occupies its own physical line.
                                start_code = formal_start + len(masked[formal_start:formal_end]) - len(masked[formal_start:formal_end].lstrip())
                                if not inline or bisect_right(offsets, start_code) <= declaration["line"]:
                                    continue
                            if inline:
                                name = arguments[index]["c_name"]
                                extracted.setdefault(name, {"description": inline[2], "line": bisect_right(offsets, begin),
                                                            "direction": {"I": "in", "O": "out", "I/O": "in,out", "IN": "in", "OUT": "out", "IN/OUT": "in,out"}[inline[1]],
                                                            "role": "inline_argument_documentation"})
                            elif len(clean) >= 5 and re.search(r"[A-Za-z]{3,}", clean) and not re.search(r"[@\\](?:param|return)\b", clean):
                                extracted.setdefault(arguments[index]["c_name"], {"description": clean, "line": bisect_right(offsets, begin),
                                                                                  "role": "inline_argument_documentation"})
                    for argument in arguments:
                        name = argument["c_name"]
                        found = extracted.get(name)
                        if argument.get("description") or not found:
                            continue
                        item = {"description": found["description"], "source": {"path": relative, "line": found["line"], "sha256": digest, "role": found["role"]}}
                        if declaration["symbol"] in alias_proofs:
                            item["related_sources"] = list(alias_proofs[declaration["symbol"]])
                        if named_definition:
                            item.setdefault("related_sources", []).append(named_definition)
                        if found.get("direction"):
                            item["direction"] = re.sub(r"\s+", "", found["direction"])
                        output.setdefault(record["id"], {}).setdefault(name, item)
                    body = declaration["body"]
                    if body is not None:
                        call = re.match(r"\s*(?:return\s+)?([A-Za-z_]\w*)\s*\(([^;{}]*)\)\s*;\s*}", masked[body + 1:body + 2200])
                        if call and call[1] != record["symbol"]:
                            actuals = [part[2] for part in _parameters(call[2])]
                            if actuals and all(actual in remap for actual in actuals):
                                forwarding.append((record, call[1], actuals, remap,
                                                   {"path": relative, "line": declaration["line"], "sha256": digest, "role": "verified_unchanged_forwarding"}))
    # Resolve finite chains of proven unchanged forwarding; no name-prefix or
    # type-only resemblance is used to link unrelated functions.
    verified_existing = set()
    for _ in range(4):
        additions = 0
        for record, callee, actuals, remap, source in forwarding:
            choices = [target for target in all_symbols.get((record["component"], callee), []) if len(target.get("arguments", [])) == len(actuals)]
            if len(choices) != 1:
                continue
            target = choices[0]
            caller_args = {argument["c_name"]: argument for argument in record["arguments"]}
            for actual, formal in zip(actuals, target["arguments"]):
                name = remap[actual]
                if caller_args[name].get("description") or name in output.get(record["id"], {}):
                    continue
                meaning = output.get(target["id"], {}).get(formal["c_name"])
                if not meaning and formal.get("description"):
                    doc_sources = [row for row in target.get("sources", []) if "documentation" in row.get("role", "")]
                    if not doc_sources:
                        continue
                    meaning = {"description": formal["description"], "source": {key: doc_sources[0][key] for key in ("path", "line", "sha256", "role")}}
                if not meaning:
                    continue
                for evidence in [meaning["source"], *meaning.get("related_sources", [])]:
                    key = (evidence["path"], evidence["sha256"])
                    if key in verified_existing:
                        continue
                    verified = _verified_source(project, project / evidence["path"], pinned, source_revision,
                                                evidence["role"], evidence["line"])
                    if verified["sha256"] != evidence["sha256"]:
                        raise ValueError(f"Stored argument documentation hash differs: {evidence['path']}")
                    verified_existing.add(key)
                item = {"description": meaning["description"], "source": source,
                        "related_sources": [meaning["source"], *meaning.get("related_sources", [])]}
                if meaning.get("direction"):
                    item["direction"] = meaning["direction"]
                output.setdefault(record["id"], {})[name] = item
                additions += 1
        if not additions:
            break
    _review_erfa_coordinate_group(project, rows, output, pinned, source_revision)
    return {eid: dict(sorted(values.items())) for eid, values in sorted(output.items())}


def _review_erfa_coordinate_group(project, records, output, pinned, revision):
    """Resolve a retained upstream row typo from its unchanged callee inputs.

    atco13.c labels the joint rc,dc row only "right ascension".  Its exact call
    passes both unchanged to eraAtciq, whose own row explicitly says RA,Dec.
    Keep that concrete evidence rather than copying the typo into dc's meaning.
    """
    indexed = {record["symbol"]: record for record in records if record["component"] == "science_extra:erfa"}
    caller, callee = indexed.get("eraAtco13"), indexed.get("eraAtciq")
    if not caller or not callee:
        return
    path = project / "third_party/lmx_c99_compact/vendor/erfa/src/atco13.c"
    text = path.read_text()
    call = re.search(r"eraAtciq\(rc,\s*dc,\s*pr,\s*pd,\s*px,\s*rv,", text)
    if not call or "rc,dc  double   ICRS right ascension at J2000.0" not in text:
        return
    proof = _verified_source(project, path, pinned, revision, "reviewed_unchanged_coordinate_arguments", 1 + text.count("\n", 0, call.start()))
    original_args = {argument["c_name"]: argument for argument in caller["arguments"]}
    for name in ("rc", "dc"):
        meaning = output.get(callee["id"], {}).get(name)
        if not meaning or original_args[name].get("description"):
            continue
        output.setdefault(caller["id"], {})[name] = {**meaning, "related_sources": [proof, *meaning.get("related_sources", [])]}


def apply_argument_documentation(records, documentation):
    """Apply missing meanings in place; leave existing authored prose intact."""
    for record in _rows(records):
        changed = False
        additions = documentation.get(record["id"], {})
        for argument in record.get("arguments", []):
            found = additions.get(argument.get("c_name"))
            if argument.get("description") or not found:
                continue
            argument["description"] = found["description"]
            if found.get("description_ru"):
                argument["description_ru"] = found["description_ru"]
            argument["meaning_sources"] = [found["source"], *found.get("related_sources", [])]
            argument["meaning_kind"] = found["source"]["role"]
            if found.get("direction"):
                argument["direction"] = found["direction"]
            changed = True
        if changed and record.get("documentation") == "declaration_only":
            record["documentation"] = "argument_documentation"
    return records


def coverage_report(records, documentation):
    counts, components, roles = Counter(), defaultdict(Counter), Counter()
    for record in _rows(records):
        counts["methods"] += 1
        component = components[record["component"]]
        component["methods"] += 1
        for argument in record.get("arguments", []):
            counts["arguments"] += 1
            component["arguments"] += 1
            found = documentation.get(record["id"], {}).get(argument["c_name"])
            kind = "existing" if argument.get("description") else "recovered" if found else "missing"
            counts[kind] += 1
            component[kind] += 1
            if kind == "recovered":
                roles[found["source"]["role"]] += 1
    return {"counts": dict(counts), "roles": dict(roles), "components": {key: dict(value) for key, value in sorted(components.items())}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--index", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--component", action="append")
    options = parser.parse_args()
    project = options.project_root.resolve()
    index = options.index or project / "docs/core_catalog/bindings/help/index.json.gz"
    data = json.loads(gzip.decompress(index.read_bytes()))
    records = data["entries"]
    if options.component:
        records = {key: value for key, value in records.items() if value["component"] in options.component}
    revision = json.loads((project / "docs/core_catalog/bindings/method_help_sources.json").read_text())["source_revision"]
    result = collect_argument_documentation(project, records, revision)
    options.output.parent.mkdir(parents=True, exist_ok=True)
    options.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    report = coverage_report(records, result)
    options.output.with_name(options.output.stem + "-coverage.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report["counts"], ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()

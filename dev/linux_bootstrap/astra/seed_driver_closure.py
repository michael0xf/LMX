"""Retain the transitive named-method closure of the bootstrap build entrypoints.

The historical checker is expensive on the whole development CLI. Recovery only
needs the maintained build recipes, not its document/replay/test CLI. Function
bodies that remain are byte-for-byte identical; all unit directives and source
tables remain. This is a conservative lexical closure, not a code optimizer:
every mention of another known method (including a C-door spelling) retains it.
"""
from __future__ import annotations

import hashlib
import re

from seed_spelling import tokens

ROOTS = ("bld_frontend", "bld_runtime", "bld_frontend_host",
         "bld_frontend_link", "bld_self", "bld_frontend_selected")


def select(text: str) -> tuple[str, dict]:
    stream = tokens(text)
    code = {t.start for t in stream if t.kind not in ("space", "comment", "string", "quoted_name")}
    lines = text.splitlines(keepends=True)
    offsets = []
    at = 0
    for line in lines:
        offsets.append(at)
        at += len(line)
    functions = {}
    for k, line in enumerate(lines):
        match = re.match(r"^(fn|sub): ([A-Za-z_][A-Za-z_0-9]*)\b", line)
        if offsets[k] in code and re.match(r"^(fn|sub):", line) and not match:
            raise ValueError("Unsupported bootstrap method name at line " + str(k + 1))
        if not match or offsets[k] not in code:
            continue
        name = match.group(2)
        if name in functions:
            raise ValueError("Duplicate machine method: " + name)
        end = offsets[k] + len(line)
        for j in range(k + 1, len(lines)):
            if offsets[j] in code:
                end = offsets[j]
                terminal = re.match(r"return(?:\s|:|$)", lines[j])
                if terminal:
                    balance = []
                    pairs = {")": "(", "]": "[", "}": "{"}
                    for token in tokens(lines[j]):
                        if token.kind != "punct":
                            continue
                        if token.text in ("(", "[", "{"):
                            balance.append(token.text)
                        elif token.text in pairs:
                            if not balance or balance.pop() != pairs[token.text]:
                                raise ValueError("Unbalanced terminal return in " + name)
                    if balance:
                        raise ValueError("Multiline terminal return needs explicit closure support: " + name)
                if re.match(r"end: " + re.escape(name) + r"\b", lines[j]) or terminal:
                    end += len(lines[j])
                break
            end = offsets[j] + len(lines[j])
        functions[name] = (offsets[k], end)
    if not set(ROOTS).issubset(functions):
        raise ValueError("A maintained bootstrap entry is absent")
    def references(fragment: str) -> set[str]:
        found = set()
        for token in tokens(fragment):
            if token.kind == "name":
                reference = token.text.removeprefix("c.")
            elif token.kind == "quoted_name":
                reference = token.text[1:-1]
            else:
                continue
            if reference in functions:
                found.add(reference)
        return found

    # Preserved root data/directives can also hold method references. They are
    # part of the closure, even if no selected method mentions that method.
    outside = []
    cursor = 0
    for first, last in functions.values():
        outside.append(text[cursor:first])
        cursor = last
    outside.append(text[cursor:])
    needed = set(ROOTS) | references("".join(outside))
    pending = list(needed)
    while pending:
        name = pending.pop()
        first, last = functions[name]
        for reference in references(text[first:last]):
            if reference in functions and reference not in needed:
                needed.add(reference)
                pending.append(reference)
    pieces = []
    at = 0
    removed = []
    for name, (first, last) in functions.items():
        if name in needed:
            continue
        pieces.extend([text[at:first], "\n" * text[first:last].count("\n")])
        removed.append({"name": name, "first_line": text.count("\n", 0, first) + 1,
                        "sha256": hashlib.sha256(text[first:last].encode()).hexdigest()})
        at = last
    pieces.append(text[at:])
    projected = "".join(pieces)
    if projected.count("\n") != text.count("\n"):
        raise ValueError("Closure projection changed line counts")
    return projected, {"scope": "maintained build methods with a standalone recovery entry",
                       "roots": list(ROOTS), "retained": sorted(needed), "removed": removed,
                       "input_sha256": hashlib.sha256(text.encode()).hexdigest(),
                       "output_sha256": hashlib.sha256(projected.encode()).hexdigest()}


ENTRY = r'''#include <stdio.h>
#include <string.h>
#include "l2src/lmxtool_methods.lm1.h"
int main(int argc, char **argv) {
    int result;
    if (argc == 7 && strcmp(argv[1], "build-frontend") == 0)
        result = bld_frontend(argv[2], argv[3], argv[4], argv[5], argv[6]);
    else if ((argc == 10 || argc == 11) && strcmp(argv[1], "build-frontend-part") == 0)
        result = bld_frontend_selected(argv[2], argv[3], argv[4], argv[5], argv[6],
                                       argv[7], argv[8], argv[9], argc == 11 ? argv[10] : NULL);
    else if (argc == 7 && strcmp(argv[1], "build-runtime") == 0)
        result = bld_runtime(argv[2], argv[3], argv[4], argv[5], argv[6]);
    else if (argc == 8 && strcmp(argv[1], "build-frontend-host") == 0)
        result = bld_frontend_host(argv[2], argv[3], argv[4], argv[5], argv[6], argv[7]);
    else if (argc == 8 && strcmp(argv[1], "build-frontend-link") == 0)
        result = bld_frontend_link(argv[2], argv[3], argv[4], argv[5], argv[6], argv[7]);
    else if (argc == 8 && strcmp(argv[1], "build-self") == 0)
        result = bld_self(argv[2], argv[3], argv[4], argv[5], argv[6], argv[7]);
    else {
        fputs("recovery-driver: build-frontend/build-runtime REPO STAGE BASE FE LABEL; "
              "build-frontend-host/build-frontend-link/build-self REPO STAGE BASE FE RUNTIME LABEL\n", stderr);
        return 2;
    }
    return result == 0 ? 0 : 1;
}
'''

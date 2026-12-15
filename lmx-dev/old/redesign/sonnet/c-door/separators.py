#!/usr/bin/env python3
"""Positional actuals are separated by a space, not by a semicolon (grammar 2.3; the author, 7 December).

    separators.py ROOT [--apply]      ROOT holds kernel/ and tests/

For every call `f(a; b; c)` of the kernel draft and its tests:
  - a call with a named actual keeps its semicolons: the semicolon closes the short form `x := 1`;
  - otherwise the semicolons become spaces, `f(a b c)`;
  - when an actual is an expression with an operator, or the space form would parse differently, the separators become
    commas, `f(a, 1 + 1, c)`, so that an operator cannot take the next actual.
Each new form is parsed again and must give the same actual list as the old one: the edit is refused otherwise.
"""
import os
import sys
from collections import Counter
from pathlib import Path

repo = Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4])
sys.path.insert(0, str(repo / "lmx-dev/bootstrap"))
sys.setrecursionlimit(100000)
from syntax import lex, parse_source, parse_expression, BootstrapError, _actuals, split_top_level

OPEN, CLOSE = "([{", ")]}"


def raw_spans(line, tokens):
    spans = []
    for token in tokens:
        start = token.column - 1
        if token.kind in ("string", "char"):
            k = start
            if line[k] in "LuU":
                k += 1
            quote = line[k]
            k += 1
            while k < len(line) and line[k] != quote:
                k += 2 if line[k] == "\\" else 1
            end = k + 1
        else:
            end = start + len(token.text)
        spans.append((start, end))
    return spans


def shape(expr):
    value = expr.value
    if isinstance(value, list):
        value = tuple(getattr(item, "text", item) for item in value)
    return (expr.kind, value, tuple(shape(a) for a in expr.args))


def calls_of(tokens, spans):
    """(open index, close index, [separator indexes at depth one]) of every call, outermost first."""
    result = []
    for i, token in enumerate(tokens):
        if token.text != "(" or i == 0:
            continue
        previous = tokens[i - 1]
        if previous.kind != "name" and previous.text not in (")", "]"):
            continue
        if spans[i - 1][1] != spans[i][0]:
            continue                      # a call's parenthesis is attached to its callee
        if previous.text in ("cast", "if", "while", "return", "else"):
            continue
        depth, separators, close = 0, [], None
        for k in range(i, len(tokens)):
            text = tokens[k].text
            if text in OPEN:
                depth += 1
            elif text in CLOSE:
                depth -= 1
                if depth == 0:
                    close = k
                    break
            elif depth == 1 and text in (";", ","):
                separators.append(k)
        if close is not None:
            result.append((i, close, separators))
    return result


def has_operator(expr):
    return expr.kind in ("binary", "conditional") or (expr.kind == "unary" and expr.value in ("+", "-", "!", "~"))


def main():
    tree = Path(sys.argv[1])
    apply = "--apply" in sys.argv
    files = sorted(list((tree / "kernel").glob("*.lm2")) + list((tree / "tests").glob("*.lm2")))
    stats = Counter()
    problems = []
    changed = {}
    for path in files:
        text = path.read_text(encoding="utf-8-sig")
        lines = text.split("\n")
        new_lines = list(lines)
        for index, line in enumerate(lines):
            if ";" not in line:
                continue
            try:
                tokens = lex(line, str(path))
            except Exception:
                continue
            if not tokens:
                continue
            spans = raw_spans(line, tokens)
            edits = []                               # (start, end, replacement) on the raw line
            for open_i, close_i, separators in calls_of(tokens, spans):
                semis = [k for k in separators if tokens[k].text == ";"]
                if not semis:
                    continue
                inner = tokens[open_i + 1:close_i]
                try:
                    old = _actuals(inner)
                except BootstrapError:
                    stats["unparsed call kept"] += 1
                    continue
                if any(item.kind == "named" for item in old):
                    stats["call with a named actual kept"] += 1
                    continue
                if len(old) < 2:
                    continue
                use_commas = any(has_operator(item) for item in old)
                chosen = None
                for mode in (("," if use_commas else " "), ","):
                    pieces = []
                    last = spans[open_i][1]
                    for k in separators:
                        if tokens[k].text != ";":
                            continue
                        pieces.append((spans[k][0], spans[k][1], mode if mode == "," else ""))
                    candidate = line[last:spans[close_i][0]]
                    # candidate text of the call interior with the separators replaced
                    interior = []
                    cursor = 0
                    for start, end, replacement in pieces:
                        interior.append(candidate[cursor:start - last])
                        interior.append(replacement)
                        cursor = end - last
                    interior.append(candidate[cursor:])
                    candidate_text = "".join(interior)
                    try:
                        new = _actuals(lex(candidate_text, "candidate"))
                    except BootstrapError:
                        continue
                    if [shape(a) for a in new] == [shape(a) for a in old]:
                        chosen = (mode, pieces)
                        break
                if chosen is None:
                    problems.append((path.name, index + 1, "no separator form keeps the call"))
                    continue
                stats["comma call" if chosen[0] == "," else "space call"] += 1
                edits.extend(chosen[1])
            if not edits:
                continue
            for start, end, replacement in sorted(edits, reverse=True):
                new_lines[index] = new_lines[index][:start] + replacement + new_lines[index][end:]
        if new_lines != lines:
            changed[path] = "\n".join(new_lines)
    print(dict(stats), "| files:", len(changed))
    for problem in problems[:40]:
        print("PROBLEM", problem)
    if apply:
        for path, text in changed.items():
            path.write_bytes(text.encode("utf-8"))
        print("written:", len(changed))


if __name__ == "__main__":
    main()

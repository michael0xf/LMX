#!/usr/bin/env python3
"""Check that a rename kept every name reference pointing at the same thing.

    check_equiv.py OLD_ROOT NEW_ROOT REPORT.json

For both trees and both target systems, every statement of every scope is paired with its statement in the renamed scope.
Every name chain of the old statement that the compiler's resolver resolves is compared with the chain at the same place of the
new statement: the new chain must resolve to the old target under the rename (group renamed, DATA/method name kept or
renamed by the plan). Chains the resolver does not resolve (C members, local record members behind a pointer) are compared
by their resolution failing in both trees.
"""
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

sys.setrecursionlimit(100000)
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "lmx-dev/bootstrap"))
from compiler import analyze
from model import Scope, Field, Signature, resolve, _top_index, SCALARS, CONTROL
from syntax import BootstrapError
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")


def tup(path):
    return tuple(path.split("\\"))


class Plan:
    def __init__(self, report):
        self.group_new = {tup(k): tup(v) for k, v in report["group_new"].items()}
        self.merged_into = {tup(k): tup(v) for k, v in report["merged_into"].items()}
        self.mname = {}
        for key, value in report["mname"].items():
            group, method = key.split("::")
            self.mname[(tup(group), method)] = value

    def rename(self, path):
        if path in self.group_new:
            return self.group_new[path]
        if len(path) >= 2 and path[:-1] in self.group_new:
            return self.group_new[path[:-1]] + (self.mname.get((path[:-1], path[-1]), path[-1]),)
        return path


def load(root):
    files = sorted(list((root / "kernel").glob("*.lm2")) + list((root / "tests").glob("*.lm2")))
    common = Path(os.path.commonpath([p.parent for p in files]))
    return [(p.relative_to(common).as_posix(), p.read_text(encoding="utf-8-sig")) for p in files]


def key_of(found):
    if isinstance(found, Scope):
        return ("S", found.path)
    if isinstance(found, Field):
        return ("F", found.scope.path, found.name)
    if isinstance(found, Signature):
        return ("G", found.scope.path, found.name)
    return ("?", repr(found))


def map_key(key, plan):
    if key[0] == "S":
        return ("S", plan.rename(key[1]))
    if key[0] in ("F", "G"):
        return (key[0], plan.rename(key[1]), key[2])
    return key


def chains_of(program, st, scope):
    tokens = st.tokens
    skip = set()
    if id(st) in program.fields_by_node:
        colon = _top_index(tokens, ":")
        if colon is not None and colon + 1 < len(tokens):
            skip.add(colon + 1)
    sep = _top_index(tokens, "::")
    if sep is not None:
        skip.update(range(0, sep + 1))
    for at, token_ in enumerate(tokens):
        if token_.text == "c.offsetof" and at + 1 < len(tokens) and tokens[at + 1].text == "(":
            depth, semicolon, close = 0, None, None
            for scan in range(at + 1, len(tokens)):
                text = tokens[scan].text
                if text in ("(", "["):
                    depth += 1
                elif text in (")", "]"):
                    depth -= 1
                    if depth == 0:
                        close = scan
                        break
                elif text == ";" and depth == 1 and semicolon is None:
                    semicolon = scan
            if semicolon is not None and close is not None:
                skip.update(range(semicolon + 1, close))
    out = []
    i, n = 0, len(tokens)
    while i < n:
        tok = tokens[i]
        if tok.kind != "name" or i in skip:
            i += 1
            continue
        prev = tokens[i - 1] if i > 0 else None
        chain = [i]
        j = i
        while j + 2 < n and tokens[j + 1].text == "\\" and tokens[j + 2].kind == "name" and \
                tokens[j + 1].line == tokens[j].line and tokens[j + 2].line == tokens[j].line:
            chain.append(j + 2)
            j += 2
        i = j + 1
        if prev is not None and prev.text in ("\\", ".") and prev.line == tok.line and prev.column + 1 == tok.column:
            continue
        if any(c in skip for c in chain):
            continue
        out.append(chain)
    return out


def make_hidden(program):
    """hidden_by_local(scope, name, token): a local declared earlier in an enclosing block of the method hides `name`."""
    cache = {}

    def last_line(statements):
        best = 0
        for stmt in statements:
            best = max(best, stmt.line, last_line(stmt.children))
        return best

    def decls(scope):
        key = id(scope)
        if key in cache:
            return cache[key]
        out = []

        def gather(statements):
            region_end = last_line(statements)
            for stmt in statements:
                if id(stmt) in program.by_node:
                    continue
                item = program.fields_by_node.get(id(stmt))
                name = None
                if item is not None:
                    name = item.name
                else:
                    toks = stmt.tokens
                    colon = _top_index(toks, ":")
                    if colon is not None and colon >= 1 and toks[0].text not in CONTROL and colon + 1 < len(toks) \
                            and toks[colon + 1].kind == "name":
                        name = toks[colon + 1].text
                if name is not None:
                    out.append((name, stmt.line, stmt.column, region_end))
                gather(stmt.children)

        gather(scope.statements)
        cache[key] = out
        return out

    def hidden(scope, name, token):
        for decl_name, line, column, end in decls(scope):
            if decl_name == name and (line, column) < (token.line, token.column) and token.line <= end:
                return True
        return False

    return hidden


def resolve_chain(program, scope, tokens, chain, hidden):
    first = tokens[chain[0]]
    if len(chain) == 1 and first.text in SCALARS:
        return ("T", first.text)
    if hidden(scope, first.text, first):
        return ("L", first.text)
    spelling = "\\".join(tokens[c].text for c in chain)
    for attempt in ([tokens[chain[0]]] if scope.is_method else []) + [None]:
        try:
            return key_of(resolve(scope, spelling, program, token=attempt))
        except (BootstrapError, KeyError, ValueError, AttributeError):
            continue
    return None


def collect(program):
    """scope path -> list of statements, each the list of (spelling, resolved key or None) per chain."""
    result = defaultdict(list)
    hidden = make_hidden(program)

    def visit(statements, scope):
        for st in statements:
            own = program.by_node.get(id(st))
            if own is not None:
                visit(st.children, own)
                continue
            if scope is not None and st.tokens:
                row = []
                for chain in chains_of(program, st, scope):
                    spelling = "\\".join(st.tokens[c].text for c in chain)
                    row.append((spelling, resolve_chain(program, scope, st.tokens, chain, hidden), st.tokens[chain[0]].line))
                result[scope.path].append((st.line, row))
            if st.children:
                visit(st.children, scope)

    for source, statements in program.source_statements.items():
        visit(statements, None)
    return result


def main():
    old_root, new_root, report_path = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    plan = Plan(json.loads(report_path.read_text(encoding="utf-8")))
    old_sources, new_sources = load(old_root), load(new_root)
    problems = []
    compared = 0
    for target in ("linux", "win"):
        old = analyze(old_sources, abi=ABI, entry="DraftAcceptance\\run", target_os=target)
        new = analyze(new_sources, abi=ABI, entry="DraftAcceptance\\run", target_os=target)
        old_rows, new_rows = collect(old), collect(new)
        old_paths = {s.path for s in old.scopes}
        for path, statements in old_rows.items():
            if path in plan.merged_into:
                continue                      # the DATA lines of a merged group are removed with its header
            q = plan.rename(path)
            other = new_rows.get(q)
            if other is None:
                problems.append((target, "\\".join(path), "no statements in the renamed scope " + "\\".join(q)))
                continue
            if len(other) != len(statements):
                problems.append((target, "\\".join(path), f"statement count {len(statements)} -> {len(other)}"))
                continue
            for (line_o, row_o), (line_n, row_n) in zip(statements, other):
                if len(row_o) != len(row_n):
                    problems.append((target, "\\".join(path), f"chains at old line {line_o}: {len(row_o)} -> {len(row_n)}"))
                    continue
                for (sp_o, key_o, ln_o), (sp_n, key_n, ln_n) in zip(row_o, row_n):
                    compared += 1
                    if key_o is None:
                        if key_n is not None:
                            problems.append((target, "\\".join(path), f"old line {line_o}: {sp_o} did not resolve but {sp_n} resolves to {key_n}"))
                        continue
                    if key_n is None:
                        problems.append((target, "\\".join(path), f"old line {line_o}: {sp_o} -> {key_o} but {sp_n} does not resolve"))
                        continue
                    if key_o[0] in ('T', 'L'):
                        if key_o != key_n:
                            problems.append((target, "\\".join(path), f"old line {line_o}: {sp_o} -> {key_o}; new {sp_n} -> {key_n}"))
                        continue
                    if map_key(key_o, plan) != key_n:
                        problems.append((target, "\\".join(path), f"old line {line_o}: {sp_o} -> {key_o}; new {sp_n} -> {key_n}; expected {map_key(key_o, plan)}"))
    print("chains compared:", compared, "| problems:", len(problems))
    for p in problems[:60]:
        print("  ", p)


if __name__ == "__main__":
    main()

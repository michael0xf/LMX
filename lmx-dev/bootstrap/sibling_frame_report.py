"""Opt-in structural review of calls that used to share a DATA frame.

This is a candidate list, not a language refusal or an execution trace. It
uses the model's existing source identities and resolved calls; dynamic and
unresolved calls are reported separately. No source method is executed.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import islice
import json
from pathlib import Path

from compiler import ensure_typed
from model import Field, Scope, Type, analyze, pointer_signature, resolve
from numeric import NumericABI
from semantic import ASSIGNMENTS
from syntax import BootstrapError, bare


def location(token):
    return {"file": token.source, "line": token.line, "column": token.column}


def path(scope):
    return "\\".join(scope.path)


def inside(scope, owner):
    while scope is not None:
        if scope is owner:
            return True
        scope = scope.parent
    return False


class Report:
    def __init__(self, program, entry):
        self.program = program
        self.entry = entry
        self.names = defaultdict(set)
        for token, _, target in program.resolutions:
            if isinstance(target, Field):
                self.names[(token.source, token.line, token.column)].add(target)
        self.events = {}
        self.calls = defaultdict(set)
        self.writes = defaultdict(list)
        self.unknown = []
        self.opaque_doors = []

    def field(self, expression):
        node = bare(expression)
        # Paths into graph records, pointer dereferences and indexed writes
        # are not writes to an unqualified frame field.
        if node.kind != "name" or node.token is None:
            return None
        token = node.token
        fields = self.names.get((token.source, token.line, token.column), ())
        return next(iter(fields)) if len(fields) == 1 else None

    def callable_argument(self, node):
        """Known LMX callable/reference or native callback packet supplied to a door."""
        found = self.program.results.get(id(node))
        result = found[1] if found is not None and found[0] is node else None
        if result is not None:
            if result.scope is not None and result.scope.is_method:
                return True
            typ = result.type
            if typ is not None and pointer_signature(typ) is not None:
                return True
            while typ is not None and typ.kind == "pointer" and isinstance(typ.target, Type):
                typ = typ.target
            if typ is not None and typ.kind == "c" and typ.name == "LmxCallback":
                return True
            if result.callee is not None and result.callee.kind == "door" and result.callee.name in {"sys\\c\\callback", "sys.c\\callback"}:
                return True
        # A cast or parenthesis can hide a callable's original TYPE. Do not
        # descend into calls: their inputs are not their returned value.
        if node.kind in {"group", "cast"} and len(node.args) == 1:
            return self.callable_argument(node.args[0])
        return False

    def opaque_argument(self, node):
        """A bare @ value whose original callable provenance is not known here."""
        if self.callable_argument(node):
            return False
        found = self.program.results.get(id(node))
        result = found[1] if found is not None and found[0] is node else None
        typ = result.type if result is not None else None
        return (typ is not None and typ.kind == "pointer" and isinstance(typ.target, Type)
                and typ.target.kind == "void")

    def expression(self, node, method, events, loops, mode="read"):
        if node is None:
            return
        if node.kind == "binary" and node.value in ASSIGNMENTS:
            if node.value != ":=":
                self.expression(node.args[0], method, events, loops)
            self.expression(node.args[1], method, events, loops)
            self.expression(node.args[0], method, events, loops, "write")
            return
        if node.kind == "call":
            found = self.program.results.get(id(node))
            result = found[1] if found is not None and found[0] is node else None
            callee = result.callee if result is not None else None
            # Written actuals execute before the call. A named actual selects
            # the receiving place, not an assignment to a caller frame.
            if (result is not None and callee is not None and callee.kind in {"method", "reference"}
                    and result.actuals is not None):
                receiving = set(callee.places()) if callee is not None and callee.kind in {"method", "reference"} else set()
                for _, actual, _ in result.actuals:
                    if (actual.kind == "binary" and actual.value == ":="
                            and self.field(actual.args[0]) in receiving):
                        self.expression(actual.args[1], method, events, loops)
                    else:
                        self.expression(actual, method, events, loops)
            else:
                for actual in node.args[1:]:
                    self.expression(actual, method, events, loops)
            if result is not None and result.refusal is not None:
                if node.token is not None:
                    self.unknown.append({"method": path(method), "site": location(node.token),
                                         "reason": "call analysis refused"})
            elif callee is not None and callee.kind == "method" and callee.scope is not None:
                events.append(("call", callee.scope, node.token, loops))
                self.calls[method].add(callee.scope)
            elif callee is not None and callee.kind == "door" and node.token is not None:
                opaque = [arg for arg in node.args[1:] if self.opaque_argument(arg)]
                if opaque:
                    self.opaque_doors.append({"method": path(method), "site": location(node.token),
                                              "arguments": [location(arg.token) for arg in opaque if arg.token is not None]})
                if any(self.callable_argument(arg) for arg in node.args[1:]):
                    self.unknown.append({"method": path(method), "site": location(node.token),
                                         "reason": "door receives callable"})
            elif callee is None or callee.kind == "reference":
                if node.token is not None:
                    self.unknown.append({"method": path(method), "site": location(node.token),
                                         "reason": "unresolved" if callee is None else "reference"})
            return
        field = self.field(node)
        if field is not None and node.token is not None:
            events.append((mode, field, node.token, loops))
            if mode == "write":
                self.writes[method].append((field, node.token))
            return
        # Do not treat the base of a qualified or dereferenced write as a
        # write to that frame field; it may still be read to reach the place.
        for arg in node.args:
            self.expression(arg, method, events, loops)

    def block(self, method, statements, events, loops=()):
        for statement in statements:
            if not statement.tokens or id(statement) in self.program.semantic_closers:
                continue
            head = statement.tokens[0].text
            current = loops + ((statement.source, statement.line, statement.column),) if head == "while" else loops
            try:
                steps = self.program.code_steps(statement)
                if steps:
                    for kind, _, expression in steps:
                        self.expression(expression, method, events, current)
                elif head not in {"break", "continue", "else"}:
                    self.expression(self.program.statement_expression(statement), method, events, current)
            except BootstrapError:
                self.unknown.append({"method": path(method), "site": location(statement.tokens[0]),
                                     "reason": "statement analysis unavailable"})
            self.block(method, statement.children, events, current)

    def build(self):
        for method in self.program.methods:
            events = []
            self.block(method, method.statements, events)
            self.events[method] = events

    def subtree_writes(self, target, owner):
        result, seen, pending = {}, set(), [target]
        while pending:
            method = pending.pop()
            if method in seen:
                continue
            seen.add(method)
            for field, token in self.writes.get(method, ()):
                if field.scope is owner:
                    result.setdefault(field, token)
            pending.extend(sorted(self.calls.get(method, ()), key=lambda scope: scope.path, reverse=True))
        return result

    def expanded(self, method, owner, stack=(), inherited_loops=()):
        # Helpers inside the owner keep its current activation. A direct
        # method of the owner creates another activation and is a call event.
        if method in stack:
            self.unknown.append({"method": path(method), "site": location(method.node.tokens[0]),
                                 "reason": "recursive helper context; candidates incomplete"})
            return
        for kind, value, token, loops in self.events.get(method, ()):
            combined = inherited_loops + loops
            yield kind, value, token, combined
            if kind == "call" and value.parent is not owner and inside(value.parent, owner):
                yield from self.expanded(value, owner, (*stack, method), combined)

    def run(self):
        self.build()
        candidates, cache, seen = [], {}, set()
        for method in self.program.methods:
            owner = method.parent
            if owner is None:
                continue
            # A program can call shared helpers along exponentially many
            # static paths. Report a bounded partial context explicitly.
            limit = 50000
            events = list(islice(self.expanded(method, owner), limit + 1))
            if len(events) > limit:
                events.pop()
                self.unknown.append({"method": path(method), "site": location(method.node.tokens[0]),
                                     "reason": "activation context event limit; candidates incomplete"})
            reads = defaultdict(list)
            for read_index, (read_kind, field, read_token, read_loops) in enumerate(events):
                if read_kind == "read" and read_token is not None:
                    reads[field].append((read_index, read_token, read_loops))
            for index, (kind, target, call_token, call_loops) in enumerate(events):
                if kind != "call" or target.parent is not owner or call_token is None:
                    continue
                key = (target, owner)
                if key not in cache:
                    cache[key] = self.subtree_writes(target, owner)
                writes = cache[key]
                if not writes:
                    continue
                for field, write_token in writes.items():
                    for read_index, read_token, read_loops in reads.get(field, ()):
                        if read_index <= index and not set(call_loops).intersection(read_loops):
                            continue
                        key = (method, target, field, call_token, write_token, read_token)
                        if key in seen:
                            continue
                        seen.add(key)
                        candidates.append({"caller": path(method), "sibling": path(target), "field": field.name,
                                           "owner": path(owner), "call": location(call_token),
                                           "write": location(write_token), "read": location(read_token)})
        counts = defaultdict(int)
        for candidate in candidates:
            counts[candidate["call"]["file"]] += 1
        return {"format": "lmx-sibling-frame-candidates-1", "entry": path(self.entry),
                "scope": "resolved calls only; candidates are structural, not execution proof; bare @ door argument provenance is not traced",
                "countsByCallFile": dict(sorted(counts.items())),
                "opaqueDoorCalls": {"count": len(self.opaque_doors), "sites": self.opaque_doors},
                "candidates": candidates, "unresolved": self.unknown}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--entry", required=True)
    parser.add_argument("--data-model", required=True, choices=("lp64", "llp64", "ilp32"))
    parser.add_argument("--target-os", required=True, choices=("win", "linux"))
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    from bootstrap import input_files, read_source_files
    files = input_files(args.inputs)
    if args.output.resolve() in files:
        parser.error("output must not replace an input")
    import os
    common = Path(os.path.commonpath([item.parent for item in files]))
    sources, hashes = read_source_files([(item.relative_to(common).as_posix(), item) for item in files])
    program = analyze(sources, abi=NumericABI.for_model(args.data_model), entry=args.entry,
                      target_os=args.target_os, source_raw_hashes=hashes)
    ensure_typed(program)
    entries = []
    for root in program.roots:
        try:
            found = resolve(root, args.entry, program)
        except (BootstrapError, KeyError, ValueError):
            continue
        if isinstance(found, Scope) and found.is_method and found not in entries:
            entries.append(found)
    if len(entries) != 1:
        parser.error("entry is not a unique supported method")
    result = Report(program, entries[0]).run()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

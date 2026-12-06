"""Conservative initialization analysis of the selected bootstrap entry closure.

This pass propagates presence and reference identity, never numerical values.
It executes no source methods or C calls. Branches meet, loops retain their
zero-iteration path, and a recursive edge contributes no unproved writes.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
import json
import os
import time

from model import Field, Program, Scope, Signature, Type, FOREIGN_MEMBERS, method_parameters, parse_type, resolve
from syntax import BootstrapError, Expr, Statement, parse_expression


@dataclass(frozen=True)
class Place:
    space: str
    field: Field
    activation: int = 0
    parent: Place | None = None
    _hash: int = field(init=False, repr=False, compare=False)

    def __post_init__(self):
        object.__setattr__(self, "_hash", hash((self.space, self.field, self.activation, self.parent)))

    def __hash__(self):
        return self._hash


@dataclass(frozen=True)
class Value:
    target: Scope | Place | None = None
    type: Type | None = None


@dataclass(frozen=True)
class Cell:
    ready: bool = False
    pending: Expr | None = None
    origin: Scope | None = None
    value: Value = field(default_factory=Value)
    bindings: dict[Scope, tuple[str, int]] | None = None


@dataclass
class State:
    active: dict[Scope, int] = field(default_factory=dict)
    cells: dict[Place, Cell] = field(default_factory=dict)

    def fork(self) -> State:
        return State(dict(self.active), dict(self.cells))


@dataclass
class Context:
    scope: Scope
    invocation: int = 0
    blocks: list[dict[str, Place]] = field(default_factory=list)
    bindings: dict[Scope, tuple[str, int]] = field(default_factory=dict)

    def nested(self) -> Context:
        return Context(self.scope, self.invocation, [*self.blocks, {}], self.bindings)


@dataclass
class Exit:
    kind: str
    state: State
    value: Value = field(default_factory=Value)


def _unwrap(expr: Expr) -> Expr:
    while expr.kind == "group" and len(expr.args) == 1:
        expr = expr.args[0]
    return expr


def _path(expr: Expr) -> str | None:
    expr = _unwrap(expr)
    if expr.kind == "name":
        return str(expr.value)
    if expr.kind == "path" and expr.token is not None and expr.token.text == "\\":
        head = _path(expr.args[0])
        return head + "\\" + str(expr.value) if head is not None else None
    return None


def _c_name(expr: Expr) -> str | None:
    expr = _unwrap(expr)
    if expr.kind == "name" and str(expr.value).startswith("c."):
        return str(expr.value)[2:]
    return None


def _scalar_literal(expr: Expr | None) -> bool:
    if expr is None:
        return False
    expr = _unwrap(expr)
    return expr.kind in {"number", "char", "string"} or (
        expr.kind == "unary" and expr.value in {"+", "-", "!", "~"}
        and _scalar_literal(expr.args[0])
    )


def _record(type_: Type | None) -> Scope | None:
    while type_ is not None and type_.kind == "pointer" and isinstance(type_.target, Type):
        type_ = type_.target
    return type_.target if type_ is not None and type_.kind == "record" and isinstance(type_.target, Scope) else None


class _Analysis:
    def __init__(self, program: Program, diagnostics: bool = False):
        self.program = program
        self.serial = 0
        self.calls: list[tuple] = []
        self.contexts: list[Context] = []
        self.initializing: set[Place] = set()
        self.parsed_expressions: dict[tuple[int, ...], Expr] = {}
        self.leaf_inputs: dict[Scope, set[Field] | None] = {}
        self.leaf_owners: dict[Scope, set[Scope]] = {}
        self.leaf_summaries: dict[Scope, Value] = {}
        self.callback_complete: set[tuple[Scope, Type | None]] = set()
        self.callback_pending: set[tuple[Scope, Type | None]] = set()
        self.diagnostics = diagnostics
        self.call_count = self.leaf_cache_hits = self.callback_hits = 0
        self.max_cells = self.max_depth = 0
        self.started = time.monotonic() if diagnostics else 0.0
        self.next_progress = self.started

    def report_progress(self, target: Scope, state: State, status="running") -> None:
        now = time.monotonic()
        record = {"event": "lmx-bootstrap-flow", "status": status,
                  "elapsedSeconds": round(now-self.started, 3), "calls": self.call_count,
                  "nativeLeafCacheHits": self.leaf_cache_hits, "callbackHits": self.callback_hits,
                  "callbackComplete": len(self.callback_complete), "callbackPending": len(self.callback_pending),
                  "maxCells": self.max_cells, "maxDepth": self.max_depth,
                  "cells": len(state.cells), "depth": len(self.calls),
                  "resolutionFacts": len(self.program.resolutions), "path": "\\".join(target.path),
                  "sourceStack": ["\\".join(context.scope.path) for context in self.contexts],
                  "pendingCallbackPaths": sorted("\\".join(item.path) for item, _ in self.callback_pending)}
        # The worker captures ordinary stderr to locate a semantic refusal.
        # Diagnostics deliberately use fd2 without entering that message buffer.
        os.write(2, (json.dumps(record, sort_keys=True)+"\n").encode("utf-8"))
        self.next_progress = now+30.0

    def check_callback(self, target: Scope, argument: Value, actual: Expr) -> None:
        """Check an isolated entry once for its exact empty input state.

        The explicit actual is read by the caller before this operation. Each
        entry receives only its TYPE, with no tracked alias or active DATA.
        Its call stack is private too: an ordinary caller's recursive proof
        cannot stand in for checking the fresh callback activation. Recursive
        callback edges revisit the same entry contract and promise no writes
        to the creator's analyzer state.
        """
        key = (target, argument.type)
        if key in self.callback_complete or key in self.callback_pending:
            if self.diagnostics:
                self.callback_hits += 1
            return
        self.callback_pending.add(key)
        previous = self.calls, self.contexts, self.initializing
        self.calls, self.contexts, self.initializing = [], [], set()
        try:
            self.call(target, [actual], None, Context(target), State(),
                      supplied=[Value(type=argument.type)])
            self.callback_complete.add(key)
        finally:
            self.calls, self.contexts, self.initializing = previous
            self.callback_pending.remove(key)

    def parsed_expression(self, tokens) -> Expr:
        key = tuple(map(id, tokens))
        expression = self.parsed_expressions.get(key)
        if expression is None:
            expression = parse_expression(tokens)
            self.parsed_expressions[key] = expression
        return expression

    def native_leaf_inputs(self, target: Scope) -> set[Field] | None:
        """Prove native helper trees with initialized, unaliased inputs.

        This is a cache eligibility proof over the existing expression tree,
        not a source evaluator. Direct acyclic calls must supply every formal;
        their free lexical reads remain inputs of this proof. Nested receiving
        DATA must be private at the actual invocation. There are no DATA writes
        or tracked addresses, and C storage stays opaque under the normal flow
        contract. Every body is fully checked before its result can be reused.
        """
        if target in self.leaf_inputs:
            return self.leaf_inputs[target]
        self.leaf_inputs[target] = None
        def native(typ):
            return (typ is None or typ.kind in {"void", "scalar", "c"}
                    or typ.kind == "pointer" and (typ.target is None or native(typ.target)))
        if (not native(target.parent.result if target.parent else None)
                or any(not native(item.type) for item in method_parameters(target))):
            return None
        statements = []
        def collect(items):
            for stmt in items:
                if id(stmt) not in self.program.semantic_closers:
                    statements.append(stmt)
                    collect(stmt.children)
        collect(target.statements)
        locals_ = [self.program.fields_by_node[id(stmt)] for stmt in statements
                   if id(stmt) in self.program.fields_by_node]
        local_names = {item.name for item in locals_}
        if len(local_names) != len(locals_) or any(not native(item.type) for item in locals_):
            return None
        ancestor = target.parent
        while ancestor is not None:
            if local_names.intersection(ancestor.fields):
                return None
            ancestor = ancestor.parent
        inputs = set()
        owners = set()
        def expression(expr):
            if expr is None:
                return True
            if expr.kind == "name":
                name = str(expr.value)
                if name.startswith("c.") or name in local_names:
                    return True
                try:
                    item = resolve(target, name, self.program, token=expr.token)
                except BootstrapError:
                    return False
                if not isinstance(item, Field) or not native(item.type):
                    return False
                inputs.add(item)
                return True
            if expr.kind == "call":
                name = _c_name(expr.args[0])
                if name is not None:
                    if name in {"sizeof", "offsetof"}:
                        return True
                    return all(expression(actual.args[0] if actual.kind == "named" else actual)
                               for actual in expr.args[1:])
                path = _path(expr.args[0])
                if path is None or path.split("\\", 1)[0] in local_names:
                    return False
                try:
                    callee = resolve(target, path, self.program, token=expr.args[0].token)
                    if not isinstance(callee, Scope) or not callee.is_method:
                        return False
                    nested_inputs = self.native_leaf_inputs(callee)
                    if nested_inputs is None:
                        return False
                    mapping = self.actual_mapping(callee, expr.args[1:], None)
                except BootstrapError:
                    return False
                parameters = set(method_parameters(callee))
                if {item for item, _ in mapping} != parameters:
                    return False
                # Actual expressions and local initializers can themselves
                # contain calls. Collect their inputs and owners as well.
                if not all(expression(actual) for _, actual in mapping):
                    return False
                inputs.update(nested_inputs - parameters)
                if callee.parent is not None:
                    owners.add(callee.parent)
                owners.update(self.leaf_owners[callee])
                return True
            if expr.kind == "cast" and not native(parse_type(expr.value, target, self.program)):
                return False
            if expr.kind == "unary" and expr.value == "@":
                # A native field address is opaque. An address of an LMX
                # scalar/local would transport a tracked alias and is excluded.
                return expr.args[0].kind == "path" and expression(expr.args[0])
            modifying = (expr.kind == "binary" and expr.value in {
                ":=", "+=", "-=", "*=", "/=", "%=", "&=", "|=", "^=", "<<=", ">>="}
                or expr.kind in {"unary", "postfix"} and expr.value in {"++", "--"})
            if modifying:
                destination = _unwrap(expr.args[0])
                if destination.kind == "name" and destination.value not in local_names:
                    return False
            return all(expression(arg) for arg in expr.args)
        for stmt in statements:
            tokens = stmt.tokens
            name = tokens[0].text
            item = self.program.fields_by_node.get(id(stmt))
            if item is not None:
                expr = item.init
            elif name in {"if", "while", "return"}:
                expr = self.parsed_expression(tokens[2:]) if len(tokens) > 2 else None
            elif name in {"else", "break", "continue"}:
                continue
            else:
                expr = self.program.code_calls.get(id(stmt)) or self.parsed_expression(tokens)
            if not expression(expr):
                return None
        self.leaf_inputs[target] = inputs
        self.leaf_owners[target] = owners
        return inputs

    def leaf_ready(self, inputs: set[Field], context: Context, state: State,
                   created: set[Place]) -> bool:
        for item in inputs:
            binding = context.bindings.get(item.scope)
            if binding is None:
                return False
            space, activation = binding
            place = Place(space, item, activation)
            if place not in state.cells:
                created.add(place)
            cell = self.cell(place, state)
            if not cell.ready or cell.value.target is not None:
                return False
        return True

    def fresh(self) -> int:
        self.serial += 1
        return self.serial

    def context(self, scope: Scope, state: State) -> Context:
        bindings: dict[Scope, tuple[str, int]] = {}
        owner = scope.parent if scope.is_method else scope
        while owner is not None:
            bindings[owner] = ("data", state.active[owner]) if owner in state.active else ("fallback", self.fresh())
            owner = owner.parent
        return Context(scope, self.fresh(), [{}] if scope.is_method else [], bindings)

    def call_state(self, target: Scope, state: State) -> tuple:
        """Memoize presence/alias states, not recursive invocation numbers."""
        def place_shape(place: Place) -> tuple:
            return (place.space, id(place.field), place_shape(place.parent) if place.parent else ())

        def value_shape(value: Value) -> tuple:
            if isinstance(value.target, Scope):
                return ("method", id(value.target))
            if isinstance(value.target, Place):
                pointed = state.cells.get(value.target)
                return ("place", place_shape(value.target),
                        pointed.ready if pointed is not None else None,
                        pointed.pending is not None if pointed is not None else None)
            return ()

        cells = set()
        for place, cell in state.cells.items():
            if place.space in {"local", "fallback"}:
                continue
            if place.space == "data" and state.active.get(place.field.scope) != place.activation:
                continue
            cells.add((place_shape(place), cell.ready, cell.pending is not None, value_shape(cell.value)))
        return (target, frozenset(cells))

    def graph_place(self, item: Field) -> Place:
        return Place("graph", item)

    def retire(self, state: State, returned: Value) -> None:
        """Drop facts for unreachable completed activations, retaining aliases.

        These are analyzer facts, not runtime objects. Keeping dead call locals
        made every later branch copy the entire call history. Active DATA,
        lexical fallback bindings, source graph places and explicit pointers
        remain roots; a pointer result is retained until its caller receives it.
        """
        invocations = {context.invocation for context in self.contexts}
        bindings = {(owner, space, activation) for context in self.contexts
                    for owner, (space, activation) in context.bindings.items()}
        bound = None
        roots = [place for place in state.cells if place.space == "graph"
                 or place.space == "data" and state.active.get(place.field.scope) == place.activation
                 or place.space == "local" and place.activation in invocations
                 or (place.field.scope, place.space, place.activation) in bindings]
        if isinstance(returned.target, Place):
            roots.append(returned.target)
        live = set()
        while roots:
            place = roots.pop()
            if place in live:
                continue
            live.add(place)
            if place.parent is not None:
                roots.append(place.parent)
            cell = state.cells.get(place)
            if cell is None:
                continue
            if isinstance(cell.value.target, Place):
                roots.append(cell.value.target)
            for owner, (space, activation) in (cell.bindings or {}).items():
                if bound is None:
                    bound = {}
                    for candidate in state.cells:
                        bound.setdefault((candidate.field.scope, candidate.space, candidate.activation), []).append(candidate)
                roots.extend(bound.get((owner, space, activation), ()))
        state.cells = {place: cell for place, cell in state.cells.items() if place in live}

    def cell(self, place: Place, state: State) -> Cell:
        if place in state.cells:
            return state.cells[place]
        item = place.field
        graph = place.space in {"graph", "member"}
        source = state.cells.get(self.graph_place(item)) if place.space in {"data", "fallback"} else None
        if source is not None and source.ready and item.type.kind in {"scalar", "pointer"}:
            # A new activation sees a terminal source value as it exists now.
            # The early return above preserves an already-active DATA place.
            cell = Cell(True, value=Value(source.value.target, item.type))
        elif item.type.kind in {"array", "record"}:
            # An Array place owns its descriptor; an Array actual copies into
            # it. An explicit pointer to Array separately transports an alias.
            target = (self.graph_place(item) if item.type.kind == "record"
                      and place.space in {"data", "fallback"} else place)
            cell = Cell(True, value=Value(target, item.type))
        elif _scalar_literal(item.init):
            cell = Cell(True, value=Value(type=item.type))
        elif item.init is not None and not graph:
            cell = Cell(False, item.init, item.scope, Value(type=item.type))
        elif item.init is not None and item.type.kind == "pointer":
            # An address initializer can be resolved without evaluating code.
            candidate = _unwrap(item.init)
            if candidate.kind == "unary" and candidate.value == "@":
                candidate = candidate.args[0]
            path = _path(candidate)
            if path is not None:
                target = resolve(item.scope, path, self.program)
                if isinstance(target, Scope):
                    cell = Cell(True, value=Value(target, item.type))
                else:
                    # A place address needs its execution binding. The source
                    # retains that computation rather than a ready pointer.
                    cell = Cell()
            else:
                cell = Cell()
        else:
            cell = Cell()
        state.cells[place] = cell
        return cell

    def read(self, place: Place, context: Context, state: State, expr: Expr) -> Value:
        cell = self.cell(place, state)
        if not cell.ready and cell.pending is not None:
            if place in self.initializing:
                raise BootstrapError("cyclic demanded initializer in the bootstrap closure", expr.token)
            self.initializing.add(place)
            try:
                origin = Context(cell.origin or context.scope, bindings=cell.bindings or context.bindings)
                value = self.expression(cell.pending, origin, state)
            finally:
                self.initializing.remove(place)
            cell = Cell(True, origin=cell.origin, value=Value(value.target, place.field.type))
            state.cells[place] = cell
        if not cell.ready:
            raise BootstrapError(f"read of uninitialized place {place.field.name!r}", expr.token)
        return cell.value

    def bare(self, name: str, context: Context, state: State, expr: Expr) -> Scope | Signature | Place:
        for block in reversed(context.blocks):
            if name in block:
                return block[name]
        if name == "node":
            return context.scope.parent if context.scope.is_method and context.scope.parent else context.scope
        item = resolve(context.scope, name, self.program, token=expr.token)
        if not isinstance(item, Field):
            return item
        if item.scope.is_method:
            # The complete source is visible to name analysis, but a CODE local
            # is a place only after its declaration has been reached.
            raise BootstrapError(f"local {name!r} is read before its declaration", item.node.tokens[0])
        if item.scope not in context.bindings:
            raise BootstrapError(f"no lexical binding context for {name!r}", expr.token)
        space, activation = context.bindings[item.scope]
        place = Place(space, item, activation)
        cell = self.cell(place, state)
        if cell.pending is not None and cell.bindings is None:
            state.cells[place] = replace(cell, bindings=context.bindings)
        return place

    def location(self, expr: Expr, context: Context, state: State) -> Scope | Signature | Place | None:
        expr = _unwrap(expr)
        if expr.kind == "name":
            if _c_name(expr) is not None:
                return None
            return self.bare(str(expr.value), context, state, expr)
        if expr.kind == "path" and expr.token is not None and expr.token.text == ".":
            # Described native C fields are foreign storage, not LMX DATA places.
            # The backend checks their types and names. Read the base here so an
            # uninitialized pointer cannot acquire a value through field access.
            self.expression(expr.args[0], context, state)
            return None
        if expr.kind == "path" and expr.token is not None and expr.token.text == "\\":
            base = self.location(expr.args[0], context, state)
            if isinstance(base, Scope):
                member = base.fields.get(str(expr.value)) or base.children.get(str(expr.value)) or base.signatures.get(str(expr.value))
                if member is None:
                    raise BootstrapError(f"unknown field {expr.value!r}", expr.token)
                return self.graph_place(member) if isinstance(member, Field) else member
            if isinstance(base, Place):
                value = self.read(base, context, state, expr.args[0])
            else:
                value = self.expression(expr.args[0], context, state)
            if isinstance(value.target, Scope):
                member = value.target.fields.get(str(expr.value)) or value.target.children.get(str(expr.value))
                if member is None:
                    raise BootstrapError(f"unknown field {expr.value!r}", expr.token)
                return self.graph_place(member) if isinstance(member, Field) else member
            native = value.type
            while native is not None and native.kind == "pointer" and isinstance(native.target, Type):
                native = native.target
            if native is not None and native.kind == "c":
                # Reading the base above checks pointer initialization. The
                # C layout checker owns native field names and storage.
                return None
            owner = _record(value.type)
            if owner is None:
                raise BootstrapError("a field path requires a known record requirement", expr.token)
            item = owner.fields.get(str(expr.value))
            if item is None:
                raise BootstrapError(f"unknown record field {expr.value!r}", expr.token)
            # Opaque C storage has no statically known LMX place. Its native L2
            # memory operations remain governed by its explicit C contract.
            return Place("member", item, parent=value.target) if isinstance(value.target, Place) else None
        if expr.kind == "unary" and expr.value == "\\":
            value = self.expression(expr.args[0], context, state)
            return value.target if isinstance(value.target, Place) else None
        if expr.kind == "index":
            self.expression(expr.args[0], context, state)
            self.expression(expr.args[1], context, state)
            return None
        raise BootstrapError("expression does not identify a bootstrap place", expr.token)

    def write(self, destination: Scope | Signature | Place | None, value: Value,
              state: State, expr: Expr) -> None:
        if destination is None:
            return
        if not isinstance(destination, Place):
            raise BootstrapError("assignment requires a variable place", expr.token)
        cell = self.cell(destination, state)
        if destination.space in {"graph", "member"} and not cell.ready:
            raise BootstrapError("an absent source-graph value has no payload to write", expr.token)
        target = destination if destination.field.type.kind == "array" else value.target
        state.cells[destination] = replace(cell, ready=True, pending=None,
                                           value=Value(target, destination.field.type), bindings=None)

    def native_type(self, expr: Expr, context: Context) -> Type | None:
        """Inspect described storage without inventing an LMX place for it."""
        expr = _unwrap(expr)
        if expr.kind == "name":
            for block in reversed(context.blocks):
                if expr.value in block:
                    return block[expr.value].field.type
            try:
                item = resolve(context.scope, str(expr.value), self.program, token=expr.token)
            except BootstrapError:
                return None
            return item.type if isinstance(item, Field) else None
        if expr.kind == "cast":
            return parse_type(expr.value, context.scope, self.program)
        if expr.kind == "path":
            base = self.native_type(expr.args[0], context)
            while base is not None and base.kind == "pointer" and isinstance(base.target, Type):
                base = base.target
            if base is not None and base.kind == "c":
                layout = self.program.c_layouts.get(base.name)
                if layout:
                    return next((item.type for item in layout.fields if item.name == expr.value), None)
                return FOREIGN_MEMBERS.get(base.name, {}).get(str(expr.value))
            owner = _record(base)
            if owner is not None and expr.value in owner.fields:
                return owner.fields[expr.value].type
        if expr.kind == "index":
            base = self.native_type(expr.args[0], context)
            if base is not None and base.kind in ("array", "pointer") and isinstance(base.target, Type):
                return base.target
        return None

    def expression(self, expr: Expr, context: Context, state: State) -> Value:
        expr = _unwrap(expr)
        if expr.kind in {"number", "char", "string"}:
            return Value()
        if expr.kind in {"name", "path", "index"}:
            if _c_name(expr) is not None:
                return Value()
            where = self.location(expr, context, state)
            if isinstance(where, Place):
                return self.read(where, context, state, expr)
            if isinstance(where, Scope):
                return Value(where, Type("record", target=where))
            if where is None:
                return Value(type=self.native_type(expr, context))
            raise BootstrapError("a signature is a description, not a runtime value", expr.token)
        if expr.kind == "unary":
            if expr.value == "@":
                if expr.args[0].kind == "group":
                    raise BootstrapError("compact pointer declaration @(...) is outside the bootstrap subset", expr.token)
                where = self.location(expr.args[0], context, state)
                if isinstance(where, Scope):
                    return Value(where, Type("pointer", target=Type("record", target=where)))
                if isinstance(where, Place):
                    return Value(where, Type("pointer", target=where.field.type))
                return Value()
            if expr.value == "\\":
                where = self.location(expr, context, state)
                return self.read(where, context, state, expr) if isinstance(where, Place) else Value()
            if expr.value in {"++", "--"}:
                where = self.location(expr.args[0], context, state)
                value = self.read(where, context, state, expr) if isinstance(where, Place) else Value()
                self.write(where, value, state, expr)
                return value
            self.expression(expr.args[0], context, state)
            return Value()
        if expr.kind == "postfix":
            where = self.location(expr.args[0], context, state)
            value = self.read(where, context, state, expr) if isinstance(where, Place) else Value()
            self.write(where, value, state, expr)
            return value
        if expr.kind == "binary":
            if expr.value in {":=", "+=", "-=", "*=", "/=", "%=", "&=", "|=", "^=", "<<=", ">>="}:
                where = self.location(expr.args[0], context, state)
                if expr.value != ":=" and isinstance(where, Place):
                    self.read(where, context, state, expr.args[0])
                value = self.expression(expr.args[1], context, state)
                self.write(where, value, state, expr)
                return value
            self.expression(expr.args[0], context, state)
            if expr.value in {"&&", "||"}:
                branch = state.fork()
                self.expression(expr.args[1], context, branch)
                self.overwrite(state, self.meet([state, branch]))
            else:
                self.expression(expr.args[1], context, state)
            return Value()
        if expr.kind == "conditional":
            self.expression(expr.args[0], context, state)
            yes, no = state.fork(), state.fork()
            y = self.expression(expr.args[1], context, yes)
            n = self.expression(expr.args[2], context, no)
            self.overwrite(state, self.meet([yes, no]))
            return y if y == n else Value()
        if expr.kind == "cast":
            value = self.expression(expr.args[0], context, state)
            return Value(value.target, parse_type(expr.value, context.scope, self.program))
        if expr.kind == "array":
            for item in expr.args:
                self.expression(item, context, state)
            return Value()
        if expr.kind == "group":
            raise BootstrapError("multi-field value groups are outside the bootstrap closure", expr.token)
        if expr.kind == "call":
            if _path(expr.args[0]) == "sys\\c\\zero":
                if len(expr.args) != 2 or expr.args[1].kind != "name":
                    raise BootstrapError("sys\\c\\zero takes one named foreign C TYPE", expr.token)
                return Value(type=parse_type([expr.args[1].token], context.scope, self.program))
            if _path(expr.args[0]) == "sys\\c\\callback":
                if len(expr.args) != 3:
                    raise BootstrapError("sys\\c\\callback needs a typed reference and explicit pointer payload", expr.token)
                reference = self.expression(expr.args[1], context, state)
                argument = self.expression(expr.args[2], context, state)
                # An OS invocation receives one explicit argument in a fresh
                # namespace. It never inherits the creator's active DATA.
                candidates = [reference.target] if isinstance(reference.target, Scope) else self.signature_targets(reference.type, expr.token)
                for target in candidates:
                    self.check_callback(target, argument, expr.args[2])
                return Value(type=Type("pointer", target=Type("c", "LmxCallback")))
            c_name = _c_name(expr.args[0])
            if c_name is not None:
                if c_name not in {"sizeof", "offsetof"}:
                    for actual in expr.args[1:]:
                        self.expression(actual.args[0] if actual.kind == "named" else actual, context, state)
                return Value()
            callee = _unwrap(expr.args[0])
            if callee.kind == "name" and callee.value == "length":
                local = any("length" in block for block in context.blocks)
                try:
                    resolve(context.scope, "length", self.program, token=callee.token)
                except BootstrapError as error:
                    if not local and error.message == "unknown name 'length'":
                        if len(expr.args) != 2 or expr.args[1].kind == "named":
                            raise BootstrapError("bootstrap length needs one positional Array or Structure", expr.token)
                        self.expression(expr.args[1], context, state)
                        return Value(type=Type("scalar", "size_t"))
            where = self.location(expr.args[0], context, state)
            if isinstance(where, Scope):
                return self.call(where, expr.args[1:], None, context, state)
            value = self.read(where, context, state, expr.args[0]) if isinstance(where, Place) else self.expression(expr.args[0], context, state)
            type_ = where.field.type if isinstance(where, Place) else value.type
            signature = self.signature(type_)
            labels = list(signature.fields) if signature is not None else None
            if isinstance(value.target, Scope):
                return self.call(value.target, expr.args[1:], labels, context, state)
            candidates = self.signature_targets(type_, expr.token)
            outcomes = []
            for target in candidates:
                branch = state.fork()
                result = self.call(target, expr.args[1:], labels, context, branch)
                outcomes.append((branch, result))
            self.overwrite(state, self.meet([branch for branch, _ in outcomes]))
            values = [value for _, value in outcomes]
            return values[0] if all(value == values[0] for value in values) else Value(type=signature.result)
        raise BootstrapError(f"unsupported expression {expr.kind!r} in initialization analysis", expr.token)

    @staticmethod
    def signature(type_: Type | None) -> Scope | None:
        if type_ is not None and type_.kind == "pointer" and isinstance(type_.target, Type):
            type_ = type_.target
        return type_.target if type_ is not None and type_.kind == "signature" else None

    def signature_targets(self, type_: Type | None, token) -> list[Scope]:
        signature = self.signature(type_)
        if signature is None:
            raise BootstrapError("call target requires a declared method signature", token)
        result = signature.result or Type("void", "void")
        types = [field.type for field in signature.fields.values()]
        targets = [method for method in self.program.methods
                   if [field.type for field in method_parameters(method)] == types
                   and (method.parent.result or Type("void", "void")) == result]
        if not targets:
            raise BootstrapError("typed method reference has no translated compatible target", token)
        return targets

    def call_target(self, expr: Expr, context: Context, state: State) -> tuple[Scope, list[str] | None]:
        where = self.location(expr, context, state)
        if isinstance(where, Scope):
            return where, None
        if isinstance(where, Place):
            value = self.read(where, context, state, expr)
            if isinstance(value.target, Scope):
                type_ = where.field.type
                signature = type_.target if type_.kind == "pointer" else None
                labels = (list(signature.target.fields) if isinstance(signature, Type)
                          and signature.kind == "signature" and isinstance(signature.target, Scope) else None)
                return value.target, labels
        raise BootstrapError("bootstrap call target must have a statically known method identity", expr.token)

    def actual_mapping(self, target: Scope, actuals: list[Expr], labels: list[str] | None) -> list[tuple[Field, Expr]]:
        parameters = method_parameters(target)
        labels = labels if labels is not None else [p.name for p in parameters]
        mapping: list[tuple[Field, Expr]] = []
        used: set[int] = set()
        position: int | None = 0
        for actual in actuals:
            if actual.kind == "named":
                if actual.value not in labels:
                    raise BootstrapError(f"unknown explicit formal {actual.value!r}", actual.token)
                index = labels.index(str(actual.value))
                value = actual.args[0]
                if position == index:
                    position += 1
                else:
                    position = None
            else:
                if position is None:
                    raise BootstrapError("positional actual after an out-of-order named actual", actual.token)
                index, value = position, actual
                position += 1
            if index >= len(parameters):
                raise BootstrapError("excess actual argument", actual.token)
            if index in used:
                raise BootstrapError("duplicate actual argument", actual.token)
            used.add(index)
            mapping.append((parameters[index], value))
        return mapping

    def call(self, target: Scope, actuals: list[Expr], labels: list[str] | None,
             caller: Context, state: State, supplied: list[Value] | None = None) -> Value:
        if self.diagnostics:
            self.call_count += 1
            self.max_cells = max(self.max_cells, len(state.cells))
            self.max_depth = max(self.max_depth, len(self.calls))
            if self.call_count % 1024 == 1 and time.monotonic() >= self.next_progress:
                self.report_progress(target, state)
        mapping = self.actual_mapping(target, actuals, labels)
        returned = Value()
        cached = False
        created_places: set[Place] = set()
        created: list[Scope] = []
        for owner in ([target.parent] if target.parent is not None else []):
            if owner not in state.active:
                state.active[owner] = self.fresh()
                created.append(owner)
                for item in owner.fields.values():
                    place = Place("data", item, state.active[owner])
                    created_places.add(place)
                    self.cell(place, state)
        try:
            for index, (parameter, expression) in enumerate(mapping):
                value = supplied[index] if supplied is not None else self.expression(expression, caller, state)
                self.write(Place("data", parameter, state.active[parameter.scope]), value, state, expression)
            context = self.context(target, state)
            leaf_inputs = self.native_leaf_inputs(target)
            cacheable = (leaf_inputs is not None
                         and not self.leaf_owners[target].intersection(state.active)
                         and self.leaf_ready(
                leaf_inputs | set(method_parameters(target)), context, state, created_places)
                         )
            if cacheable and target in self.leaf_summaries:
                if self.diagnostics:
                    self.leaf_cache_hits += 1
                returned = self.leaf_summaries[target]
                cached = True
                return returned
            call_state = self.call_state(target, state)
            if call_state in self.calls:
                # The current traversal checks every reachable written read in
                # the recursive body. The back edge promises no extra writes.
                return Value()
            self.calls.append(call_state)
            self.contexts.append(context)
            try:
                exits = self.block(target.statements, self.contexts[-1], state)
            finally:
                self.contexts.pop()
                self.calls.pop()
            if any(out.kind in {"break", "continue"} for out in exits):
                raise BootstrapError("loop control outside a loop", target.node.tokens[0])
            if not exits:
                return Value()
            self.overwrite(state, self.meet([out.state for out in exits]))
            values = [out.value for out in exits]
            returned = values[0] if all(value == values[0] for value in values) else Value()
            if cacheable and returned.target is None:
                self.leaf_summaries[target] = returned
            return returned
        finally:
            for owner in created:
                state.active.pop(owner, None)
            if cached:
                # No body was entered and this proven leaf cannot export any
                # tracked alias. Only its newly created input facts are dead.
                for place in created_places:
                    state.cells.pop(place, None)
            else:
                self.retire(state, returned)

    def block(self, statements: list[Statement], context: Context, state: State) -> list[Exit]:
        statements = [stmt for stmt in statements if id(stmt) not in self.program.semantic_closers]
        current: State | None = state
        completed: list[Exit] = []
        index = 0
        while index < len(statements) and current is not None:
            stmt = statements[index]
            tokens = stmt.tokens
            head = tokens[0].text
            if head == "if" and len(tokens) > 1 and tokens[1].text == ":":
                self.expression(self.parsed_expression(tokens[2:]), context, current)
                yes = self.block(stmt.children, context.nested(), current.fork())
                if index + 1 < len(statements) and statements[index + 1].tokens[0].text == "else":
                    index += 1
                    no = self.block(statements[index].children, context.nested(), current.fork())
                else:
                    no = [Exit("normal", current.fork())]
                all_exits = [*yes, *no]
                completed.extend(out for out in all_exits if out.kind != "normal")
                onward = [out.state for out in all_exits if out.kind == "normal"]
                current = self.meet(onward) if onward else None
            elif head == "while" and len(tokens) > 1 and tokens[1].text == ":":
                condition = self.parsed_expression(tokens[2:])
                self.expression(condition, context, current)
                exits = self.block(stmt.children, context.nested(), current.fork())
                onward = [current]
                for out in exits:
                    if out.kind == "return":
                        completed.append(out)
                    else:
                        if out.kind != "break":
                            self.expression(condition, context, out.state)
                        onward.append(out.state)
                current = self.meet(onward)
            elif head == "else":
                raise BootstrapError("else has no preceding if", tokens[0])
            elif head == "return":
                value = self.expression(self.parsed_expression(tokens[2:]), context, current) if len(tokens) > 2 else Value()
                completed.append(Exit("return", current, value))
                current = None
            elif head in {"break", "continue"} and len(tokens) == 1:
                completed.append(Exit(head, current))
                current = None
            else:
                item = self.program.fields_by_node.get(id(stmt))
                if item is not None:
                    value = self.expression(item.init, context, current) if item.init is not None else Value()
                    place = Place("local", item, context.invocation)
                    descriptor = item.type.kind in {"record", "array"}
                    if descriptor:
                        value = Value(place, item.type)
                    current.cells[place] = Cell(item.init is not None or descriptor,
                                                value=Value(value.target, item.type))
                    context.blocks[-1][item.name] = place
                else:
                    expression = self.program.code_calls.get(id(stmt)) or self.parsed_expression(tokens)
                    self.expression(expression, context, current)
            index += 1
        if current is not None:
            completed.append(Exit("normal", current))
        return completed

    def meet(self, states: list[State]) -> State:
        if not states:
            return State()
        if len(states) == 1:
            return states[0].fork()
        first, *others = states
        if all(state.active == first.active and state.cells == first.cells for state in others):
            return first.fork()
        result = State({scope: frame for scope, frame in first.active.items()
                        if all(state.active.get(scope) == frame for state in others)})
        for key, initial in first.cells.items():
            cells = [initial, *(state.cells.get(key) for state in others)]
            if any(cell is None for cell in cells):
                continue
            if all(cell is cells[0] for cell in cells):
                result.cells[key] = cells[0]
                continue
            ready = all(cell.ready for cell in cells)
            pending = next((cell.pending for cell in cells if not cell.ready), None)
            if any(not cell.ready and cell.pending is None for cell in cells):
                pending = None
            value = cells[0].value if all(cell.value == cells[0].value for cell in cells) else Value(type=key.field.type)
            origin_cell = next((cell for cell in cells if not cell.ready and cell.pending is not None), cells[0])
            result.cells[key] = Cell(ready, pending, origin_cell.origin, value, None if ready else origin_cell.bindings)
        return result

    @staticmethod
    def overwrite(target: State, source: State) -> None:
        target.active, target.cells = source.active, source.cells


def validate_entry(program: Program, entry: Scope) -> None:
    """Reject a provably absent scalar/pointer read in the selected call closure.

    C memory writes and values are opaque. Array element initialization and
    arbitrary pointer-target inference are not claimed by this presence pass;
    no language-level interpreter or accepting-test phase is implemented here.
    """
    diagnostics = os.environ.get("LMX_BOOTSTRAP_FLOW_DIAGNOSTICS") == "1"
    analysis = _Analysis(program, diagnostics=diagnostics)
    state = State()
    complete = False
    try:
        analysis.call(entry, [], None, Context(entry), state)
        complete = True
    finally:
        if diagnostics:
            analysis.report_progress(entry, state, "complete" if complete else "stopped")

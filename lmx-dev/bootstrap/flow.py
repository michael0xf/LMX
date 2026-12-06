"""Conservative initialization analysis of the selected bootstrap entry closure.

This pass propagates presence and reference identity, never numerical values.
It executes no source methods or C calls. Branches meet, loops retain their
zero-iteration path, and a recursive edge contributes no unproved writes.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace

from model import Field, Program, Scope, Signature, Type, method_parameters, resolve
from syntax import BootstrapError, Expr, Statement, parse_expression


@dataclass(frozen=True)
class Place:
    space: str
    field: Field
    activation: int = 0
    parent: Place | None = None


@dataclass(frozen=True)
class Value:
    target: Scope | Place | None = None
    type: Type | None = None


@dataclass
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
        return State(dict(self.active), {key: replace(cell) for key, cell in self.cells.items()})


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
    if (expr.kind == "path" and expr.token is not None and expr.token.text == "."
            and expr.args[0].kind == "name" and expr.args[0].value == "c"):
        return str(expr.value)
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
    def __init__(self, program: Program):
        self.program = program
        self.serial = 0
        self.calls: list[tuple] = []
        self.initializing: set[Place] = set()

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
            cell = Cell(True, origin=cell.origin, value=Value(value.target, place.field.type), bindings=cell.bindings)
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
        if cell.bindings is None:
            cell.bindings = context.bindings
        return place

    def location(self, expr: Expr, context: Context, state: State) -> Scope | Signature | Place | None:
        expr = _unwrap(expr)
        if expr.kind == "name":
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
        cell.ready, cell.pending = True, None
        target = destination if destination.field.type.kind == "array" else value.target
        cell.value = Value(target, destination.field.type)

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
                return Value()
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
            return self.expression(expr.args[0], context, state)
        if expr.kind == "array":
            for item in expr.args:
                self.expression(item, context, state)
            return Value()
        if expr.kind == "group":
            raise BootstrapError("multi-field value groups are outside the bootstrap closure", expr.token)
        if expr.kind == "call":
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
            target, labels = self.call_target(expr.args[0], context, state)
            return self.call(target, expr.args[1:], labels, context, state)
        raise BootstrapError(f"unsupported expression {expr.kind!r} in initialization analysis", expr.token)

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
             caller: Context, state: State) -> Value:
        mapping = self.actual_mapping(target, actuals, labels)
        created: list[Scope] = []
        for owner in ([target.parent] if target.parent is not None else []):
            if owner not in state.active:
                state.active[owner] = self.fresh()
                created.append(owner)
                for item in owner.fields.values():
                    self.cell(Place("data", item, state.active[owner]), state)
        try:
            for parameter, expression in mapping:
                value = self.expression(expression, caller, state)
                self.write(Place("data", parameter, state.active[parameter.scope]), value, state, expression)
            call_state = self.call_state(target, state)
            if call_state in self.calls:
                # The current traversal checks every reachable written read in
                # the recursive body. The back edge promises no extra writes.
                return Value()
            self.calls.append(call_state)
            try:
                exits = self.block(target.statements, self.context(target, state), state)
            finally:
                self.calls.pop()
            if any(out.kind in {"break", "continue"} for out in exits):
                raise BootstrapError("loop control outside a loop", target.node.tokens[0])
            if not exits:
                return Value()
            self.overwrite(state, self.meet([out.state for out in exits]))
            values = [out.value for out in exits]
            return values[0] if all(value == values[0] for value in values) else Value()
        finally:
            for owner in created:
                state.active.pop(owner, None)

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
                self.expression(parse_expression(tokens[2:]), context, current)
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
                condition = parse_expression(tokens[2:])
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
                value = self.expression(parse_expression(tokens[2:]), context, current) if len(tokens) > 2 else Value()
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
                    expression = self.program.code_calls.get(id(stmt)) or parse_expression(tokens)
                    self.expression(expression, context, current)
            index += 1
        if current is not None:
            completed.append(Exit("normal", current))
        return completed

    def meet(self, states: list[State]) -> State:
        if not states:
            return State()
        result = states[0].fork()
        result.active = {scope: frame for scope, frame in result.active.items()
                         if all(state.active.get(scope) == frame for state in states[1:])}
        common = set(result.cells)
        for state in states[1:]:
            common.intersection_update(state.cells)
        result.cells = {}
        for key in common:
            cells = [state.cells[key] for state in states]
            ready = all(cell.ready for cell in cells)
            pending = next((cell.pending for cell in cells if not cell.ready), None)
            if any(not cell.ready and cell.pending is None for cell in cells):
                pending = None
            value = cells[0].value if all(cell.value == cells[0].value for cell in cells) else Value(type=key.field.type)
            origin_cell = next((cell for cell in cells if not cell.ready and cell.pending is not None), cells[0])
            result.cells[key] = Cell(ready, pending, origin_cell.origin, value, origin_cell.bindings)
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
    analysis = _Analysis(program)
    analysis.call(entry, [], None, Context(entry), State())

"""Canonical complete requirements for the bootstrap's finite declared subset.

This module compares descriptions without evaluating defaults or changing source
Scopes.  Named record requirements match fields by exact name; signature inputs
match by position.  Their canonical runtime descriptions are emitted separately
by the backend.  Equivalence is not a structural field-address mapping and does
not by itself authorize a new receiving conversion.
"""

from __future__ import annotations

from model import Program, Scope, Type, _expr_path, resolve
from syntax import BootstrapError, bare


_VOID = Type("void", "void")


def _token(scope: Scope):
    return scope.node.tokens[0] if scope.node.tokens else None


def _owner(typ: Type) -> Scope:
    if typ.kind not in ("record", "signature") or not isinstance(typ.target, Scope):
        raise BootstrapError("a canonical named requirement needs record or signature DATA")
    return typ.target


def _fields(scope: Scope):
    return sorted(scope.fields.values(), key=lambda item: item.name.encode("utf-8"))


def _bound_fields_only(scope: Scope) -> bool:
    """Account for each written field with an admitted declaration in this model."""
    if not scope.statements:
        return not scope.fields
    program = scope.program
    if program is None:
        return False
    count = 0
    for statement in scope.statements:
        owner = id(statement)
        occurrences = program.head_fields_by_node.get(owner, ())
        if not occurrences:
            return False
        for occurrence in occurrences:
            field = program.fields_by_occurrence.get((owner, occurrence.ordinal))
            if (field is None or field.scope is not scope or field.occurrence is not occurrence
                    or scope.fields.get(field.name) is not field):
                return False
            count += 1
    return count == len(scope.fields)


def _plain(scope: Scope) -> None:
    if (scope.is_method or scope.children or scope.signatures or scope.result is not None
            or not _bound_fields_only(scope)):
        raise BootstrapError(
            "canonical record requirements in this bootstrap need a plain field model",
            _token(scope),
        )


def _pointer_target(typ: Type) -> Type:
    # Both spellings describe the universal pointer, not an absent pointer value.
    if typ.target is None:
        return _VOID
    if not isinstance(typ.target, Type):
        raise BootstrapError("a pointer requirement needs a complete target TYPE")
    return typ.target


def _same(left: Type, right: Type, pending: set[tuple]) -> bool:
    if left.kind != right.kind:
        return False
    if left.kind == "void":
        return True
    if left.kind in ("scalar", "c"):
        # Machine aliases requiring an ABI decision are normalized by the owner
        # of that primitive profile, not guessed from equal storage widths here.
        return left.name == right.name
    if left.kind == "pointer":
        return _same(_pointer_target(left), _pointer_target(right), pending)
    if left.kind == "array":
        return ((left.extent or (None,)) == (right.extent or (None,))
                and isinstance(left.target, Type) and isinstance(right.target, Type)
                and _same(left.target, right.target, pending))
    if left.kind not in ("record", "signature"):
        raise BootstrapError(f"unsupported canonical requirement kind {left.kind!r}")
    a, b = _owner(left), _owner(right)
    if a is b:
        return True
    pair = (left.kind, id(a), id(b))
    if pair in pending:
        # This recursive edge assumes only the pair currently being checked.
        # Every nonrecursive condition still has to succeed before the result
        # is returned; a failed comparison leaves no provisional cache entry.
        return True
    pending.add(pair)
    try:
        if left.kind == "record":
            af, bf = _fields(a), _fields(b)
            return (len(af) == len(bf)
                    and all(x.name == y.name and _same(x.type, y.type, pending)
                            for x, y in zip(af, bf)))
        af, bf = list(a.fields.values()), list(b.fields.values())
        return (len(af) == len(bf)
                and all(_same(x.type, y.type, pending) for x, y in zip(af, bf))
                and _same(a.result or _VOID, b.result or _VOID, pending))
    finally:
        pending.remove(pair)


class Requirements:
    """Intern declared record/signature requirements in deterministic order.

    ``entries`` contains only ``(kind, original_representative_scope)`` pairs.
    A representative is evidence for emitting an immutable requirement node; it
    is never substituted for a callable's parent or an instance's source model.
    All nested pointer, Array and result requirements are inventoried eagerly.
    """

    def __init__(self, program: Program):
        self.entries: list[tuple[str, Scope]] = []
        self._indices: dict[tuple[str, Scope], int] = {}
        self._visited: set[tuple[str, Scope]] = set()
        for scope in program.scopes:
            for item in scope.fields.values():
                self._visit(item.type)
            if scope.result is not None:
                self._visit(scope.result)
        # Declarations inside nested CODE blocks are not in Scope.fields.
        for item in program.all_fields():
            self._visit(item.type)
        for signature in program.signatures.values():
            self._visit(Type("signature", signature.name, signature.data))

    def _visit(self, typ: Type) -> None:
        if typ.kind == "pointer":
            self._visit(_pointer_target(typ))
        elif typ.kind == "array":
            if not isinstance(typ.target, Type):
                raise BootstrapError("an Array requirement needs a complete element TYPE")
            self._visit(typ.target)
        elif typ.kind in ("record", "signature"):
            scope = _owner(typ)
            key = (typ.kind, scope)
            if key in self._visited:
                return
            if typ.kind == "record":
                _plain(scope)
            elif scope.is_method:
                raise BootstrapError("signature requirements describe DATA, not CODE", _token(scope))
            self._visited.add(key)
            self._intern(typ)
            items = _fields(scope) if typ.kind == "record" else scope.fields.values()
            for item in items:
                self._visit(item.type)
            if typ.kind == "signature" and scope.result is not None:
                self._visit(scope.result)
        elif typ.kind not in ("scalar", "c", "void"):
            raise BootstrapError(f"unsupported canonical requirement kind {typ.kind!r}")

    def _intern(self, typ: Type) -> int:
        scope = _owner(typ)
        key = (typ.kind, scope)
        if key in self._indices:
            return self._indices[key]
        for index, (kind, representative) in enumerate(self.entries):
            if kind == typ.kind and _same(typ, Type(kind, target=representative), set()):
                self._indices[key] = index
                return index
        index = len(self.entries)
        self.entries.append((typ.kind, scope))
        self._indices[key] = index
        return index

    def index(self, typ: Type) -> int:
        scope = _owner(typ)
        self._visit(typ)
        return self._indices[(typ.kind, scope)]


def validate_construction(models: list[Scope]) -> None:
    """Reject infinite eager record construction; pointer cycles stay valid.

    A direct record field can construct another record by value. An explicit
    reference to a bound Structure does not create that target. A pointer
    field also stores a reference. Dense record elements are outside the
    backend's Array subset, so no Array construction edge is introduced here.
    """
    complete: set[Scope] = set()
    active: list[Scope] = []

    def explicit_structure_reference(item) -> bool:
        if item.init is None:
            return False
        initializer = bare(item.init)
        if initializer.kind != "unary" or initializer.value != "@" or len(initializer.args) != 1:
            return False
        operand = bare(initializer.args[0])
        path = _expr_path(operand)
        if path is None:
            raise BootstrapError("record reference initializer needs a bound Structure", initializer.token)
        target = resolve(item.scope, path, item.scope.program, operand.token, record=False)
        if not isinstance(target, Scope):
            raise BootstrapError("record reference initializer needs a bound Structure", operand.token)
        return True

    def visit(scope: Scope) -> None:
        if scope in complete:
            return
        if scope in active:
            start = active.index(scope)
            cycle = active[start:] + [scope]
            names = " -> ".join("\\".join(item.path) for item in cycle)
            raise BootstrapError(f"by-value record construction cycle: {names}", _token(scope))
        active.append(scope)
        try:
            for item in scope.fields.values():
                if item.type.kind == "record" and not explicit_structure_reference(item):
                    visit(_owner(item.type))
        finally:
            active.pop()
        complete.add(scope)

    for model in models:
        visit(model)

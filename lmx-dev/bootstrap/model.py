"""Names and declared types for the temporary LMX-to-C bootstrap.

Analysis preserves source statements and their order.  It does not evaluate an
initializer, call an LMX method, or expand a source receiver into another graph.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
import re
from types import MappingProxyType
from typing import TYPE_CHECKING, Any

from syntax import (SCALARS, BootstrapError, Expr, ExprCache, HeadField, Statement, Token, bare, canonical_declaration, closing,
                    head_colon, single_declaration, declaration_type_tokens, is_assignment, parse_expression, parse_source, region_segments, short_body,
                    split_top_level, standard_path, written_head_fields)

if TYPE_CHECKING:
    from numeric import NumericABI


@dataclass(frozen=True)
class Type:
    kind: str
    name: str = ""
    target: Type | Scope | None = None
    extent: tuple[int | None, ...] = ()
    # written const: (semantics 10): the requirement of a place that is not written; a value never carries it
    const: bool = False


def unqualified(type_: Type | None) -> Type | None:
    """The TYPE of the value a place of TYPE `type_` holds."""
    return replace(type_, const=False) if type_ is not None and type_.const else type_


def record_pointee(typ: Type | None) -> Scope | None:
    """The Structure that a pointer TYPE points at directly. A deeper pointer (@@Node) points at a pointer and has none."""
    if typ is not None and typ.kind == "pointer" and isinstance(typ.target, Type) and typ.target.kind == "record":
        return typ.target.target
    return None


def record_through(typ: Type | None) -> Scope | None:
    """The Structure at the end of any pointer levels, or None: `@Node` and `@@Node` both reach `Node`."""
    while typ is not None and typ.kind == "pointer" and isinstance(typ.target, Type):
        typ = typ.target
    if typ is not None and typ.kind == "record":
        return typ.target
    return None


def pointer_depth(typ: Type) -> int:
    """The number of pointer levels of a TYPE: part of the TYPE (semantics 11.4 and 12.1.6)."""
    depth = 0
    while typ.kind == "pointer" and isinstance(typ.target, Type):
        depth += 1
        typ = typ.target
    return depth


def pointer_depth_message(expected: Type, got: Type | None) -> str | None:
    r"""Why a pointer to a record at another depth is not the expected pointer. `@here\left` is the address of the field's
    own cell, a @@Node (semantics 11.4; the author, 8 December), so it is not supplied to a @Node formal, and conversely.
    None when the depths agree or the two pointers do not reach the same Structure."""
    if got is None or expected.kind != "pointer" or got.kind != "pointer":
        return None
    wanted = record_through(expected)
    if wanted is None or record_through(got) is not wanted or pointer_depth(expected) == pointer_depth(got):
        return None
    return f"cannot supply {'@' * pointer_depth(got)}{wanted.name} to {'@' * pointer_depth(expected)}{wanted.name}"


@dataclass(eq=False)
class Scope:
    name: str
    parent: Scope | None
    node: Statement
    path: tuple[str, ...]
    children: dict[str, Scope] = field(default_factory=dict)
    child_occurrences: dict[str, list[Scope]] = field(default_factory=dict)
    fields: dict[str, Field] = field(default_factory=dict)
    # Lexically visible fields can be physically nested in a TYPE receiver.
    # These are bindings to the original Field, not new graph occurrences.
    lexical_fields: dict[str, Field] = field(default_factory=dict)
    result: Type | None = None
    is_method: bool = False
    index: int = 0
    statements: list[Statement] = field(default_factory=list)
    signatures: dict[str, Signature] = field(default_factory=dict)
    program: Program | None = field(default=None, repr=False)
    # A variable group (variable_group): its fields are the owner's frame fields; the group keeps the same Field objects for paths.
    variable: bool = False


@dataclass(eq=False)
class Field:
    name: str
    type: Type
    init: Expr | None
    scope: Scope
    node: Statement
    index: int
    occurrence: HeadField | None = None
    physical_place: PhysicalPlace | None = None


@dataclass(frozen=True)
class PhysicalPlace:
    """A graph place fixed by binding/layout, separate from written ordinal."""
    owner: Scope
    container_slot: int | None
    field_slot: int


@dataclass(frozen=True)
class PhysicalSpan:
    """Physical slots occupied by one written occurrence in its owner."""
    first: int
    width: int
    qualified: tuple | None = None


@dataclass(frozen=True)
class OwnerLayout:
    count: int
    spans: Any
    contains_qualified: bool = False


def qualified_type_head(stmt: Statement):
    """A one-step pointer TYPE path, retaining the original source tokens."""
    colon = head_colon(stmt.tokens)
    parts = stmt.tokens[:colon] if colon is not None else ()
    ats = 0
    while ats < len(parts) and parts[ats].text == '@':
        ats += 1
    if (ats == 0 or len(parts) != ats + 3 or parts[ats].kind != 'name'
            or parts[ats + 1].text != '\\' or parts[ats + 2].kind != 'name'):
        return None
    for left, right in zip(parts[:ats], parts[1:ats + 1]):
        if left.line != right.line or left.column + len(left.text) != right.column:
            return None
    return tuple(parts[:ats + 1]), parts[ats + 1], parts[ats + 2]


def binding_token(target: Scope | Field | Signature) -> Token | None:
    """The written occurrence which introduces a binding, including inline fields."""
    if isinstance(target, Field) and target.occurrence is not None:
        expression = target.occurrence.expression
        if expression is not None:
            named = expression.args[0] if expression.kind == "binary" and expression.args else expression
            if named.token is not None:
                return named.token
    node = target.node
    return node.tokens[0] if node is not None and node.tokens else None


@dataclass(eq=False)
class Signature:
    name: str
    data: Scope
    scope: Scope
    node: Statement | None = None


@dataclass
class CLayout:
    """Written foreign layout facts; never a second runtime object model. A foreign record names a type that a header
    defines (header, as foreign: "<time.h>"); it has no body, and its fields are facts, or its scalar: is the signed
    integer TYPE that the C compiler checks."""
    name: str
    scope: Scope
    fields: list[Field] = field(default_factory=list)
    header: str | None = None
    scalar: Type | None = None


@dataclass
class Program:
    # the explicit target data model; TYPE sizes are evaluated by its arithmetic
    abi: NumericABI
    target_os: str | None = None
    frame_proof_entries: set[Scope] = field(default_factory=set, repr=False)
    files: list[str] = field(default_factory=list)
    roots: list[Scope] = field(default_factory=list)
    scopes: list[Scope] = field(default_factory=list)
    methods: list[Scope] = field(default_factory=list)
    includes: list[str] = field(default_factory=list)
    signatures: dict[str, Signature] = field(default_factory=dict)
    by_node: dict[int, Scope] = field(default_factory=dict)
    fields_by_node: dict[int, Field] = field(default_factory=dict)
    # A field appears here only after ordinary binding admitted that written
    # occurrence as a declaration. The ordinal is not its final graph slot.
    fields_by_occurrence: dict[tuple[int, int], Field] = field(default_factory=dict)
    data_head_groups: set[int] = field(default_factory=set)
    code_head_groups: set[int] = field(default_factory=set)
    # A CODE head keeps declarations and writes in written evaluation order.
    # A write carries its existing Field and its original assignment Expr.
    code_head_steps: dict[int, tuple[tuple[str, Field, Expr | None], ...]] = field(default_factory=dict)
    # CODE uses the same physical graph for a written assignment, but the
    # ordered code_head_steps determine its effect only when CODE is reached.
    code_head_writes: dict[tuple[int, int], tuple[Field, Expr]] = field(default_factory=dict)
    # Known-place writes retain their source expression and selected target;
    # they are never represented as new Field declarations.
    data_head_writes: dict[tuple[int, int], tuple[Field, Expr]] = field(default_factory=dict)
    # Populated only after a complete head has an admitted graph layout.
    # Keys identify written occurrences; values describe their physical slots.
    head_occurrence_places: dict[tuple[int, int], PhysicalPlace] = field(default_factory=dict)
    owner_layouts: Any = field(default_factory=dict, repr=False)
    head_fields_by_node: dict[int, tuple[HeadField, ...]] = field(default_factory=dict, repr=False)
    source_statements: dict[str, list[Statement]] = field(default_factory=dict)
    source_texts: dict[str, str] = field(default_factory=dict)
    # Raw hashes are present only when a reader hashed the exact consumed bytes.
    source_raw_hashes: dict[str, str] | None = None
    # the comments of each source, collected by the scan that parsed it (syntax.parse_source), in source order
    source_comments: dict[str, list] = field(default_factory=dict)
    # the items the graph emitter reads from each statement (graph._items), by the statement; kept for the next entry of a batch
    statement_items: dict[int, list] = field(default_factory=dict, repr=False)
    # where the comments stand in the retained statements (graph.GraphEmitter._anchor_comments): (by statement, of the document)
    comment_anchors: Any = field(default=None, repr=False)
    c_layouts: dict[str, CLayout] = field(default_factory=dict)
    c_tls: dict[str, Field] = field(default_factory=dict)
    c_registry_scopes: set[Scope] = field(default_factory=set)
    # H11c (rule 9): named blocks that hold CODE but are not reached from the entry. They are methods for the
    # analysis and are never emitted (program.methods excludes them).
    code_only: set[Scope] = field(default_factory=set, repr=False)
    # Observed while selecting os: no separate source/tree walk for catalogue.
    os_branches: set[str] = field(default_factory=set, repr=False)
    # H16: scopes whose reference is formed in analysed code or DATA (`@scope`, or a typed method value). Only these
    # are targets of an indirect call through a typed method reference.
    formed: set[Scope] = field(default_factory=set, repr=False)
    semantic_closers: set[int] = field(default_factory=set)
    data_forms: set[int] = field(default_factory=set)
    code_calls: dict[int, Expr] = field(default_factory=dict)
    # one node per written expression, keyed by its first and last token: every pass reads this node
    expressions: ExprCache = field(default_factory=ExprCache, repr=False)
    # one analysis per node (compiler.Backend.type_program): id -> (node, semantic.Result)
    results: dict[int, tuple] = field(default_factory=dict, repr=False)
    typed: bool = False
    # the static operator values TYPE sizes used, checked by the generated C: (operator, semantic.Measure) -> value
    layout_checks: dict[tuple, int] = field(default_factory=dict, repr=False)
    resolutions: list[tuple[Token, str, Any]] = field(default_factory=list, repr=False)
    resolution_keys: set[tuple[str, int, int, str, int]] = field(default_factory=set, repr=False)
    # the batch mode (batch.py): the analysis runs once without an entry and `record` keeps what the call-tree rule follows,
    # so that the methods an entry reaches are a closure over it, not a second analysis; `all_methods` is every block
    # with the method role, in program order
    record: Any = field(default=None, repr=False)
    # the batch: what the flow analyses of this program keep for the next entry (flow.FlowMemory), set by batch.py
    flow_memory: Any = field(default=None, repr=False)
    all_methods: list[Scope] = field(default_factory=list, repr=False)

    def expression(self, tokens: list[Token]) -> Expr:
        """The node of a written expression, parsed once."""
        key = (id(tokens[0]), id(tokens[-1])) if tokens else (0, 0)
        node = self.expressions.get(key)
        if node is None:
            node = self.expressions[key] = parse_expression(tokens, self.expressions)
        return node

    def head_fields(self, statement: Statement) -> tuple[HeadField, ...]:
        """The written head's immediate fields, grouped once before binding their roles."""
        key = id(statement)
        result = self.head_fields_by_node.get(key)
        if result is None:
            result = written_head_fields(statement, self.expressions)
            self.head_fields_by_node[key] = result
            for occurrence in result:
                if occurrence.expression is not None and occurrence.tokens:
                    expression = occurrence.expression
                    span = (id(occurrence.tokens[0]), id(occurrence.tokens[-1]))
                    self.expressions.setdefault(span, expression)
                    if expression.kind == "binary" and expression.value == ":=" and expression.token is not None:
                        for at, token in enumerate(occurrence.tokens):
                            if token is expression.token and at + 1 < len(occurrence.tokens):
                                right = (id(occurrence.tokens[at + 1]), id(occurrence.tokens[-1]))
                                self.expressions.setdefault(right, expression.args[1])
                                break
        return result

    def record_field_occurrence(self, field: Field) -> None:
        occurrence = field.occurrence
        if occurrence is not None:
            self.fields_by_occurrence[(id(occurrence.owner), occurrence.ordinal)] = field

    def all_fields(self) -> list[Field]:
        """All bound field occurrences, without collapsing one written head to one Field."""
        unique: dict[int, Field] = {}
        for item in (*self.fields_by_occurrence.values(), *self.fields_by_node.values()):
            unique.setdefault(id(item), item)
        return list(unique.values())

    def code_fields(self, statement: Statement) -> list[Field]:
        steps = self.code_head_steps.get(id(statement))
        if steps is None:
            item = self.fields_by_node.get(id(statement))
            return [item] if item is not None else []
        return [item for kind, item, _ in steps if kind == "field"]

    def code_steps(self, statement: Statement) -> tuple[tuple[str, Field, Expr | None], ...]:
        steps = self.code_head_steps.get(id(statement))
        if steps is not None:
            return steps
        item = self.fields_by_node.get(id(statement))
        return (("field", item, item.init),) if item is not None else ()

    def result(self, node: Expr):
        """The stored analysis of a node, which every consumer reads."""
        found = self.results.get(id(node))
        if found is None or found[0] is not node:
            raise BootstrapError("internal: this expression has no stored analysis", node.token)
        return found[1]

    def statement_expression(self, stmt: Statement) -> Expr | None:
        """The node of a statement's written expression: the call written head: args, a declaration's initializer, the
        value of return: or the condition of if: and while:, else the whole statement."""
        call = self.code_calls.get(id(stmt))
        if call is not None:
            return call
        item = self.fields_by_node.get(id(stmt))
        if item is not None:
            return item.init
        if stmt.tokens[0].text in CONTROL and (len(stmt.tokens) == 1 or stmt.tokens[1].text == ":"):
            return self.expression(stmt.tokens[2:]) if len(stmt.tokens) > 2 else None
        return self.expression(stmt.tokens)

    def record_resolution(self, token: Token, spelling: str, target: Any) -> None:
        # These are source facts for export, not invocation events. The key is
        # the exact occurrence/target identity already used by catalogue.py.
        key = (token.source, token.line, token.column, spelling, id(target))
        if key not in self.resolution_keys:
            self.resolution_keys.add(key)
            self.resolutions.append((token, spelling, target))


UNSUPPORTED_RECEIVERS = frozenset({
    "fn", "sub", "fncall", "test", "satisfies", "copy", "merge", "import", "throw", "catch",
    "dynamic", "required", "private", "print", "for", "switch", "try", "finally", "prefix", "infix",
    "predef", "const", "immutable",
})
# Documented operators this bootstrap does not implement (H17). A call to one is refused by its path, like copy, instead of
# failing as an unknown name. Only call receivers in _mark_calls read this set; a statement head keeps UNSUPPORTED_RECEIVERS.
UNSUPPORTED_OPERATORS = frozenset({
    "moveField",
    "sys\\priority", "sys\\name", "sys\\typeof", "sys\\descriptor", "sys\\storage", "sys\\native",
    "sys\\capacity", "sys\\reserve", "sys\\resize", "sys\\indexof", "sys\\assert",
    "sys\\eval", "sys\\toLmx", "sys\\fromLmx", "sys\\check", "sys\\checkL3", "sys\\translate",
    "sys\\compile", "sys\\endturn",
})
CONTROL = frozenset({"if", "else", "while", "return", "break", "continue"})


def _name(token: Token) -> str:
    if token.kind != "name":
        raise BootstrapError("expected an identifier", token)
    # Exact identifiers keep their spelling, including the enclosing backticks.
    return token.text


def _declared_name(token: Token) -> str:
    name = _name(token)
    if name == "sizeof":
        raise BootstrapError(f"{name} is a language name and cannot be rebound", token)
    return name


def _token(scope: Scope) -> Token:
    return scope.node.tokens[0]


def _top_index(tokens: list[Token], spelling: str) -> int | None:
    depth = 0
    for i, token in enumerate(tokens):
        if token.text in ("(", "[", "{"):
            depth += 1
        elif token.text in (")", "]", "}"):
            depth -= 1
        elif depth == 0 and token.text == spelling:
            return i
    return None


def _path_parts(tokens: list[Token]) -> list[str]:
    if tokens and tokens[0].text == "@":
        tokens = tokens[1:]
    # Taking the address of a whole path is written @(Area\member), because
    # prefix @ binds more strongly than the path. Remove only enclosing
    # groups here; arbitrary computed steps still need the new graph lowerer.
    while tokens and tokens[0].text == "(" and tokens[-1].text == ")":
        depth = 0
        encloses_all = True
        for index, token in enumerate(tokens):
            if token.text == "(":
                depth += 1
            elif token.text == ")":
                depth -= 1
                if depth == 0 and index != len(tokens) - 1:
                    encloses_all = False
                    break
        if not encloses_all:
            break
        tokens = tokens[1:-1]
    if not tokens:
        raise BootstrapError("expected a declared path")
    names: list[str] = []
    for i, token in enumerate(tokens):
        if i % 2 == 0:
            names.append(_name(token))
        elif token.text != "\\":
            raise BootstrapError("expected a Structure path", token)
    if len(tokens) % 2 == 0:
        raise BootstrapError("unfinished Structure path", tokens[-1])
    return names


def _member(scope: Scope, name: str) -> Scope | Field | Signature | None:
    field = scope.fields.get(name) or scope.lexical_fields.get(name)
    if field is not None:
        return field
    # Pure DATA may retain multiple written Structures with the same name.
    # A bare lookup must not silently choose the first one: indexed selection
    # is a separate operation. `by_node` retains each original occurrence.
    matches = scope.child_occurrences.get(name, ())
    if len(matches) > 1:
        raise BootstrapError(f"multiple {name!r} Structures require an indexed selection", scope.node.tokens[0])
    if matches:
        return matches[0]
    return scope.children.get(name) or scope.signatures.get(name)


class UnknownName(BootstrapError):
    """Ordinary lookup found no visible binding for a simple name."""


def pointer_signature(typ: Type) -> Scope | None:
    """The signature of a typed method reference, or of a value of a signature TYPE."""
    if typ.kind == "pointer" and isinstance(typ.target, Type) and typ.target.kind == "signature":
        return typ.target.target
    if typ.kind == "signature":
        return typ.target
    return None


def member_owner(type_: Type | None) -> Scope | None:
    """The Structure a member path `x\\name` selects from: the record of x, or the record x points to.

    A path step through a pointer removes exactly one level; a deeper pointer needs an explicit prefix `\\` for each
    extra level (L2 section 18, semantics 11.4 and 12.1.6).  Array levels do not count as pointer levels.
    """
    pointers = 0
    while type_ is not None and type_.kind in ("pointer", "array") and isinstance(type_.target, Type):
        if type_.kind == "pointer":
            pointers += 1
            if pointers > 1:
                return None
        type_ = type_.target
    return type_.target if type_ is not None and type_.kind == "record" and isinstance(type_.target, Scope) else None


def c_member_base(type_: Type | None) -> Type | None:
    """The C TYPE a member path selects from: the C type of x, or the C type x points to (one level, as member_owner)."""
    if type_ is not None and type_.kind == "pointer" and isinstance(type_.target, Type):
        type_ = type_.target
    return type_ if type_ is not None and type_.kind == "c" else None


def resolve(scope: Scope, pathstr: str, program: Program | None = None,
            token: Token | None = None, *, record: bool = True,
            module_fallback: bool = True, stop_at_owner_entry: bool = False) -> Scope | Field | Signature:
    """Resolve a name and explicit path without evaluating a source expression.

    With an occurrence token, the first segment obeys lexical visibility.
    DATA is complete before its CODE executes, including later siblings; CODE
    locals still appear only from their reached declaration. A direct DATA
    occurrence retains its written source position. A future local does not
    hide an already visible outer declaration.
    Subsequent explicit graph-path segments can select later source records.
    Structural inventory passes may omit the token to inspect complete DATA.
    Closed input packages in other files have no fabricated filename order.
    """
    program = program or scope.program
    parts = _split_path(pathstr)
    if not parts or any(not p for p in parts):
        raise BootstrapError(f"invalid declared path {pathstr!r}", _token(scope))
    current: Scope | Field | Signature | None = None
    ancestor: Scope | None = scope
    while ancestor is not None:
        current = _member(ancestor, parts[0])
        if (current is not None and token is not None
                and (not scope.is_method or ancestor.is_method)):
            declaration_token = binding_token(current)
            if (declaration_token is not None
                    and declaration_token.source == token.source
                    and (declaration_token.line, declaration_token.column) > (token.line, token.column)):
                current = None
        if current is None and ancestor.name == parts[0]:
            # A TYPE declaration can use the spelling of its own enclosing
            # Structure. Its defining edge enters this scope; it is not an
            # assignment target at that level, nor permission to search past
            # it. Actual lexical members (including aliases) were checked
            # above and keep their ordinary meaning.
            if stop_at_owner_entry:
                entries = (ancestor.parent.child_occurrences.get(ancestor.name, ())
                           if ancestor.parent is not None else (program.roots if program is not None else ()))
                if any(entry.node is ancestor.node for entry in entries):
                    raise UnknownName(f"no receiving binding before owner entry {parts[0]!r}", _token(scope))
            current = ancestor
        if current is not None:
            break
        ancestor = ancestor.parent
    if current is None and program is not None and module_fallback:
        current = next((root for root in program.roots if root.name == parts[0]), None)
        if current is None and parts[0] in program.c_layouts:
            # A record of the C layout registry is a type of the language: its bare name resolves like a module root.
            current = program.c_layouts[parts[0]].scope
    if current is None:
        raise UnknownName(f"unknown name {parts[0]!r}", _token(scope))
    for part in parts[1:]:
        if isinstance(current, Field):
            owner = member_owner(current.type)
        elif isinstance(current, Signature):
            owner = current.data
        else:
            owner = current
        if owner is None:
            raise BootstrapError(f"{part!r} is not a field of {pathstr!r}", _token(scope))
        current = _member(owner, part)
        if current is None:
            raise BootstrapError(f"unknown field {part!r} in {pathstr!r}", _token(scope))
    if record and token is not None and program is not None:
        program.record_resolution(token, pathstr, current)
    return current


def declaration_target(scope: Scope, name: str, program: Program, token: Token,
                       *, initialized: bool, owner: Scope | None = None) -> Scope | Field | Signature | None:
    """A bare declaration checks its own level; an assignment resolves its destination."""
    if not initialized:
        level = owner or scope
        return _member(level, name)
    try:
        # A module-root match is a reference fallback, not a lexical binding
        # that turns this TYPE-head occurrence into an assignment.
        return resolve(scope, name, program, token, record=False, module_fallback=False,
                       stop_at_owner_entry=True)
    except UnknownName:
        return None


def _split_path(pathstr: str) -> list[str]:
    pathstr = standard_path(pathstr)
    parts: list[str] = []
    start, pos, quoted = 0, 0, False
    while pos < len(pathstr):
        char = pathstr[pos]
        if char == "`":
            if quoted and pos + 1 < len(pathstr) and pathstr[pos + 1] == "`":
                pos += 2
                continue
            quoted = not quoted
        elif char == "\\" and not quoted:
            parts.append(pathstr[start:pos])
            start = pos + 1
        pos += 1
    if quoted:
        raise BootstrapError("unfinished exact identifier in a path")
    parts.append(pathstr[start:])
    return parts


class SizeError(BootstrapError):
    """A TYPE size that is not a static non-negative integer expression.

    A DATA head whose TYPE does not parse is an uninterpreted Frame, but a size written inside an otherwise valid TYPE
    is always an explicit refusal; parse_type raises this error only after the whole TYPE was read.
    """


def _size(tokens: list[Token], what: str, scope: Scope, program: Program) -> int:
    """One size of a TYPE: any written expression, with the static value the common analysis gives it, then converted
    to size_t.  The translator never runs program code."""
    from numeric import static_convert
    from semantic import Constants, analyse

    if not tokens:
        raise SizeError(f"a {what} needs a value")
    expr = parse_expression(tokens)
    env = Constants(program, lambda written: parse_type(written, scope, program))
    result = analyse(env, expr)
    refusal = result.refusal
    if refusal is not None:
        raise SizeError(refusal.message, None, refusal.source, refusal.line, refusal.column)
    static = result.static
    if static.reason is not None:
        raise SizeError(f"a TYPE size {static.reason}", static.token or tokens[0])
    if static.value < 0:
        raise SizeError(f"a {what} cannot be negative", tokens[0])
    for node, found in env.results.values():
        if found.measure is not None and found.static.reason is None:
            program.layout_checks[(found.callee.name, found.measure)] = found.static.value
    return static_convert(static.value, Type("scalar", "size_t"), program.abi)


def parse_type(tokens: list[Token], scope: Scope, program: Program | None = None) -> Type:
    """Read one prefix TYPE; dynamic extents are represented by None."""
    program = program or scope.program
    if not tokens:
        raise BootstrapError("empty TYPE", _token(scope))
    if len(tokens) > 1 and tokens[0].text == "const" and tokens[1].text == ":":
        # the written qualifier of a whole TYPE, as in a method's return: or a cast
        return replace(parse_type(tokens[2:], scope, program), const=True)
    deferred: list[SizeError] = []

    def size(part: list[Token], what: str) -> int:
        try:
            return _size(part, what, scope, program)
        except SizeError as error:
            deferred.append(error)
            return 1

    def matching(start: int, opening: str, closing: str) -> int:
        depth = 0
        for j in range(start, len(tokens)):
            if tokens[j].text == opening:
                depth += 1
            elif tokens[j].text == closing:
                depth -= 1
                if depth == 0:
                    return j
        raise BootstrapError(f"unfinished TYPE {opening}", tokens[start])

    def read(start: int) -> tuple[Type, int]:
        if start >= len(tokens):
            raise BootstrapError("missing target TYPE", tokens[-1])
        token = tokens[start]
        if token.text == "@":
            pos, rank = start + 1, 1
            if pos < len(tokens) and tokens[pos].text == "(":
                end = matching(pos, "(", ")")
                if end == pos + 1:
                    raise BootstrapError("pointer depth needs a value", tokens[pos])
                rank = size(tokens[pos + 1:end], "pointer depth")
                if rank < 1:
                    raise BootstrapError("pointer depth must be positive", tokens[pos + 1])
                pos = end + 1
            target, pos = (Type("void", "void"), pos) if pos == len(tokens) else read(pos)
            for _ in range(rank):
                target = Type("pointer", "@", target)
            return target, pos
        if token.text == "[":
            pos = start
            extents: list[int | None] = []
            while pos < len(tokens) and tokens[pos].text == "[":
                end = matching(pos, "[", "]")
                if end == pos + 1:
                    axis: list[int | None] = [None]
                else:
                    axis = [size(tokens[pos + 1:end], "Array size")]
                pos = end + 1
                if axis == [None] and pos < len(tokens) and tokens[pos].text == "(":
                    end = matching(pos, "(", ")")
                    contents = tokens[pos + 1:end]
                    if contents and contents[0].text == "[" and contents[-1].text == "]":
                        sizes = [part for segment, _ in region_segments(contents[1:-1])
                                 for part in split_top_level(segment, {","}) if part]
                        axis = [size(part, "Array size") for part in sizes]
                        if not axis:
                            raise BootstrapError("Array shape cannot be empty", contents[0])
                    elif contents:
                        rank = size(contents, "Array rank")
                        if rank < 1:
                            raise BootstrapError("Array rank must be positive", contents[0])
                        axis = [None] * rank
                    else:
                        raise BootstrapError("unsupported Array TYPE shape", tokens[pos])
                    pos = end + 1
                extents.extend(axis)
            target, pos = read(pos)
            return Type("array", "[]", target, tuple(extents)), pos
        if token.text == "(":
            end = matching(start, "(", ")")
            inner = parse_type(tokens[start + 1:end], scope, program)
            return inner, end + 1
        if token.kind != "name":
            raise BootstrapError("expected a TYPE", token)
        pos = start + 1
        path_tokens = [token]
        while pos + 1 < len(tokens) and tokens[pos].text in ("\\", ".") and tokens[pos + 1].kind == "name":
            path_tokens.extend(tokens[pos:pos + 2])
            pos += 2
        name = "".join(t.text for t in path_tokens)
        if len(path_tokens) == 1 and name == "lmx":
            return Type("pointer", "lmx", Type("void", "void")), pos
        if len(path_tokens) == 1 and name == "void":
            return Type("void", "void"), pos
        if len(path_tokens) == 1 and name in SCALARS:
            return Type("scalar", name), pos
        if name.startswith("c."):
            if len(path_tokens) != 1 or not re.fullmatch(r"c\.[A-Za-z_][A-Za-z_0-9]*", name):
                raise BootstrapError("a C TYPE must name one C identifier", token)
            return Type("c", name[2:]), pos
        if any(t.text == "." for t in path_tokens):
            raise BootstrapError("declared TYPE paths use a backslash", token)
        target = resolve(scope, "\\".join(_path_parts(path_tokens)), program)
        if isinstance(target, Signature):
            return Type("signature", target.name, target.data), pos
        if isinstance(target, Scope):
            if (program is not None and target in program.c_registry_scopes and target.name in program.c_layouts
                    and program.c_layouts[target.name].scope is target):
                # The record is declared in the layout registry: its physical description is the C record of that name.
                return Type("c", target.name), pos
            return Type("record", "\\".join(target.path), target), pos
        raise BootstrapError(f"{name!r} names a value, not a TYPE", token)

    result, consumed = read(0)
    if consumed != len(tokens):
        raise BootstrapError("unexpected tokens after TYPE", tokens[consumed])
    if deferred:
        raise deferred[0]
    return result


def match_actuals(labels: list[str], count: int, actuals: list[Expr]) -> list[tuple[int, Expr, Token]]:
    """The one pairing of written actuals with formals; the translator, the flow analysis and DATA completion share it.

    A positional actual takes the next position; a named actual takes the position of its label and, when that is the
    next position, advances it, otherwise later positional actuals are refused. An assignment that is not named supply
    writes a place of the receiving call and supplies nothing (semantics 6.1.3): it has no index and leaves the position
    as it is. Returns (index or None, value, token) in the written order; no actual is evaluated here.
    """
    pairs: list[tuple[int | None, Expr, Token]] = []
    used: set[int] = set()
    position: int | None = 0
    for actual in actuals:
        if is_assignment(actual):
            pairs.append((None, actual, actual.token))
            continue
        if actual.kind == "named":
            if actual.value not in labels:
                raise BootstrapError(f"unknown named argument {actual.value!r}", actual.token)
            index = labels.index(str(actual.value))
            value = actual.args[0]
            position = position + 1 if position == index else None
        else:
            if position is None:
                raise BootstrapError("positional actual follows a named actual outside the current position", actual.token)
            index, value = position, actual
            position += 1
        if index >= count:
            raise BootstrapError("too many actual arguments", actual.token)
        if index in used:
            raise BootstrapError("argument supplied twice", actual.token)
        used.add(index)
        pairs.append((index, value, actual.token))
    return pairs


def method_parameters(method: Scope) -> list[Field]:
    return list(method.parent.fields.values()) if method.parent is not None else []


def _reject_receiver(stmt: Statement, scope: Scope | None = None) -> None:
    if single_declaration(stmt.tokens) is not None:
        # `prefix :@@ value` declares a variable called prefix; the spaced
        # colon is not the old receiver head `prefix:`.
        return
    colon = _top_index(stmt.tokens, ":")
    if colon == 1 and stmt.tokens[0].text == "import" and scope is not None and not scope.is_method:
        # LMX_semantics 15.3.2: an `import` record may be stored in DATA; it acts only when reached by the consumer
        return
    if colon == 1 and stmt.tokens[0].text in UNSUPPORTED_RECEIVERS:
        if scope is not None:
            try:
                target = resolve(scope, stmt.tokens[0].text, token=stmt.tokens[0])
            except BootstrapError:
                pass
            else:
                if isinstance(target, (Scope, Field)):
                    return
        raise BootstrapError(f"{stmt.tokens[0].text} is outside the bootstrap subset", stmt.tokens[0])


def code_type_group(stmt: Statement, in_code: bool) -> bool:
    """A CODE block whose head is a system TYPE spelling (`size_t:`, `int:`) is a declaration group, not a member:
    its head names a TYPE (01 section 4). It is the same head that _collect reads through _structure_name, so the
    completion pass and the registration agree on which heads are TYPE heads."""
    return in_code and _structure_name(stmt) in SCALARS


def variable_group(stmt: Statement) -> bool:
    """One predicate for a block whose head names a system TYPE (01 section 4): a variable group when its children are all
    simple declarations (no child heads, no colon), a method group otherwise. A variable group's names are variables of the
    OWNER's frame; the group keeps them for paths (`S\\size_t\\first`). A group holding methods is a method group, as before."""
    if _structure_name(stmt) not in SCALARS or not stmt.children:
        return False
    return all(_structure_name(child) is None and head_colon(child.tokens) is None for child in stmt.children)


def _structure_name(stmt: Statement) -> str | None:
    if len(stmt.tokens) == 2 and stmt.tokens[0].kind == "name" and stmt.tokens[1].text == ":":
        if stmt.tokens[0].text not in CONTROL:
            return _name(stmt.tokens[0])
    return None


def _collect(stmt: Statement, parent: Scope | None, index: int, program: Program) -> Scope:
    name = _structure_name(stmt)
    if name is None:
        _reject_receiver(stmt)
        raise BootstrapError("expected a package or named Structure", stmt.tokens[0])
    path = (name,) if parent is None else parent.path + (name,)
    scope = Scope(name, parent, stmt, path, index=index, statements=list(stmt.children), program=program)
    program.scopes.append(scope)
    program.by_node[id(stmt)] = scope
    if parent is not None:
        # DATA declaration checks follow role discovery. Identically headed
        # Frames can be repeated ordinary calls in an enclosing CODE context.
        parent.children.setdefault(name, scope)
        parent.child_occurrences.setdefault(name, []).append(scope)
    for child in stmt.children:
        if _structure_name(child) is not None:
            _collect(child, scope, child.ordinal, program)
    return scope


def declaration(stmt: Statement, scope: Scope, program: Program | None = None,
                index: int = 0, *, foreign: bool = False) -> Field | None:
    """Return a typed declaration, or None for a non-declaration statement."""
    program = program or scope.program
    colon = head_colon(stmt.tokens)
    if colon is None or colon == 0:
        return None
    if colon == 1 and stmt.tokens[0].text in CONTROL:
        return None
    if _structure_name(stmt) is not None:
        return None
    type_ = parse_type(declaration_type_tokens(stmt.tokens), scope, program)
    if type_.kind == "record":
        raise BootstrapError("a user Structure is not a value declaration TYPE; use lmx or a typed pointer", stmt.tokens[0])
    if stmt.const:
        if foreign:
            raise BootstrapError("a C layout field is not const-qualified in this bootstrap slice", stmt.tokens[0])
        type_ = replace(type_, const=True)
    occurrences = program.head_fields(stmt)
    if not occurrences:
        raise BootstrapError("a typed declaration needs a name", stmt.tokens[colon])
    if len(occurrences) != 1:
        raise BootstrapError("unsupported multiple fields under a TYPE head", stmt.tokens[colon])
    occurrence = occurrences[0]
    expression = occurrence.expression
    if expression is None:
        raise BootstrapError("a nested declaration body is outside the bootstrap subset", occurrence.tokens[0])
    if expression.kind == "name":
        named, init = expression, None
    elif (expression.kind == "binary" and expression.value == ":="
          and expression.args[0].kind == "name"):
        named, init = expression.args[0], expression.args[1]
    else:
        raise BootstrapError("a typed declaration needs a bare name or named initializer", occurrence.tokens[0])
    name = _name(named.token) if foreign else _declared_name(named.token)
    return Field(name, type_, init, scope, occurrence.statement, index, occurrence)


def grouped_declarations(stmt: Statement, scope: Scope, program: Program, index: int = 0,
                         *, foreign: bool = False) -> list[Field]:
    """Candidates in one written TYPE head; the receiving path binds their roles."""
    occurrences = program.head_fields(stmt)
    if len(occurrences) <= 1:
        item = declaration(stmt, scope, program, index, foreign=foreign)
        return [] if item is None else [item]
    colon = head_colon(stmt.tokens)
    if colon is None or colon == 0:
        return []
    type_ = parse_type(declaration_type_tokens(stmt.tokens), scope, program)
    if type_.kind == "record":
        raise BootstrapError("a user Structure is not a value declaration TYPE; use lmx or a typed pointer", stmt.tokens[0])
    if stmt.const:
        if foreign:
            raise BootstrapError("a C layout field is not const-qualified in this bootstrap slice", stmt.tokens[0])
        type_ = replace(type_, const=True)
    result = []
    names = set()
    for occurrence in occurrences:
        expression = occurrence.expression
        if expression is not None and expression.kind == "name":
            named, init = expression, None
        elif (expression is not None and expression.kind == "binary" and expression.value == ":="
              and expression.args[0].kind == "name"):
            named, init = expression.args[0], expression.args[1]
        else:
            raise BootstrapError("unsupported mixed TYPE head", occurrence.tokens[0])
        name = _name(named.token) if foreign else _declared_name(named.token)
        if name in names:
            raise BootstrapError("unsupported repeated name in a TYPE head", named.token)
        names.add(name)
        result.append(Field(name, type_, init, scope, occurrence.statement, index, occurrence))
    return result


def vertical_declaration(stmt: Statement, scope: Scope, program: Program, owner: Scope | None = None) -> Field | None:
    """Bind one simple written field under the current DATA Structure.

    The Structure's head supplies its TYPE through the same type resolver as
    an inline head. Known names retain their binding and are not declarations.
    Grouping and occurrence identity come from the written head, not a new
    Statement. More than one occurrence on this physical line is left to the
    grouped path instead of silently admitting only the first.
    """
    if scope.is_method or head_colon(stmt.tokens) is not None:
        return None
    occurrences = [item for item in program.head_fields(scope.node) if item.statement is stmt]
    if len(occurrences) != 1:
        return None
    occurrence = occurrences[0]
    expression = occurrence.expression
    if expression is None:
        return None
    if expression.kind == "name":
        named, init = expression, None
    elif (expression.kind == "binary" and expression.value == ":="
          and expression.args[0].kind == "name"):
        named, init = expression.args[0], expression.args[1]
    else:
        return None
    head_tokens = scope.node.tokens[:head_colon(scope.node.tokens)]
    if not head_tokens or (head_tokens[0].text not in SCALARS
                           and head_tokens[0].text not in ("@", "[", "lmx")):
        return None  # Ordinary user Structures never declare unknown atoms.
    name = _name(named.token)
    target = declaration_target(scope, name, program, named.token,
                                initialized=init is not None, owner=scope.parent or scope)
    if target is not None:
        if init is None:
            raise BootstrapError(f"duplicate declaration {name!r}", named.token)
        if not isinstance(target, Field):
            raise BootstrapError("unsupported write to a non-field DATA target", named.token)
        program.data_head_writes[(id(occurrence.owner), occurrence.ordinal)] = (target, expression)
        return None
    name = _declared_name(named.token)
    head = head_colon(scope.node.tokens)
    if head is None or head == 0:
        return None
    try:
        type_ = parse_type(scope.node.tokens[:head], scope.parent or scope, program)
    except SizeError:
        raise
    except BootstrapError:
        return None
    return Field(name, type_, init, owner or scope, stmt, occurrence.ordinal, occurrence)


def _bind_variable_group(group: Scope, owner: Scope, program: Program) -> None:
    """Bind the names of a variable group as fields of its owner, in the written order of the group (variable_group)."""
    for child in group.statements:
        writes = len(program.data_head_writes)
        item = vertical_declaration(child, group, program, owner=owner)
        if item is None:
            if len(program.data_head_writes) > writes:
                # An initialized child naming a place the owner already has is a write to it, not a new field.
                continue
            raise BootstrapError("a variable TYPE group takes simple declarations of its names", child.tokens[0])
        if item.name in owner.fields:
            raise BootstrapError(f"duplicate declaration {item.name!r}", child.tokens[0])
        owner.fields[item.name] = item
        # The group's names stay visible in the owner's namespace as before (lexical_fields); the group keeps the same
        # Field for paths (S\size_t\first); the Field's scope is the owner's frame.
        owner.lexical_fields[item.name] = item
        group.fields[item.name] = item
        program.fields_by_node[id(child)] = item
        program.record_field_occurrence(item)


def inline_data_group(stmt: Statement, scope: Scope, program: Program, index: int) -> bool:
    """Bind multiple written DATA fields, leaving known places to the shared write path.

    Until that path can execute a mixed group, refuse one explicitly instead
    of treating an existing place as a fresh declaration.
    """
    occurrences = program.head_fields(stmt)
    if len(occurrences) <= 1:
        return False
    colon = head_colon(stmt.tokens)
    type_ = parse_type(declaration_type_tokens(stmt.tokens), scope, program)
    if type_.kind == "record":
        raise BootstrapError("a user Structure is not a value declaration TYPE; use lmx or a typed pointer", stmt.tokens[0])
    if stmt.const:
        type_ = replace(type_, const=True)
    pending = []
    pending_by_name = {}
    writes = []
    for occurrence in occurrences:
        expression = occurrence.expression
        if expression is not None and expression.kind == "name":
            named, init = expression, None
        elif (expression is not None and expression.kind == "binary" and expression.value == ":="
              and expression.args[0].kind == "name"):
            named, init = expression.args[0], expression.args[1]
        else:
            raise BootstrapError("unsupported mixed DATA head requires the ordinary binding path", occurrence.tokens[0])
        name = _name(named.token)
        target = pending_by_name.get(name)
        if target is None:
            target = declaration_target(scope, name, program, named.token, initialized=init is not None)
        if target is not None:
            if init is None or not isinstance(target, Field):
                raise BootstrapError("unsupported known value in a DATA head", named.token)
            writes.append((occurrence, target, expression))
            continue
        name = _declared_name(named.token)
        item = Field(name, type_, init, scope, occurrence.statement, index, occurrence)
        pending.append(item)
        pending_by_name[name] = item
    for item in pending:
        scope.fields[item.name] = item
        program.record_field_occurrence(item)
    if pending:
        program.fields_by_node[id(stmt)] = pending[0]
    for occurrence, target, expression in writes:
        program.data_head_writes[(id(occurrence.owner), occurrence.ordinal)] = (target, expression)
    program.data_head_groups.add(id(stmt))
    return True


def bind_simple_graph_places(program: Program) -> None:
    """Lay out complete simple heads of bound declarations and retained writes.

    Every admitted occurrence has one slot in this bounded Structure layout.
    A written ordinal identifies the occurrence; the resulting PhysicalPlace
    describes its slot and its original containing Structure.
    """
    owners = ({owner for owner, _ in program.fields_by_occurrence}
              | {owner for owner, _ in program.data_head_writes}
              | {owner for owner, _ in program.code_head_writes})

    def fields_for(head: Statement):
        if id(head) not in owners:
            return None
        result = []
        for occurrence in program.head_fields(head):
            key = (id(head), occurrence.ordinal)
            item = program.fields_by_occurrence.get(key)
            write = program.data_head_writes.get(key) or program.code_head_writes.get(key)
            if (item is None) == (write is None):
                return None
            result.append((occurrence, item))
        return result or None

    places = {}
    bound_fields = []
    owners_layout = {}

    def assign(head: Statement, layout, owner: Scope, container_slot: int | None):
        for slot, (occurrence, item) in enumerate(layout):
            place = PhysicalPlace(owner, container_slot, slot)
            places[(id(head), occurrence.ordinal)] = place
            if item is not None:
                bound_fields.append((item, place))

    for scope in program.scopes:
        vertical = fields_for(scope.node)
        if vertical is not None and all(occurrence.statement is not scope.node for occurrence, _ in vertical):
            assign(scope.node, vertical, scope, None)
        body = scope.node.children if scope.node.written_children is None else scope.node.written_children
        cursor = 0
        spans = {}
        contains_qualified = False
        for head in body:
            inline = None if id(head) in program.by_node else fields_for(head)
            head_body = head.children if head.written_children is None else head.written_children
            direct_statements = {id(head), *(id(statement) for statement in head_body)}
            direct = inline is not None and all(id(occurrence.statement) in direct_statements for occurrence, _ in inline)
            code_local = False
            if direct and scope.is_method:
                steps = program.code_head_steps.get(id(head), ())
                code_local = (len(steps) == len(inline) and all(
                    kind == 'field' and field is item and field.scope is scope
                    and field.type.kind == 'pointer' and expression is field.init
                    for (occurrence, item), (kind, field, expression) in zip(inline, steps)))
            single = single_declaration(head.tokens) is not None
            qualified = qualified_type_head(head) if not single and direct and (not scope.is_method or code_local) else None
            width = 3 if qualified is not None else 1
            contains_qualified |= qualified is not None
            spans[id(head)] = PhysicalSpan(cursor, width, qualified)
            if direct and single:
                occurrence, item = inline[0]
                place = PhysicalPlace(scope, None, cursor)
                places[(id(head), occurrence.ordinal)] = place
                if item is not None:
                    bound_fields.append((item, place))
            elif direct:
                assign(head, inline, scope, cursor + width - 1)
            cursor += width
        owners_layout[id(scope)] = OwnerLayout(cursor, MappingProxyType(spans), contains_qualified)

    # Construct all allocating containers before publishing any place.
    completed_places = dict(program.head_occurrence_places)
    completed_places.update(places)
    completed_owners = MappingProxyType(owners_layout)
    program.head_occurrence_places = completed_places
    for item, place in bound_fields:
        item.physical_place = place
    program.owner_layouts = completed_owners


def string_pointer_record(type_: Type, init: Expr) -> bool:
    """A pointer declared with a string literal of its own element TYPE is a record to the char array in the arena that
    holds the string (the author, 8 December: the array's length is fixed, [n]char, and its contents are writable). Another
    element TYPE is not admitted: the declaration keeps its tree, and the translator refuses the string."""
    node = bare(init)
    if node.kind != "string" or type_.kind != "pointer" or not isinstance(type_.target, Type):
        return False
    element = "wchar_t" if node.value.startswith("L") else "char"
    return type_.target.kind == "scalar" and type_.target.name == element


def _c_layout_receiver(stmt: Statement) -> bool:
    return "".join(token.text for token in stmt.tokens) in ("sys\\c\\layout:", "sys.c\\layout:", "sys.c.layout:")


def _c_tls_receiver(stmt: Statement) -> bool:
    return "".join(token.text for token in stmt.tokens) in ("sys\\c\\tls:", "sys.c\\tls:", "sys.c.tls:")


def _prepare_c_tls(program: Program, root: Scope) -> None:
    if root.name != "tls" or root.children:
        raise BootstrapError("sys\\c\\tls: takes one tls group of scalar or native pointer fields", root.node.tokens[0])
    for index, stmt in enumerate(root.statements):
        item = declaration(stmt, root, program, index)
        if item is None or item.type.kind not in ("scalar", "pointer") or item.type.const:
            raise BootstrapError("a C TLS field needs a scalar or native pointer TYPE", stmt.tokens[0])
        if (item.type.kind == "pointer" and isinstance(item.type.target, Type)
                and item.type.target.kind not in ("void", "scalar", "c", "pointer")):
            raise BootstrapError("C TLS does not capture an LMX DATA place", stmt.tokens[0])
        if item.init is None or item.init.kind != "number" or item.init.value != "0":
            raise BootstrapError("a bootstrap C TLS field has the explicit zero initializer", stmt.tokens[0])
        if item.name in program.c_tls or not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", item.name):
            raise BootstrapError("a C TLS field needs a unique C identifier", stmt.tokens[0])
        root.fields[item.name] = item
        program.c_tls[item.name] = item
        program.fields_by_node[id(stmt)] = item
        program.record_field_occurrence(item)


def _c_identifier(name: str, token: Token) -> None:
    keywords = {"auto", "break", "case", "char", "const", "continue", "default", "do",
                "double", "else", "enum", "extern", "float", "for", "goto", "if", "inline",
                "int", "long", "register", "restrict", "return", "short", "signed", "sizeof",
                "static", "struct", "switch", "typedef", "union", "unsigned", "void", "volatile",
                "while", "_Bool", "_Complex", "_Imaginary"}
    if not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", name) or name in keywords:
        raise BootstrapError(f"{name!r} is not a C99 identifier", token)


def _prepare_c_layouts(program: Program) -> None:
    """Read the existing layout receiver's C facts in written field order."""
    def native(typ: Type, token: Token) -> Type:
        if typ.kind == "pointer" and isinstance(typ.target, Type):
            return Type("pointer", "@", native(typ.target, token))
        if typ.kind == "record" and typ.target in program.c_registry_scopes:
            return Type("c", typ.target.name)
        if typ.kind in ("scalar", "c", "void"):
            return typ
        raise BootstrapError("bootstrap C layouts take scalar, pointer and described C layout fields", token)

    for description in program.c_layouts.values():
        scope = description.scope
        _c_identifier(description.name, scope.node.tokens[0])
        seen = set()
        header = scope.statements[0] if scope.statements and _is_statement(scope.statements[0], "foreign") else None
        if header is not None:
            description.header = _foreign_header(header)
            if description.header not in program.includes:
                program.includes.append(description.header)
        scalars = [stmt for stmt in scope.statements if _is_statement(stmt, "scalar")]
        if scalars:
            if description.header is None or len(scope.statements) != 2 or scalars[0] is not scope.statements[1]:
                raise BootstrapError("scalar: is the only statement after foreign: in a foreign record",
                                     scalars[0].tokens[0])
            description.scalar = _foreign_scalar(scalars[0])
            continue
        if not [stmt for stmt in scope.statements if stmt is not header]:
            raise BootstrapError("a C99 layout needs at least one field", scope.node.tokens[0])
        for index, stmt in enumerate(scope.statements):
            if stmt is header:
                continue
            fields = grouped_declarations(stmt, scope, program, index, foreign=True)
            if not fields:
                raise BootstrapError("a C layout field is a typed declaration without an initializer", stmt.tokens[0])
            for item in fields:
                token = item.occurrence.tokens[0]
                if item.init is not None:
                    raise BootstrapError("a C layout field is a typed declaration without an initializer", token)
                _c_identifier(item.name, token)
                if item.name in seen:
                    raise BootstrapError(f"duplicate C field {item.name!r}", token)
                seen.add(item.name)
                item.type = native(item.type, token)
                if item.type.kind == "void":
                    raise BootstrapError("a C layout field cannot have type void", token)
                description.fields.append(item)
                # Native layout metadata does not replace source occurrences.
                scope.fields[item.name] = item
                program.fields_by_node.setdefault(id(item.node), item)
                program.record_field_occurrence(item)
        if description.header is not None and not description.fields:
            raise BootstrapError("a foreign record names its scalar: or its fields", scope.node.tokens[0])

    done, active = set(), []
    def visit(name: str) -> None:
        if name in done:
            return
        if name in active:
            raise BootstrapError("by-value C layout cycle: " + " -> ".join(active + [name]),
                                 program.c_layouts[name].scope.node.tokens[0])
        active.append(name)
        for item in program.c_layouts[name].fields:
            typ = item.type
            if typ.kind == "c":
                if typ.name not in program.c_layouts:
                    raise BootstrapError("by-value C layout fields need a described layout", item.node.tokens[0])
                visit(typ.name)
        active.pop()
        done.add(name)
    for name in program.c_layouts:
        visit(name)


# The integer TYPEs that a foreign scalar record may state (L1_spec 21). Their size is the data model's and C checks it; their
# sign is checked too: (T)-1 < (T)0 for the signed ones, (T)-1 > (T)0 for the unsigned ones. char and wchar_t are not among them,
# since their signedness belongs to the target and not to their name. The receiver of phase C admits the same names
# (kernel/l1_receivers.lm2, scalar_check).
SIGNED_SCALARS = frozenset({"schar", "sbyte", "short", "int", "long", "longlong", "ssize_t", "ptrdiff_t", "intptr_t",
                            "int8_t", "int16_t", "int32_t", "int64_t"})
UNSIGNED_SCALARS = frozenset({"uchar", "byte", "ushort", "uint", "ulong", "ulonglong", "size_t", "uintptr_t",
                              "uint8_t", "uint16_t", "uint32_t", "uint64_t"})


def _is_statement(stmt: Statement, word: str) -> bool:
    """A statement written `word: ...` at its head, such as the foreign: header of a foreign record."""
    return bool(stmt.tokens) and stmt.tokens[0].text == word and head_colon(stmt.tokens) == 1


def _foreign_header(stmt: Statement) -> str:
    """The header of `foreign: "<time.h>"`: one header in angle brackets, which the program includes."""
    tokens = stmt.tokens
    text = tokens[2].text if len(tokens) == 3 and tokens[2].kind == "string" else ""
    header = text[1:-1] if text[:1] == '"' and text[-1:] == '"' else text
    if stmt.children or len(header) < 3 or not (header.startswith("<") and header.endswith(">")):
        raise BootstrapError('foreign: takes one header in angle brackets, as foreign: "<time.h>"', tokens[0])
    return header


def _foreign_scalar(stmt: Statement) -> Type:
    """The integer TYPE of `scalar: longlong` or `scalar: uint`: the fact that the C compiler checks for a foreign record."""
    tokens = stmt.tokens
    if (stmt.children or len(tokens) != 3 or tokens[2].kind != "name"
            or tokens[2].text not in SIGNED_SCALARS | UNSIGNED_SCALARS):
        raise BootstrapError("scalar: names one signed or unsigned integer TYPE of the data model, such as longlong or uint, "
                             "not char, wchar_t, a floating TYPE or bool", tokens[0])
    return Type("scalar", tokens[2].text)


def _expr_path(expr: Expr) -> str | None:
    if expr.kind == "name":
        return _name(expr.token) if expr.token is not None else str(expr.value)
    if expr.kind == "path" and expr.args and expr.token is not None and expr.token.text in ("\\", "."):
        base = _expr_path(expr.args[0])
        return standard_path(base + expr.token.text + str(expr.value)) if base is not None else None
    if expr.kind == "unary" and expr.value == "@" and expr.args:
        return _expr_path(bare(expr.args[0]))     # the parentheses of `@(p\field)` only delimit the operand
    return None


def _formed_references(expr: Expr, scope: Scope, program: Program) -> None:
    """Record every Scope whose reference an expression forms with `@` (H16)."""
    if expr.kind == "unary" and expr.value == "@" and expr.args:
        path = _expr_path(bare(expr.args[0]))
        if path is not None:
            try:
                target = resolve(scope, path)
            except BootstrapError:
                target = None
            if isinstance(target, Scope):
                program.formed.add(target)
    for argument in expr.args:
        _formed_references(argument, scope, program)


class BatchUnsupported(Exception):
    """The program needs a role that depends on the entry: the batch mode does not analyse it once, a single-entry run does."""


def mark_method(caller: Scope, target: Scope, token) -> None:
    """Give a named block the method role within the remaining bootstrap role model."""
    program = caller.program
    if program is not None and program.record is not None:
        # recorded, not marked: every block that holds CODE is a method already, and a mark that would give the role to another
        # block is one that only the entries reaching the caller would make
        program.record.edge(caller, target)
        if not target.is_method:
            raise BatchUnsupported("a block without CODE is given the method role by its caller: " + "\\".join(target.path))
        return
    if program is not None and caller in program.code_only and not target.is_method:
        raise BootstrapError("bootstrap role discovery is unsupported for an unreached CODE call to an unclassified block: " + "\\".join(target.path),
                             token)
    target.is_method = True


def _mark_call_node(expr: Expr, scope: Scope, mark: bool = True) -> None:
    """Resolve only this expression's call target, without walking children."""
    if expr.kind == "call" and expr.args:
        # the code of every block is walked here, reached or not: an actual that is no expression is refused now unless
        # an operator may read it as a TYPE
        from semantic import operator_callee
        if len(expr.args) > 1 and expr.args[1].kind == "unread" and operator_callee(bare(expr.args[0])) is None:
            raise expr.args[1].value
        path = _expr_path(bare(expr.args[0]))
        if path is not None:
            try:
                target = resolve(scope, path)
            except BootstrapError:
                if path in UNSUPPORTED_RECEIVERS or path in UNSUPPORTED_OPERATORS:
                    raise BootstrapError(f"{path} is outside the bootstrap subset", expr.token)
            else:
                _record_call(scope, bare(expr.args[0]), path, target)
                if isinstance(target, Scope):
                    if target.program is not None and target in target.program.c_registry_scopes:
                        raise BootstrapError("C layout facts are not executable methods in this bootstrap slice", expr.token)
                    if mark:
                        mark_method(scope, target, expr.token)


def _mark_calls(expr: Expr, scope: Scope, mark: bool = True) -> None:
    """Resolve calls recursively for consumers that do not already walk the expression."""
    _mark_call_node(expr, scope, mark)
    for arg in expr.args:
        _mark_calls(arg, scope, mark)


def _record_call(scope: Scope, callee: Expr, path: str, target) -> None:
    """Record the callee occurrence of a call already resolved by _mark_calls (H11).

    The same record_resolution call the lexical resolver makes for an occurrence, with the target this pass
    just resolved: one resolution per call site, no second resolve. Recording changes nothing that is
    accepted or emitted; the catalogue reads the records.
    """
    program = scope.program
    if program is not None and callee.token is not None:
        program.record_resolution(callee.token, path, target)


def _validate_block(statements: list[Statement], scope: Scope, program: Program,
                    *, direct: bool, known_locals: dict[str, Field] | None = None) -> None:
    declarations: set[str] = set()
    visible_locals = dict(known_locals or {})
    consumed_data = any(child.is_method for child in scope.children.values())
    for index, stmt in enumerate(statements):
        if id(stmt) not in program.by_node and (scope.is_method or consumed_data):
            _reject_receiver(stmt, scope)
        if (id(stmt) in program.by_node or id(stmt) in program.semantic_closers
                or id(stmt) in program.data_forms or _top_index(stmt.tokens, "::") is not None):
            continue
        if id(stmt) in program.code_calls:
            _mark_calls(program.code_calls[id(stmt)], scope, mark=False)
            continue
        if id(stmt) in program.data_head_groups:
            for occurrence in program.head_fields(stmt):
                item = program.fields_by_occurrence.get((id(stmt), occurrence.ordinal))
                if item is not None and item.init is not None:
                    _mark_calls(item.init, scope, mark=False)
                write = program.data_head_writes.get((id(stmt), occurrence.ordinal))
                if write is not None:
                    _mark_calls(write[1], scope, mark=False)
            continue
        colon = head_colon(stmt.tokens)
        head = stmt.tokens[0].text if stmt.tokens else ""
        if colon == 1 and head == "return":
            if not scope.is_method:
                continue
            expr = program.statement_expression(stmt)
        elif colon == 1 and head in ("if", "while", "else"):
            condition = stmt.tokens[2:]
            if head == "else" and condition:
                raise BootstrapError("else takes a block, not an argument", condition[0])
            expr = program.statement_expression(stmt)
            if head != "else" and expr is None:
                raise BootstrapError(f"{head} needs a condition", stmt.tokens[0])
        elif colon is not None:
            if scope.is_method:
                fields = grouped_declarations(stmt, scope, program, index)
                steps = []
                for item in fields:
                    occurrence = item.occurrence
                    existing = visible_locals.get(item.name)
                    if single_declaration(stmt.tokens) is not None and existing is not None:
                        raise BootstrapError("repeated declarations require occurrence addressing outside the bootstrap subset", stmt.tokens[0])
                    if existing is None and single_declaration(stmt.tokens) is None:
                        existing = declaration_target(scope, item.name, program, occurrence.tokens[0],
                                                      initialized=item.init is not None)
                    if existing is not None:
                        if item.init is None or not isinstance(existing, Field):
                            raise BootstrapError("unsupported known value in a CODE TYPE head", occurrence.tokens[0])
                        steps.append(("write", existing, occurrence.expression))
                        program.code_head_writes[(id(occurrence.owner), occurrence.ordinal)] = (existing, occurrence.expression)
                        _mark_calls(occurrence.expression, scope, mark=False)
                    else:
                        declarations.add(item.name)
                        visible_locals[item.name] = item
                        program.record_field_occurrence(item)
                        steps.append(("field", item, item.init))
                        if item.init is not None:
                            _mark_calls(item.init, scope, mark=False)
                program.code_head_groups.add(id(stmt))
                program.code_head_steps[id(stmt)] = tuple(steps)
                first = next((item for kind, item, _ in steps if kind == "field"), None)
                if first is not None:
                    program.fields_by_node[id(stmt)] = first
                continue
            item = program.fields_by_node.get(id(stmt)) or declaration(stmt, scope, program, index)
            if item is None:
                raise BootstrapError("unsupported statement receiver", stmt.tokens[0])
            if item.name in declarations:
                raise BootstrapError(f"duplicate declaration {item.name!r}", stmt.tokens[0])
            declarations.add(item.name)
            program.fields_by_node[id(stmt)] = item
            program.record_field_occurrence(item)
            if scope.is_method:
                visible_locals[item.name] = item
            expr = item.init
        else:
            expr = program.statement_expression(stmt)
        if expr is not None:
            _mark_calls(expr, scope, mark=False)
        if stmt.children:
            _validate_block(stmt.children, scope, program, direct=False, known_locals=visible_locals)


def _os_branch_name(branch: Statement) -> str:
    tokens = branch.tokens
    if len(tokens) != 2 or tokens[1].text != ":" or tokens[0].kind != "name" or branch.trailers:
        raise BootstrapError("an os branch is a platform name followed by a colon", tokens[0] if tokens else None)
    return tokens[0].text


def select_os(statements: list[Statement], target_os: str | None, source: str,
              observed_branches: set[str] | None = None) -> list[Statement]:
    """Replace every `os:` receiver by the contents of the one branch chosen for the target.

    The branch named like the target platform wins, otherwise `default`. Branches that are not chosen are
    dropped here, before binding, type checking, dependency collection and C emission, so their names,
    headers and bodies need nothing from the chosen variant. The target is an explicit input of the
    translation; the host that runs this translator never decides it.
    """.replace('\"', '"')
    selected: list[Statement] = []
    for stmt in statements:
        tokens = stmt.tokens
        if len(tokens) == 2 and tokens[0].text == "os" and tokens[1].text == ":":
            if target_os is None:
                raise BootstrapError("os needs an explicit target platform (targetOs)", tokens[0])
            branches: dict[str, Statement] = {}
            for branch in stmt.children:
                name = _os_branch_name(branch)
                if name in branches:
                    raise BootstrapError(f"duplicate os branch {name!r}", branch.tokens[0])
                branches[name] = branch
            if observed_branches is not None:
                observed_branches.update(branches)
            chosen = branches.get(target_os) or branches.get("default")
            if chosen is not None:
                selected.extend(select_os(chosen.children, target_os, source, observed_branches))
            continue
        stmt.children = select_os(stmt.children, target_os, source, observed_branches)
        selected.append(stmt)
    return selected


def _argument_statements(stmt: Statement, segments: list[list[Token]]) -> list[Statement]:
    """The arguments of a one-line modifier as statements of their own."""
    if not segments or any(not segment for segment in segments):
        raise BootstrapError("const: needs a declaration at each position", stmt.tokens[0])
    arguments = [Statement(segment, [], stmt.source, segment[0].line, segment[0].column, stmt.raw, level=stmt.level,
                           block=stmt.block) for segment in segments]
    for argument in arguments:
        canonical_declaration(argument)
    return arguments


def _const_arguments(stmt: Statement) -> list[Statement] | None:
    """The written arguments of a const: statement; None where stmt is not one.

    Semantics 9.3.4: the modifier applies to each argument in order. The arguments are the fields of its body as grammar
    2.3 divides them: const: D; E and const(D; E) give two, as a block of declarations under const: does.
    """
    texts = [token.text for token in stmt.tokens[:2]]
    if len(texts) < 2 or texts[0] != "const" or texts[1] not in (":", "("):
        return None
    if texts[1] == "(":
        end = closing(stmt.tokens, 1)
        if end != len(stmt.tokens) - 1 or stmt.children:
            raise BootstrapError("const(...) is a whole statement of declarations", stmt.tokens[0])
        return _argument_statements(stmt, [part for part, _ in region_segments(stmt.tokens[2:end])])
    if len(stmt.tokens) == 2:
        if not stmt.children:
            raise BootstrapError("const: needs a declaration", stmt.tokens[0])
        return stmt.children
    if stmt.children:
        raise BootstrapError("a nested declaration body is outside the bootstrap subset", stmt.tokens[0])
    segments, end = short_body(stmt.tokens, 2)
    if end < len(stmt.tokens) - 1:
        raise BootstrapError("a statement of several segments is outside the bootstrap subset", stmt.tokens[end + 1])
    return _argument_statements(stmt, segments)


def _qualify(stmt: Statement) -> list[Statement] | None:
    """The declarations a const: statement qualifies, marked, through a nested const:; None where it is not one."""
    arguments = _const_arguments(stmt)
    if arguments is None:
        return None
    declarations: list[Statement] = []
    for argument in arguments:
        nested = _qualify(argument)
        if nested is not None:
            declarations.extend(nested)
            continue
        first = argument.tokens[0]
        colon = head_colon(argument.tokens)
        if colon == 1 and first.text in UNSUPPORTED_RECEIVERS:
            raise BootstrapError(f"{first.text} is outside the bootstrap subset", first)
        if (not colon or first.text in CONTROL or argument.children or _structure_name(argument) is not None
                or _top_index(argument.tokens, "::") is not None):
            raise BootstrapError("const: qualifies typed declarations in this bootstrap slice", first)
        argument.const = True
        declarations.append(argument)
    return declarations


def expand_const(statements: list[Statement]) -> list[Statement]:
    """The analysed view of a written list: each const: gives way to the declarations it qualifies.

    A statement keeps its written position (ordinal) and a changed body keeps the written one (written_children): the
    clean graph is built from what is written.
    """
    analysed: list[Statement] = []
    changed = False
    for position, stmt in enumerate(statements):
        if stmt.children:
            body = expand_const(stmt.children)
            if body is not stmt.children:
                stmt.written_children, stmt.children = stmt.children, body
        declarations = _qualify(stmt)
        if declarations is None:
            stmt.ordinal = position
            analysed.append(stmt)
            continue
        changed = True
        for item in declarations:
            item.ordinal = position
        analysed.extend(declarations)
    return analysed if changed else statements


def analyze(sources: list[tuple[str, str]], *, abi: NumericABI, entry: str | None = None,
            target_os: str | None = None, record: Any = None,
            source_raw_hashes: dict[str, str] | None = None) -> Program:
    program = Program(abi, target_os=target_os)
    program.source_raw_hashes = dict(source_raw_hashes) if source_raw_hashes is not None else None
    program.record = record
    roots_by_name: dict[str, Scope] = {}
    for path, text in sources:
        path = str(path)
        if path in program.source_texts:
            raise BootstrapError(f"duplicate source input {path!r}", source=path)
        program.files.append(path)
        program.source_texts[path] = text
        comments: list = []
        statements = expand_const(select_os(parse_source(text, path, comments=comments), target_os, path, program.os_branches))
        program.source_comments[path] = comments
        program.source_statements[path] = statements
        receivers = [stmt for stmt in statements if _c_layout_receiver(stmt)]
        tls_receivers = [stmt for stmt in statements if _c_tls_receiver(stmt)]
        if len(receivers) + len(tls_receivers) > 1 or any(stmt.children for stmt in receivers + tls_receivers):
            raise BootstrapError("a C registry has one argument-free sys\\c\\layout: or sys\\c\\tls: receiver", source=path)
        roots: list[Scope] = []
        for index, stmt in enumerate(statements):
            if len(stmt.tokens) >= 2 and stmt.tokens[0].text == "include" and stmt.tokens[1].text == ":":
                if roots or stmt.children or len(stmt.tokens) != 3 or stmt.tokens[2].kind != "string":
                    raise BootstrapError("include needs one header literal above the package", stmt.tokens[0])
                literal = stmt.tokens[2].text
                if not literal.startswith('"') or "\\" in literal:
                    raise BootstrapError("include needs a plain header literal", stmt.tokens[2])
                header = literal[1:-1]
                if not header or any(ch in header for ch in ('\n', '\r', '"', '\0')):
                    raise BootstrapError("invalid header name", stmt.tokens[2])
                if header not in program.includes:
                    program.includes.append(header)
                continue
            if _c_layout_receiver(stmt) or _c_tls_receiver(stmt):
                continue
            if len(stmt.tokens) > 2 and [t.text for t in stmt.tokens[:2]] == ["end", ":"]:
                # A root DATA Frame stays in the source graph. No parser
                # matching or execution is inferred from its head's spelling.
                program.data_forms.add(id(stmt))
                continue
            root = _collect(stmt, None, index, program)
            if root.name in roots_by_name:
                raise BootstrapError(f"duplicate package {root.name!r}", stmt.tokens[0])
            roots_by_name[root.name] = root
            roots.append(root)
            program.roots.append(root)
        if len(roots) != 1:
            raise BootstrapError("each bootstrap input needs one top-level package Structure", source=path)
        if receivers:
            root = roots[0]
            if root.name != "layout" or len(root.children) != len(root.statements):
                raise BootstrapError("sys\\c\\layout: takes a registry containing the layout group", source=path)
            if not root.children:
                raise BootstrapError("a C layout registry needs a layout description", source=path)
            for scope in program.scopes:
                if scope.node.source == path:
                    program.c_registry_scopes.add(scope)
            for scope in root.children.values():
                if scope.name in program.c_layouts:
                    raise BootstrapError(f"duplicate C layout {scope.name!r}", scope.node.tokens[0])
                program.c_layouts[scope.name] = CLayout(scope.name, scope)
        if tls_receivers:
            for scope in program.scopes:
                if scope.node.source == path:
                    program.c_registry_scopes.add(scope)
            _prepare_c_tls(program, roots[0])

    if program.source_raw_hashes is not None and set(program.source_raw_hashes) != set(program.source_texts):
        raise BootstrapError('raw source evidence does not match the parsed closure')
    _prepare_c_layouts(program)

    # Signatures refer to already collected scopes, including a later package.
    for scope in program.scopes:
        if scope in program.c_registry_scopes:
            continue
        for stmt in scope.statements:
            sep = _top_index(stmt.tokens, "::")
            if sep is None:
                continue
            if sep != 1 or stmt.children:
                raise BootstrapError("a signature needs Name :: DATA", stmt.tokens[0])
            name = _declared_name(stmt.tokens[0])
            if _member(scope, name) is not None:
                raise BootstrapError(f"duplicate declaration {name!r}", stmt.tokens[0])
            target = resolve(scope, "\\".join(_path_parts(stmt.tokens[sep + 1:])), program)
            if not isinstance(target, Scope):
                raise BootstrapError("signature DATA must name a Structure", stmt.tokens[sep])
            signature = Signature(name, target, scope, stmt)
            scope.signatures[name] = signature
            program.signatures["\\".join(scope.path + (name,))] = signature

    from completion import prepare_roles
    prepare_roles(program, entry)

    for scope in program.scopes:
        if scope.parent is not None and not scope.parent.is_method and not scope.is_method and variable_group(scope.node):
            scope.variable = True

    for scope in program.scopes:
        _declared_name(scope.node.tokens[0])

    for scope in program.scopes:
        if scope in program.c_registry_scopes or scope.is_method or scope.variable:
            continue
        for index, stmt in enumerate(scope.statements):
            # A variable group's names join the owner's fields where the group is written, so they keep their written order
            # among the owner's formals (method_parameters).
            child = program.by_node.get(id(stmt))
            if child is not None and child.variable and child.parent is scope:
                _bind_variable_group(child, scope, program)
                continue
            if (id(stmt) in program.by_node or id(stmt) in program.semantic_closers
                    or id(stmt) in program.data_forms or id(stmt) in program.code_calls
                    or _top_index(stmt.tokens, "::") is not None):
                continue
            if stmt in scope.node.children:
                index = stmt.ordinal
            colon = head_colon(stmt.tokens)
            head = stmt.tokens[0].text
            if colon is None and not scope.is_method:
                item = vertical_declaration(stmt, scope, program)
                if item is not None:
                    if scope.parent is not None and item.type.kind != "scalar":
                        raise BootstrapError("unsupported non-primitive TYPE receiver binding", stmt.tokens[0])
                    scope.fields[item.name] = item
                    # A statically resolved primitive TYPE receiver contributes
                    # its declared places to the enclosing call namespace.
                    # Other receiver TYPEs need the general binding walk.
                    if item.type.kind == "scalar" and scope.parent is not None:
                        scope.parent.lexical_fields[item.name] = item
                    program.fields_by_node[id(stmt)] = item
                    program.record_field_occurrence(item)
                    continue
            if colon == 1 and head == "return":
                if scope.is_method:
                    continue
                try:
                    result = parse_type(stmt.tokens[2:], scope, program)
                except SizeError:
                    raise
                except BootstrapError:
                    program.data_forms.add(id(stmt))
                else:
                    if scope.result is not None:
                        raise BootstrapError("duplicate return declaration", stmt.tokens[0])
                    scope.result = result
                continue
            if colon == 1 and head in CONTROL:
                if not scope.is_method:
                    program.data_forms.add(id(stmt))
                continue
            if not scope.is_method and colon is not None and not stmt.const:
                try:
                    parse_type(declaration_type_tokens(stmt.tokens), scope, program)
                except SizeError:
                    raise
                except BootstrapError:
                    # An uninterpreted DATA Frame has no declaration contract.
                    # Once its head is a supported TYPE, every declaration
                    # error (including protected names) must still be reported.
                    program.data_forms.add(id(stmt))
                    continue
            if not scope.is_method and colon is not None and inline_data_group(stmt, scope, program, index):
                continue
            if scope.is_method and colon is not None and len(program.head_fields(stmt)) > 1:
                # The executable block pass binds its local occurrences in
                # lexical order; they are not DATA fields of the Scope.
                continue
            item = declaration(stmt, scope, program, index)
            if item is None:
                if not scope.is_method:
                    program.data_forms.add(id(stmt))
                continue
            existing = _member(scope, item.name)
            if existing is not None and single_declaration(stmt.tokens) is not None:
                raise BootstrapError("repeated declarations require occurrence addressing outside the bootstrap subset", stmt.tokens[0])
            if existing is None and not scope.is_method and single_declaration(stmt.tokens) is None:
                existing = declaration_target(scope, item.name, program, item.occurrence.tokens[0],
                                              initialized=item.init is not None)
            if existing is not None:
                if item.init is not None and not scope.is_method:
                    if not isinstance(existing, Field):
                        raise BootstrapError("unsupported write to a non-field DATA target", item.occurrence.tokens[0])
                    occurrence = item.occurrence
                    program.data_head_writes[(id(occurrence.owner), occurrence.ordinal)] = (existing, occurrence.expression)
                    program.data_head_groups.add(id(stmt))
                    continue
                raise BootstrapError(f"duplicate declaration {item.name!r}", stmt.tokens[0])
            scope.fields[item.name] = item
            program.fields_by_node[id(stmt)] = item
            program.record_field_occurrence(item)

    for scope in program.scopes:
        if scope in program.c_registry_scopes:
            continue
        _validate_block(scope.statements, scope, program, direct=True)
        for item in scope.fields.values():
            if item.type.kind == "pointer" and isinstance(item.type.target, Type) and item.type.target.kind == "signature" and item.init is not None:
                path = _expr_path(item.init)
                if path is not None:
                    target = resolve(scope, path)
                    if isinstance(target, Scope):
                        program.formed.add(target)
            if item.init is not None:
                _formed_references(item.init, scope, program)

    bind_simple_graph_places(program)

    for scope in program.scopes:
        if scope.is_method:
            if scope.children or scope.signatures:
                raise BootstrapError("a method body cannot declare nested methods or signatures in the bootstrap subset", _token(scope))
            # A return inside CODE is executable, never this body's result contract.
            scope.result = None
            program.all_methods.append(scope)
            if scope not in program.code_only:
                program.methods.append(scope)
    for signature in program.signatures.values():
        if signature.data.is_method:
            raise BootstrapError("a signature must describe DATA, not a method body", _token(signature.data))
    return program

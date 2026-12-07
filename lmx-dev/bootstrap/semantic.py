"""Typing and admission of expression nodes: one analysis for every pass of the bootstrap.

`analyse(env, node)` gives every node one Result: its TYPE before any contextual conversion, whether it identifies a
place, the graph Structure it denotes, its static value, and its admission: the first refusal of its operands in
evaluation order, else its own.  Operators are read from one table of template sides (semantics 6.2.3): a VALUE side,
a PLACE side that identifies a destination, a CONDITION side whose VALUE is converted to a condition; every side is
analysed whatever its evaluation.  Contextual conversions follow the analysis (`converted`).  Nothing is emitted and no
program code runs; a static expression has the value of the target's arithmetic.

The environment of one pass:
    name(node)             -> Result        a written name, by the pass's scopes and locals
    path(node, base)       -> Result        a member path; base() analyses the written left side on demand
    call(node)             -> Result        a call
    type_from(tokens)      -> Type | None   the common TYPE reader applied to a cast's written tokens
    admits(expected, r)    -> str | None    why the value of Result r cannot be supplied to TYPE `expected`
    abi                    -> NumericABI    the explicit target
    results                -> dict          this environment's results by node: each node is analysed once
An unknown TYPE (None) is not judged: a pass that cannot type a node gets no refusal from it.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Callable

from arrays import string_length
from ctables import CHAR, INT
from model import Scope, Type
from numeric import (NumericABI, StaticError, arithmetic_type, literal_type, static_binary, static_convert,
                     static_unary)
from syntax import BootstrapError, Expr, Token

PTRDIFF = Type("scalar", "ptrdiff_t")
FLOATING = frozenset(("float", "double", "ldouble"))

# LMX writes equality as `=`; the logical operators give an int like the comparisons
COMPARISONS = frozenset(("=", "==", "!=", "<", ">", "<=", ">="))
LOGICAL = frozenset(("&&", "||"))

# The roles of a template side (semantics 6.2.3: VALUE, PLACE, DATA or a retained expression).  CONDITION is not a mode
# of its own: it is a VALUE side whose value is converted to a condition after the analysis.
VALUE, PLACE, CONDITION = "VALUE", "PLACE", "CONDITION"

# why an expression has no static value; the text completes "a TYPE size ..."
NOT_STATIC = ("must be a static integer expression in the bootstrap set; a size that depends on a run-time value is "
              "outside it")
NOT_INTEGER = "is an integer expression"


@dataclass(frozen=True)
class Static:
    """The value of a static expression by the target's arithmetic, or why it has none (`reason`, arising at `token`).

    Only NOT_STATIC means that the expression is not static; any other reason keeps the TYPE the expression has.
    """
    type: Type | None = None
    value: int | None = None
    reason: str | None = None
    token: Token | None = None


@dataclass(frozen=True)
class Result:
    """The analysis of one node."""
    type: Type | None = None               # before any contextual conversion; None: unknown to this pass
    place: bool = False                    # it identifies a destination
    scope: Scope | None = None             # the graph Structure it denotes
    refusal: BootstrapError | None = None  # why it is not admitted; the consumer raises it
    static: Static | None = None           # the value of a static expression


UNKNOWN = Result()


def refused(message: str, token: Token | None) -> Result:
    return Result(refusal=BootstrapError(message, token))


def condition_refusal(type_: Type) -> str | None:
    """A condition is a scalar or a pointer: the conversion of a CONDITION side and of the if and while receivers."""
    if type_.kind not in ("scalar", "pointer"):
        return "bootstrap conditions require a scalar or pointer value"
    return None


def bare(node: Expr) -> Expr:
    """The node inside single-element groups."""
    while node.kind == "group" and len(node.args) == 1:
        node = node.args[0]
    return node


def converted(env, expected: Type, node: Expr, result: Result) -> str | None:
    """Why the node's value cannot be supplied to a place of TYPE `expected`: the conversion after the analysis.

    A string literal supplied to a pointer is a pointer to its characters; an Array literal takes the Array TYPE of its
    place, and its elements are admitted one by one where the Array is built.
    """
    written = bare(node)
    if written.kind == "array":
        return None if expected.kind == "array" else "an Array literal needs a declared Array TYPE"
    if result.type is None:
        return None
    if written.kind == "string" and expected.kind == "pointer":
        result = replace(result, type=Type("pointer", "", result.type.target))
    return env.admits(expected, result)


# --- static values --------------------------------------------------------------------------------------------------

def _evaluated(node: Expr, result: Type, compute: Callable) -> Static:
    try:
        value, _ = compute()
    except StaticError as error:
        return Static(result, reason=str(error), token=node.token)
    return Static(result, value)


def _not_static(*statics: Static) -> Static | None:
    return next((static for static in statics if static.reason == NOT_STATIC), None)


def _static_binary(abi: NumericABI, node: Expr, left: Static, right: Static) -> Static:
    failed = _not_static(left, right) or next((side for side in (left, right) if side.reason is not None), None)
    if failed is not None:
        return failed
    return _evaluated(node, arithmetic_type(node.value, left.type, right.type, abi),
                      lambda: static_binary(node.value, (left.value, left.type), (right.value, right.type), abi))


def _retaining(decisive: bool) -> Callable:
    """The static value of an operator that retains its right side: the right value is demanded only when the left one
    is not `decisive` (&& stops at a false left side, || at a true one)."""
    def evaluate(abi: NumericABI, node: Expr, left: Static, right: Static) -> Static:
        if _not_static(left, right) is not None:
            return _not_static(left, right)
        decided = left.reason is None and bool(left.value) == decisive
        needed = (left,) if decided else (left, right)
        failed = next((side for side in needed if side.reason is not None), None)
        return replace(failed, type=INT) if failed else Static(INT, int(bool(needed[-1].value)))
    return evaluate


def _static_unary(abi: NumericABI, node: Expr, inner: Static) -> Static:
    if inner.reason is not None:
        return inner
    return _evaluated(node, arithmetic_type(node.value, inner.type, None, abi),
                      lambda: static_unary(node.value, inner.value, inner.type, abi))


def _static_cast(abi: NumericABI, inner: Static, target: Type | None) -> Static | None:
    if inner.reason == NOT_STATIC or target is None or target.kind != "scalar" or target.name in FLOATING:
        return None
    if inner.reason is not None:
        return replace(inner, type=target)
    return Static(target, static_convert(inner.value, target, abi))


def _static_conditional(abi: NumericABI, node: Expr, condition: Static, yes: Static, no: Static) -> Static:
    if _not_static(condition, yes, no) is not None:
        return _not_static(condition, yes, no)
    if condition.reason is not None:
        return condition
    chosen = yes if condition.value else no
    if chosen.reason is not None:
        return chosen
    result = arithmetic_type("?:", yes.type, no.type, abi)
    if result.name in FLOATING:
        return Static(result, reason=NOT_INTEGER, token=node.token)
    return Static(result, static_convert(chosen.value, result, abi))


# --- operators ------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Operator:
    """One operator template: the role of each side, the admission of the operation, whether its result identifies the
    destination, and how its static value follows from the static values of its sides (None: never static)."""
    sides: tuple[str, ...]
    admit: Callable        # (env, operator, node, *results) -> (TYPE | None, message | None)
    place: bool = False
    static: Callable | None = None   # (abi, node, *statics) -> Static


def _known(*results: Result) -> bool:
    return all(result.type is not None for result in results)


def _arithmetic(env, operator, node, left, right):
    if not _known(left, right):
        return None, None
    if left.type.kind != "scalar" or right.type.kind != "scalar":
        return None, "operator has unsupported operand requirements"
    try:
        return arithmetic_type(operator, left.type, right.type, env.abi), None
    except BootstrapError as error:
        return None, error.message


def _additive(env, operator, node, left, right):
    if not _known(left, right) or left.type.kind != "pointer":
        return _arithmetic(env, operator, node, left, right)
    if right.type.kind == "scalar" and right.type.name not in FLOATING:
        return left.type, None
    if right.type.kind == "pointer" and operator == "-":
        return PTRDIFF, None
    return None, "pointer arithmetic requires an integer offset or a pointer difference"


def _comparison(env, operator, node, left, right):
    if not _known(left, right):
        return INT, None
    if left.type.kind not in ("scalar", "pointer") or right.type.kind not in ("scalar", "pointer"):
        return INT, "structural comparisons are outside the bootstrap subset"
    # a number compared with an address is an address
    if left.type.kind == "pointer" and right.type.kind == "scalar":
        return INT, env.admits(left.type, right)
    if right.type.kind == "pointer" and left.type.kind == "scalar":
        return INT, env.admits(right.type, left)
    return INT, None


def _logical(env, operator, node, left, right):
    return INT, None


def _assignment(env, operator, node, left, right):
    """The assignment keeps the TYPE of its place and converts the right value to it."""
    if left.type is None:
        return None, None
    target = left.type
    if target.kind == "record":
        return target, "whole-record assignment is outside the bootstrap subset; use fields or a typed pointer"
    if (target.kind == "pointer" and isinstance(target.target, Type) and target.target.kind == "array"
            and (bare(node.args[1]).kind == "array" or right.type is not None and right.type.kind == "array")):
        target = target.target
    return left.type, converted(env, target, node.args[1], right)


def _compound(base: str) -> Operator:
    def admit(env, operator, node, left, right):
        _, message = BINARY[base].admit(env, base, node, left, right)
        return left.type, message
    return Operator((PLACE, VALUE), admit, place=True)


BINARY: dict[str, Operator] = {
    "&&": Operator((CONDITION, CONDITION), _logical, static=_retaining(False)),
    "||": Operator((CONDITION, CONDITION), _logical, static=_retaining(True)),
    "+": Operator((VALUE, VALUE), _additive, static=_static_binary),
    "-": Operator((VALUE, VALUE), _additive, static=_static_binary),
    **{name: Operator((VALUE, VALUE), _comparison, static=_static_binary) for name in COMPARISONS},
    **{name: Operator((VALUE, VALUE), _arithmetic, static=_static_binary)
       for name in ("*", "/", "%", "&", "|", "^", "<<", ">>")},
    ":=": Operator((PLACE, VALUE), _assignment, place=True),
}
BINARY.update({base + "=": _compound(base) for base in ("+", "-", "*", "/", "%", "&", "|", "^", "<<", ">>")})
ASSIGNMENTS = frozenset(name for name, operator in BINARY.items() if operator.place)


def _address(env, operator, node, side):
    pointer = Type("pointer", "", side.type)
    if side.scope is not None or side.type.kind in ("record", "array") or side.place:
        return pointer, None
    return pointer, "address requires an addressable place"


def _dereference(env, operator, node, side):
    if side.type.kind != "pointer" or side.type.target is None:
        return None, "dereference requires a typed pointer"
    return side.type.target, None


def _update(env, operator, node, side):
    if not side.place or side.type.kind not in ("scalar", "pointer"):
        return side.type, "increment requires a scalar or pointer place"
    return side.type, None


def _numeric(env, operator, node, side):
    if side.type.kind != "scalar":
        return None, "numeric unary operator requires a scalar"
    try:
        return arithmetic_type(operator, side.type, None, env.abi), None
    except BootstrapError as error:
        return None, error.message


def _negation(env, operator, node, side):
    return INT, None


UNARY: dict[str, Operator] = {
    "@": Operator((PLACE,), _address),
    "\\": Operator((VALUE,), _dereference, place=True),
    "++": Operator((PLACE,), _update),
    "--": Operator((PLACE,), _update),
    "+": Operator((VALUE,), _numeric, static=_static_unary),
    "-": Operator((VALUE,), _numeric, static=_static_unary),
    "~": Operator((VALUE,), _numeric, static=_static_unary),
    "!": Operator((VALUE,), _negation, static=_static_unary),
}


def _side_refusal(role: str, node: Expr, side: Result) -> BootstrapError | None:
    """A side's own refusal, else what its role requires of it."""
    if side.refusal is not None or side.type is None:
        return side.refusal
    if role == PLACE:
        # `@` and the updates name their requirement in their admission
        if node.kind == "binary" and not side.place:
            return BootstrapError("assignment requires a writable place", node.token)
        return None
    if side.type.kind == "void":
        return BootstrapError("a procedure has no value", node.token)
    if role == CONDITION:
        message = condition_refusal(side.type)
        return BootstrapError(message, node.token) if message else None
    return None


def _apply(env, operator: Operator, node: Expr, sides: list[Result]) -> Result:
    refusal = None
    for role, side in zip(operator.sides, sides):
        refusal = _side_refusal(role, node, side)
        if refusal is not None:
            break
    type_ = message = None
    # a binary admission judges only the sides it knows; a unary one needs its side
    if node.kind == "binary" or _known(*sides):
        type_, message = operator.admit(env, node.value, node, *sides)
    if refusal is None and message is not None:
        refusal = BootstrapError(message, node.token)
    return Result(type_, place=operator.place, refusal=refusal)


# --- the analysis ---------------------------------------------------------------------------------------------------

def _number(env, node):
    number = node.token.number
    try:
        type_ = literal_type(number, env.abi)
    except BootstrapError as error:
        return refused(error.message, node.token)
    static = Static(type_, reason=NOT_INTEGER, token=node.token) if number.floating else Static(type_, number.value)
    return Result(type_, static=static)


def _string(env, node):
    element = Type("scalar", "wchar_t") if node.value.startswith("L") else CHAR
    return Result(Type("array", "", element, (string_length(node.value, abi=env.abi),)))


def _char(env, node):
    return Result(Type("scalar", "wchar_t") if node.value.startswith("L") else INT)


def _group(env, node):
    if len(node.args) != 1:
        return refused("this value position requires one expression", node.token)
    return analyse(env, node.args[0])


def _array(env, node):
    # an Array literal has no TYPE of its own; the Array TYPE of its place admits its elements (converted)
    return Result()


def _cast(env, node):
    inner = analyse(env, node.args[0])
    try:
        target = env.type_from(node.value)
    except BootstrapError as error:
        return Result(refusal=inner.refusal or error)
    refusal = inner.refusal
    if refusal is None and inner.type is not None and inner.type.kind == "void":
        refusal = BootstrapError("a procedure has no value", node.token)
    return Result(target, refusal=refusal, static=_static_cast(env.abi, inner.static, target))


def _index(env, node):
    coordinates = []
    root = node
    while root.kind == "index":
        coordinates.append(root.args[1])
        root = root.args[0]
    coordinates.reverse()
    base = analyse(env, root)
    if base.refusal is not None or base.type is None:
        return Result(refusal=base.refusal)
    array = base.type
    if array.kind == "pointer" and isinstance(array.target, Type) and array.target.kind == "array":
        array = array.target
    if array.kind != "array":
        # a pointer: each step indexes the pointer the step below gives
        base, coordinates = analyse(env, node.args[0]), [node.args[1]]
        if base.refusal is not None or base.type is None:
            return Result(refusal=base.refusal)
    message = "Array indices must be integers" if array.kind == "array" else "pointer index must be an integer"
    for coordinate in coordinates:
        index = analyse(env, coordinate)
        if index.refusal is not None:
            return Result(refusal=index.refusal)
        if index.type is not None and (index.type.kind != "scalar" or index.type.name in FLOATING):
            return refused(message, coordinate.token)
    if array.kind == "array":
        if len(coordinates) > 1:
            if len(coordinates) != len(array.extent):
                return refused("coordinate indexing requires every Array axis; one index is the flat form", node.token)
            if sum(n is None for n in array.extent) > 1 or (None in array.extent and 0 in array.extent):
                return refused("Array coordinates need dimensions derivable from written TYPE and length", node.token)
        return Result(array.target, place=True)
    if base.type.kind != "pointer" or not isinstance(base.type.target, Type) or base.type.target.kind == "void":
        return refused("index requires an Array or typed pointer", node.token)
    return Result(base.type.target, place=True)


def _unary(env, node):
    operator = UNARY[node.value]
    if node.value == "@" and node.args[0].kind == "group":
        return refused("compact pointer declaration @(...) is outside the bootstrap subset", node.token)
    side = analyse(env, node.args[0])
    result = _apply(env, operator, node, [side])
    if node.value == "@":
        result = replace(result, scope=side.scope)
    if operator.static is not None:
        result = replace(result, static=operator.static(env.abi, node, side.static))
    return result


def _postfix(env, node):
    return _apply(env, UNARY[node.value], node, [analyse(env, node.args[0])])


def _binary(env, node):
    operator = BINARY.get(node.value)
    if operator is None:
        return refused(f"unsupported bootstrap operator {node.value!r}", node.token)
    left, right = (analyse(env, arg) for arg in node.args)
    result = _apply(env, operator, node, [left, right])
    if operator.static is not None:
        result = replace(result, static=operator.static(env.abi, node, left.static, right.static))
    return result


def _conditional(env, node):
    condition, yes, no = (analyse(env, arg) for arg in node.args)
    refusal = _side_refusal(CONDITION, node, condition) or yes.refusal or no.refusal
    type_ = None
    if _known(yes, no):
        if yes.type == no.type:
            type_ = yes.type
        elif yes.type.kind == "pointer" and no.type.kind == "scalar":
            type_ = yes.type
        elif no.type.kind == "pointer" and yes.type.kind == "scalar":
            type_ = no.type
        else:
            try:
                type_ = arithmetic_type("?:", yes.type, no.type, env.abi)
            except BootstrapError as error:
                refusal = refusal or BootstrapError(error.message, node.token)
    if refusal is None and type_ is not None:
        for branch, result in ((node.args[1], yes), (node.args[2], no)):
            message = converted(env, type_, branch, result)
            if message is not None:
                refusal = BootstrapError(message, node.token)
                break
    static = _static_conditional(env.abi, node, condition.static, yes.static, no.static)
    return Result(type_, refusal=refusal, static=static)


_KINDS: dict[str, Callable] = {
    "number": _number, "string": _string, "char": _char, "group": _group, "array": _array, "cast": _cast,
    "index": _index, "unary": _unary, "postfix": _postfix, "binary": _binary, "conditional": _conditional,
    "name": lambda env, node: env.name(node),
    "path": lambda env, node: env.path(node, lambda: analyse(env, node.args[0])),
    "call": lambda env, node: env.call(node),
}


def analyse(env, node: Expr) -> Result:
    """The one analysis of a node in the environment of one pass."""
    results = getattr(env, "results", None)
    if results is not None:
        found = results.get(id(node))
        if found is not None and found[0] is node:
            return found[1]
    kind = _KINDS.get(node.kind)
    result = kind(env, node) if kind else refused(f"unsupported bootstrap expression {node.kind!r}", node.token)
    if result.static is None:
        result = replace(result, static=Static(reason=NOT_STATIC, token=node.token))
    if results is not None:
        results[id(node)] = (node, result)
    return result


class Constants:
    """The environment of a TYPE size: constant expressions, where no name has a value."""

    def __init__(self, abi: NumericABI, type_from: Callable):
        self.abi = abi
        self.type_from = type_from
        self.results: dict = {}

    def name(self, node):
        return UNKNOWN

    def path(self, node, base):
        return UNKNOWN

    def call(self, node):
        return UNKNOWN

    def admits(self, expected, result):
        return None

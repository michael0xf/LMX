"""Typing rules of expression nodes that every pass of the bootstrap shares (D1).

The compiler, the flow analysis and DATA completion each have to know what an expression node denotes.  A rule that
two of them would write twice lives here, once.  These functions emit nothing and run no program code, and raise
nothing for an unknown operand; the pass that calls them decides whether an unknown is a refusal.  A static expression
(literals and operators) gets the value of the target's arithmetic (`static_value`).

Step 1 (this module) holds the rules that take types and need no environment: `binary_result`, `element_type`.
Used by: compiler.type_of and compiler.expression (binary), compiler.type_of (index), flow.native_type (index).

The node-level analysis of the later steps takes one small environment, the same for every pass, and no more:
    local(name)      -> Type | None      a local of the running body
    lookup(path)     -> denotation|None  a field, Structure or method visible from the body
    type_from(tokens)-> Type             the common TYPE reader applied to written tokens
    abi              -> NumericABI       the explicit target
The compiler implements it with its scope and locals, flow with its context blocks, completion with its field facts
read before the final inventory exists.  An unknown name gives an explicit `unknown` meaning; each pass decides
whether that refuses (the compiler) or goes on (flow, completion).
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Callable

from ctables import INT
from model import Type
from numeric import (STATIC_OPERATORS, NumericABI, StaticError, arithmetic_type, literal_type, static_binary,
                     static_convert, static_unary)
from syntax import Expr, Token

PTRDIFF = Type("scalar", "ptrdiff_t")
FLOATING = frozenset(("float", "double", "ldouble"))

# LMX writes equality as `=`; the logical operators are lazy in the compiler but give an int like the comparisons
COMPARISONS = frozenset(("=", "==", "!=", "<", ">", "<=", ">="))
LOGICAL = frozenset(("&&", "||"))
RESULT_IS_INT = COMPARISONS | LOGICAL


def binary_result(operator: str, left: Type, right: Type, abi: NumericABI) -> Type:
    """The TYPE of `left operator right` for scalar and pointer operands (C99 6.5)."""
    if operator in RESULT_IS_INT:
        return INT
    if left.kind == "pointer" and operator in ("+", "-"):
        return left if right.kind == "scalar" else PTRDIFF
    return arithmetic_type(operator, left, right, abi)


def element_type(base: Type | None) -> Type | None:
    """The TYPE of `base[index]`: the element of an Array, of a pointer to an Array, or the target of a pointer.

    Several indices of one chain address the same Array, so the chain's root TYPE is the argument.  None when the
    base cannot be indexed or its TYPE is unknown.
    """
    if base is None:
        return None
    if base.kind == "array":
        return base.target
    if base.kind == "pointer" and isinstance(base.target, Type):
        return base.target.target if base.target.kind == "array" else base.target
    return None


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


def static_value(expr: Expr, abi: NumericABI, type_from: Callable) -> Static:
    """The static part of the analysis: literals, groups, casts and every operator on static operands.

    A static expression is evaluated with the TYPEs and arithmetic of the target, so it has the value and the TYPE that
    the same expression has in the emitted C.
    """
    def operand(node: Expr) -> Static:
        return static_value(node, abi, type_from)

    if expr.kind == "number":
        number = expr.token.number
        if number.floating:
            return Static(literal_type(number, abi), reason=NOT_INTEGER, token=expr.token)
        return Static(literal_type(number, abi), number.value)
    if expr.kind == "group" and len(expr.args) == 1:
        return operand(expr.args[0])
    if expr.kind == "cast":
        inner = operand(expr.args[0])
        target = type_from(expr.value)
        if inner.reason == NOT_STATIC or target.kind != "scalar" or target.name in FLOATING:
            return Static(reason=NOT_STATIC, token=expr.token)
        if inner.reason is not None:
            return replace(inner, type=target)
        return Static(target, static_convert(inner.value, target, abi))
    if expr.kind == "unary" and expr.value in ("+", "-", "~", "!"):
        inner = operand(expr.args[0])
        if inner.reason is not None:
            return inner
        return _evaluated(expr, arithmetic_type(expr.value, inner.type, None, abi),
                          lambda: static_unary(expr.value, inner.value, inner.type, abi))
    if expr.kind == "binary" and (expr.value in STATIC_OPERATORS or expr.value in LOGICAL):
        left, right = operand(expr.args[0]), operand(expr.args[1])
        for side in (left, right):
            if side.reason == NOT_STATIC:
                return side
        # every side is analysed; its value is demanded only where the operator needs it: && and || retain the right one
        decided = expr.value in LOGICAL and left.reason is None and bool(left.value) == (expr.value == "||")
        needed = (left,) if decided else (left, right)
        failed = next((side for side in needed if side.reason is not None), None)
        if expr.value in LOGICAL:
            return replace(failed, type=INT) if failed else Static(INT, int(bool(needed[-1].value)))
        if failed:
            return failed
        return _evaluated(expr, arithmetic_type(expr.value, left.type, right.type, abi),
                          lambda: static_binary(expr.value, (left.value, left.type), (right.value, right.type), abi))
    if expr.kind == "conditional":
        condition, yes, no = (operand(node) for node in expr.args)
        for part in (condition, yes, no):
            if part.reason == NOT_STATIC:
                return part
        if condition.reason is not None:
            return condition
        chosen = yes if condition.value else no
        if chosen.reason is not None:
            return chosen
        result = arithmetic_type("?:", yes.type, no.type, abi)
        if result.name in FLOATING:
            return Static(result, reason=NOT_INTEGER, token=expr.token)
        return Static(result, static_convert(chosen.value, result, abi))
    return Static(reason=NOT_STATIC, token=expr.token)


def _evaluated(expr: Expr, result: Type, compute: Callable) -> Static:
    try:
        value, _ = compute()
    except StaticError as error:
        return Static(result, reason=str(error), token=expr.token)
    return Static(result, value)


@dataclass(frozen=True)
class Meaning:
    """What a node denotes: its TYPE, or unknown (type is None).  Unknown is a value, not an exception."""
    type: Type | None = None


UNKNOWN = Meaning()

# the node kinds whose meaning is decided here; every other kind goes to env.other
SHARED_KINDS = frozenset(("name", "group", "cast", "path", "index"))


def is_shared(expr: Expr) -> bool:
    """True for the nodes `analyse` decides: SHARED_KINDS, the dereference `\\x` and the address-of `@x`."""
    return expr.kind in SHARED_KINDS or expr.kind == "unary" and expr.value in ("\\", "@")


def analyse(env, expr: Expr) -> Meaning:
    """The one switch on the node kind for names, groups, casts, member paths, index chains, dereferences and addresses.

    `env` is the small environment of one pass:
        name(expr)       -> Meaning                 a written name, by the pass's own scopes and locals
        path(expr, base) -> Meaning                 `base().type` is the TYPE of the written left side; the pass
                                                    resolves the member (C layouts, records) by its own policy and
                                                    may refuse (the compiler) or return unknown (flow)
        type_from(tokens)-> Type                    the common TYPE reader applied to a cast's written tokens
        other(expr)      -> Meaning                 any node kind not listed in SHARED_KINDS
    A chain of indices addresses one Array (the coordinates of one element), so its root decides the TYPE.
    """
    if expr.kind == "unary" and expr.value == "@":
        # `@x` is a pointer to x in every pass; a pass that needs the place of x analyses the operand itself
        inner = analyse(env, expr.args[0]).type
        return Meaning(Type("pointer", "", inner)) if inner is not None else UNKNOWN
    if expr.kind == "unary" and expr.value == "\\":
        inner = analyse(env, expr.args[0]).type
        return Meaning(inner.target) if inner is not None and inner.kind == "pointer" and isinstance(inner.target, Type) else UNKNOWN
    if expr.kind not in SHARED_KINDS:
        return env.other(expr)
    if expr.kind == "group":
        return analyse(env, expr.args[0]) if len(expr.args) == 1 else UNKNOWN
    if expr.kind == "name":
        return env.name(expr)
    if expr.kind == "cast":
        return Meaning(env.type_from(expr.value))
    if expr.kind == "path":
        return env.path(expr, lambda: analyse(env, expr.args[0]))
    root = expr
    while root.kind == "index":
        root = root.args[0]
    return Meaning(element_type(analyse(env, root).type))

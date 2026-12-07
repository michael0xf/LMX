"""Typing rules of expression nodes that every pass of the bootstrap shares (D1).

The compiler, the flow analysis and DATA completion each have to know what an expression node denotes.  A rule that
two of them would write twice lives here, once.  These functions only read types: they emit nothing, evaluate nothing,
and raise nothing for an unknown operand; the pass that calls them decides whether an unknown is a refusal.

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

from dataclasses import dataclass
from typing import Callable

from ctables import INT
from model import Type
from numeric import NumericABI, arithmetic_type
from syntax import Expr

PTRDIFF = Type("scalar", "ptrdiff_t")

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

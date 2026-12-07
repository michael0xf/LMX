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

from model import Type
from numeric import NumericABI, arithmetic_type

INT = Type("scalar", "int")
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

"""A bounded, non-executing fold analysis for an already grouped Expr.

This first subset proves only target-``int`` literals and built-in addition
of two proven ``int`` values.  Groups of one are transparent for the proof.
Nothing here rewrites the Expr, groups source text, reads a name or calls LMX.

The report is an input to a future graph writer, not a replacement graph.
``refused`` describes this subset's inability to prove a fold; it is not by
itself a language diagnostic.  In particular no C wrapping is applied.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from types import MappingProxyType
from typing import Callable, Mapping

from model import Type
from numeric import INT, NumericABI, StaticError, integer_bits, literal_exact, literal_type, static_convert, static_unary
from syntax import BootstrapError, Expr


class FoldState(str, Enum):
    KNOWN = "known"
    DEPENDENT = "dependent"
    REFUSED = "refused"


@dataclass(frozen=True)
class FoldFact:
    """A fact about this exact original Expr; known literals keep their spelling."""

    node: Expr
    state: FoldState
    value: int | None = None
    type: Type | None = None
    reason: str | None = None


@dataclass(frozen=True)
class FoldReport:
    root: Expr
    facts: Mapping[int, FoldFact]
    # Only proven addition nodes are replacement candidates: literals retain
    # their original spelling, and a Group is not another computation.
    folds: tuple[FoldFact, ...]

    def fact(self, node: Expr) -> FoldFact:
        """Look up by identity, never by structural equality or a slot index."""
        fact = self.facts[id(node)]
        if fact.node is not node:
            raise KeyError("the Expr is not part of this fold report")
        return fact

    @property
    def result(self) -> FoldFact:
        return self.fact(self.root)

    @property
    def refusals(self) -> tuple[FoldFact, ...]:
        """Every unsupported/undefined occurrence, even inside a dynamic call.

        A consumer must check this collection, not just the root state, before
        claiming its required folding coverage is complete.
        """
        return tuple(fact for fact in self.facts.values() if fact.state is FoldState.REFUSED)


def _refused(node: Expr, reason: str) -> FoldFact:
    return FoldFact(node, FoldState.REFUSED, reason=reason)


def _literal(node: Expr, abi: NumericABI) -> FoldFact:
    token = node.token
    number = token.number if token is not None else None
    if (token is None or token.kind != "number" or number is None
            or number.spelling != token.text or node.value != token.text
            or number.floating or number.value is None or node.args):
        return _refused(node, "unsupported_literal")
    try:
        type_ = literal_type(number, abi)
    except BootstrapError:
        return _refused(node, "literal_out_of_range")
    if type_ != INT:
        return _refused(node, "non_int_literal")
    if not literal_exact(number.value, INT, abi):
        return _refused(node, "int_literal_out_of_range")
    return FoldFact(node, FoldState.KNOWN, number.value, INT)


def _combine(node: Expr, children: list[FoldFact], abi: NumericABI,
             type_from: Callable | None, inside_cast: bool) -> FoldFact:
    if node.kind == "number":
        return _literal(node, abi)
    if node.kind == "group":
        if len(children) != 1:
            return _refused(node, "unsupported_group")
        child = children[0]
        return FoldFact(node, child.state, child.value, child.type, child.reason)
    if node.kind == "unary" and node.value == "-" and inside_cast and type_from is not None:
        if node.token is None or node.token.text != "-" or len(children) != 1:
            return _refused(node, "unsupported_expression")
        child = children[0]
        if child.state is not FoldState.KNOWN:
            return FoldFact(node, child.state, reason=child.reason)
        if child.type is None or child.value is None:
            return _refused(node, "unsupported_operand")
        try:
            value, type_ = static_unary("-", child.value, child.type, abi)
        except (BootstrapError, StaticError):
            return _refused(node, "unsupported_or_overflowing_unary")
        return FoldFact(node, FoldState.KNOWN, value, type_)
    if node.kind == "cast" and type_from is not None:
        if node.token is None or node.token.text != "cast" or len(children) != 1:
            return _refused(node, "unsupported_expression")
        try:
            target = type_from(node.value)
            if target is None or target.kind != "scalar" or target.name == "bool":
                return _refused(node, "unsupported_cast_type")
            integer_bits(target.name, abi)
        except BootstrapError:
            return _refused(node, "unsupported_cast_type")
        child = children[0]
        if child.state is not FoldState.KNOWN:
            return FoldFact(node, child.state, type=target, reason=child.reason)
        if child.type is None or child.value is None:
            return _refused(node, "unsupported_operand")
        try:
            # The approved modulo rule covers unsigned targets. A conversion
            # outside a signed target's exact range remains implementation
            # dependent and is not a folded value in this bounded slice.
            if static_convert(-1, target, abi) == -1 and not literal_exact(child.value, target, abi):
                return _refused(node, "signed_cast_out_of_range")
            value = static_convert(child.value, target, abi)
        except BootstrapError:
            return _refused(node, "unsupported_cast_type")
        return FoldFact(node, FoldState.KNOWN, value, target)
    if node.kind == "binary":
        if (node.value != "+" or node.token is None or node.token.text != "+"
                or len(children) != 2):
            return _refused(node, "unsupported_operator")
        refused = next((child for child in children if child.state is FoldState.REFUSED), None)
        if refused is not None:
            return _refused(node, refused.reason or "unsupported_operand")
        if any(child.state is FoldState.DEPENDENT for child in children):
            return FoldFact(node, FoldState.DEPENDENT, reason="dependent_operand")
        if any(child.type != INT or child.value is None for child in children):
            return _refused(node, "non_int_operand")
        value = children[0].value + children[1].value
        if not literal_exact(value, INT, abi):
            return _refused(node, "int_overflow")
        return FoldFact(node, FoldState.KNOWN, value, INT)
    if node.kind in ("name", "path", "call", "index"):
        return FoldFact(node, FoldState.DEPENDENT, reason="runtime_expression")
    return _refused(node, "unsupported_expression")


def fold_expr(root: Expr, abi: NumericABI, *, type_from: Callable | None = None) -> FoldReport:
    """Analyse the retained tree bottom-up without regrouping or evaluating it.

    Facts for dynamic call arguments are still available to the consumer.
    A cycle is a malformed Expr graph and raises ValueError; no input is edited.
    """
    facts: dict[int, FoldFact] = {}
    active: set[int] = set()
    contexts: dict[int, bool] = {}
    folds: list[FoldFact] = []
    work: list[tuple[Expr, bool, bool]] = [(root, False, False)]
    while work:
        node, finish, inside_cast = work.pop()
        key = id(node)
        if key in contexts and contexts[key] != inside_cast:
            raise ValueError("shared Expr crosses an explicit-cast boundary")
        contexts[key] = inside_cast
        if finish:
            active.remove(key)
            fact = _combine(node, [facts[id(child)] for child in node.args], abi, type_from, inside_cast)
            facts[key] = fact
            if node.kind == "binary" and node.value == "+" and fact.state is FoldState.KNOWN:
                folds.append(fact)
            continue
        if key in facts:
            continue
        if key in active:
            raise ValueError("cyclic Expr is not a grouped expression")
        active.add(key)
        work.append((node, True, inside_cast))
        child_inside_cast = node.kind == "cast" or (inside_cast and node.kind in ("group", "unary", "binary"))
        work.extend((child, False, child_inside_cast) for child in reversed(node.args))
    return FoldReport(root, MappingProxyType(facts), tuple(folds))

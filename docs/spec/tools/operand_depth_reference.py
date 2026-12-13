"""Common operand-depth validation and demanded transport, not an LMX parser.

The caller supplies an ALREADY parsed .(expression) occurrence and its context.
P0 owns the .( versus decimal-point boundary; this helper sees no delimiters.
No source token, repeated-dot parser, literal-name decoder, graph rewrite or
elementwise lifting implementation is present in this module.
"""
from dataclasses import dataclass
from typing import Any, Callable


ABSENT = object()


class DepthError(ValueError):
    """Host diagnostic model: translator/interpreter error, not an LMX throw."""


@dataclass(frozen=True)
class DepthExpression:
    expression: Any
    context: Any
    origin: Any = None


def admit_modifier_integer(value):
    """The common formal is int; its semantic range belongs to the method."""
    if type(value) is not int:
        raise DepthError("the declared modifier input requires one int value")
    return value


def admit_depth(value):
    """Validate nonnegative int: 0 selects maximum depth; positive N selects N outer axes."""
    if type(value) is not int or value < 0:
        raise DepthError("depth requires one nonnegative int value (0 means maximum)")
    return value


def resolve_depth(source, obtain: Callable):
    """Obtain once only AFTER the enclosing operation has been demanded.

    `obtain(expression, context)` is the ordinary namespace value request.
    The context and source occurrence are passed unchanged. Never cache this
    result across distinct demands/activations, even for shared graph nodes.
    """
    if source is ABSENT:
        return ABSENT
    value = (obtain(source.expression, source.context)
             if isinstance(source, DepthExpression) else source)
    # A custom operand may interpret negative values under its own contract.
    # Only a method selecting the standard Map calls admit_depth afterwards.
    return admit_modifier_integer(value)


@dataclass(frozen=True)
class OperandArguments:
    operation_type: Any
    left: Any
    right: Any
    depth: Any = ABSENT

    def fields(self, left_name, right_name):
        """Bind this occurrence. None models nil, ABSENT tracks non-supply."""
        result = {}
        for name, occurrence in ((left_name, self.left), (right_name, self.right)):
            if name is not None:
                result[name] = None if occurrence is ABSENT else occurrence
        if self.depth is not ABSENT:
            result["depth"] = self.depth
        return result


def prepare_operand_arguments(operation_type, left, right, *,
                              depth_source=ABSENT, obtain=None):
    """Transport the common type, one occurrence per side and optional depth.

    A grouped occurrence retains its identity. The current application's
    ABSENT bits are available for required checks before projection to nil.
    """
    return OperandArguments(operation_type, left, right, resolve_depth(depth_source, obtain))

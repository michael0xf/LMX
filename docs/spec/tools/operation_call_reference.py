"""The same already-mapped call for direct notation and grouped operators.

These objects are host views. No graph field, parser or second evaluator is added.
"""
from dataclasses import dataclass, replace

from operand_depth_reference import ABSENT, resolve_depth


class FormError(ValueError):
    pass


@dataclass(frozen=True)
class Actual:
    node: object
    context: object


@dataclass(frozen=True)
class OperationUse:
    name: str
    actuals: tuple[object, ...]
    context: object
    depth: object = ABSENT


@dataclass(frozen=True)
class AttachedUpdate:
    # A view of an already grouped unary occurrence, not a name scanner.
    operator: str
    operatorBeforeAtom: bool
    atom: Actual
    context: object
    depth: object = ABSENT


def normalizeUse(use):
    if isinstance(use, OperationUse):
        # Includes @, @name, ++counter and ++var as exact whole names.
        # No startswith(), splitting, unquoting or wildcard matching here.
        return use
    if not isinstance(use, AttachedUpdate):
        raise FormError("expected an already parsed operation use")
    if use.operator not in ("++", "--"):
        raise FormError("not an update pattern")
    if type(use.operatorBeforeAtom) is not bool:
        raise FormError("missing parsed placement")
    name = (use.operator + "var" if use.operatorBeforeAtom
            else "var" + use.operator)
    return OperationUse(name, (use.atom,), use.context, use.depth)


def prepareInvocation(use, obtainDepth):
    """After demand, obtain the named/common depth input without moving actuals.

    This is not called by translation or grouping. OperationUse.actuals holds
    the receiver's ordinary user arguments unchanged; the descriptor's depth
    represents its ordinary named `depth` input after name mapping. The
    operand adapter supplies the common type first, then one slot per declared side.
    Only explicit depth supplies a final named argument.
    """
    site = normalizeUse(use)
    return replace(site, depth=resolve_depth(site.depth, obtainDepth))


@dataclass(frozen=True)
class CallFrame:
    """One activation. Its supplied set survives filling a missing side with nil."""
    fields: dict
    supplied: frozenset
    context: object

    def require(self, *names):
        for name in names:
            if name not in self.supplied:
                raise FormError(f"required argument missing: {name}")


def invoke_method(use, inputs, method, namespace, evaluate, obtain_depth=None, *,
                  required=(), omitted=ABSENT):
    """Invoke a selected method after positional/named mapping, once on demand.

    inputs lists the ordinary formals in DATA order. ABSENT is an unfilled
    position. The operand adapter passes None for its missing-side value.
    A direct call leaves gaps available to ordinary defaults in the receiver.
    """
    site = normalizeUse(use)
    if len(site.actuals) > len(inputs) or len(set(inputs)) != len(inputs):
        raise FormError("inconsistent input mapping")
    values = dict(zip(inputs, site.actuals))
    supplied = {key for key, value in values.items() if value is not ABSENT}
    if site.depth is not ABSENT:
        if "depth" in supplied:
            raise FormError("duplicate argument: depth")
        supplied.add("depth")
    fields = {key: values[key] if key in supplied and key in values else omitted for key in inputs}
    frame = CallFrame(fields, frozenset(supplied), site.context)
    frame.require(*required)
    # A rejected call must not obtain a deferred modifier or run the body.
    ready = prepareInvocation(site, obtain_depth)
    if ready.depth is not ABSENT:
        fields["depth"] = ready.depth
    return method.invoke(frame, namespace, evaluate)

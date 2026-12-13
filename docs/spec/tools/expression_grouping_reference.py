"""Small executable host model of the 2026-12-01 Expression contracts.

It receives graph objects, not source text. It is NOT an LMX parser, namespace,
translator or runtime. The model checks one template per operator, pure grouping,
group boundaries and a demand-controlled continuation for computed lmx.
The production target still has one main parser and one common grouper.
"""
from dataclasses import dataclass, replace
from typing import Any, Callable
from operand_depth_reference import ABSENT, prepare_operand_arguments


@dataclass(frozen=True)
class Context:
    lexical_parent: Any
    activation: Any = None


@dataclass(frozen=True)
class Binding:
    """Ready derived binding metadata, not extra public operand DATA fields."""
    name: str
    priority: int
    right_associative: bool = False
    prefix_priority: int | None = None
    attached: str | None = None
    left_name: str | None = "left"
    right_name: str | None = "right"
    required: frozenset[str] = frozenset()

    @property
    def can_start(self):
        return (self.right_name is not None and self.left_name not in self.required
                and self.attached != "right")

    @property
    def can_continue(self):
        return self.left_name is not None and self.attached != "left"

    def right_limit(self):
        return Limit(self.priority, self.right_associative)

    def prefix_limit(self):
        return Limit(self.prefix_priority if self.prefix_priority is not None
                     else self.priority, True)


@dataclass(frozen=True)
class Limit:
    priority: int | None = None
    include_equal: bool = True

    def accepts(self, binding):
        return (self.priority is None or binding.priority > self.priority
                or self.include_equal and binding.priority == self.priority)


@dataclass(frozen=True)
class Unit:
    kind: str
    node: Any
    context: Context
    raw: Any


@dataclass(frozen=True)
class GraphRange:
    owner: Any
    first: int
    stop: int


@dataclass(frozen=True)
class DecoratedOperation:
    operation: Any
    depth: Any
    origin: Any = None


@dataclass(frozen=True)
class LeftView:
    occurrence: Any
    region: Any


@dataclass(frozen=True)
class Apply:
    operation: Binding
    operation_raw: Any
    left: Any
    depth: Any
    right: Any                 # ONE plan or ABSENT, never an implicit tail Array
    context: Context
    raw: GraphRange


@dataclass(frozen=True)
class PreparedGroup:
    items: tuple


@dataclass(frozen=True)
class PreparedAtom:
    """Retain a group boundary even with zero or one item."""
    origins: tuple
    value: Any

    @property
    def raw(self): return self.origins[0].raw
    @property
    def context(self): return self.origins[0].context


@dataclass
class PreparedGraphNode:
    source: Unit
    items: tuple | None = None


@dataclass(frozen=True)
class PreparedGraphEdge:
    target: PreparedGraphNode


def prepared_value(item):
    while isinstance(item, PreparedAtom):
        item = item.value
    return item


def place_occurrence(plan):
    """The PLACE occurrence that the selected left side offers, or None when it offers none.

    An operator application offers none unless it is attached: a glued call or square is one occurrence. The grouper
    never refuses and passes the whole left group on; the assignment contract refuses a None before its first store
    (semantics 14.2 #group-assign). The adjacent occurrence is not a destination (6bdbb034f).
    """
    if isinstance(plan, (PreparedAtom, Unit)):
        return plan
    if isinstance(plan, Apply):
        return plan if plan.operation.attached is not None else None
    return plan


def left_view(region):
    return LeftView(place_occurrence(region), region)


@dataclass(frozen=True)
class LmxLink:
    """Distinct lmx-link TYPE; value is the target Structure address."""
    target: Any


@dataclass(frozen=True)
class PointerValue:
    """Host stand-in for an ordinary pointer, not the lmx-link TYPE."""
    target: Any


def address_of_link(link):
    """Model @link lowering: same target value, different TYPE, no slot address.

    This does not parse or add @call syntax, nor model general @variable.
    The caller supplies the already obtained link; it is never reevaluated.
    """
    if not isinstance(link, LmxLink):
        raise TypeError("address_of_link requires an lmx-link")
    return PointerValue(link.target)


@dataclass(frozen=True)
class DeferredOccurrence:
    """A not-yet-demanded value occurrence; this class never invokes obtain."""
    obtain: Callable
    context: Any = None


class GraphView:
    def resolve(self, node, context): raise NotImplementedError
    def is_structure(self, node): raise NotImplementedError
    def name(self, node): raise NotImplementedError
    def parent(self, node): raise NotImplementedError
    def fields(self, node): raise NotImplementedError
    def binding(self, node, context): raise NotImplementedError
    def separator_after(self, owner, index): return False

    def is_lmx(self, node): return isinstance(node, LmxLink)
    def lmx_target(self, node, context): return node.target

    def bindings(self, node, context):
        binding = self.binding(node, context)
        return () if binding is None else (binding,)


def choose_binding(view, node, context):
    """Resolve one method independently of the available sides."""
    candidates = tuple(view.bindings(node, context))
    if len(candidates) > 1:
        raise ValueError("operator binding must be resolved before grouping")
    return candidates[0] if candidates else None


class ExpansionSession:
    """Resume one occurrence stream without invoking any user computation.

    next_ready returns ABSENT at end, a DeferredOccurrence at a pending boundary,
    or one ordinary/operand occurrence. The caller establishes demand, obtains
    the pending value once, and calls resume(value). Skipped branches never need
    a session to be drained. A resumed value is classified by the SAME loop.
    """
    def __init__(self, items, view, context):
        self.items = list(items)
        self.view = view
        self.context = context
        self.index = 0
        self.pending = ABSENT
        self.completed = []

    def next_ready(self):
        while self.index < len(self.items):
            item = self.items[self.index]
            if isinstance(item, DeferredOccurrence):
                self.pending = item
                return item
            self.index += 1
            return item
        return ABSENT

    def resume(self, value):
        if self.pending is ABSENT:
            raise ValueError("no pending occurrence to resume")
        self.completed.append((self.pending, value))
        self.items[self.index] = value
        self.pending = ABSENT


class NeedsValue(RuntimeError):
    """Static host planning reached a boundary owned by demand execution."""
    def __init__(self, session, ready):
        super().__init__("resume the demanded value before planning this boundary")
        self.session, self.ready = session, tuple(ready)


class Cursor:
    def __init__(self, owner, items):
        self.owner, self.items, self.index = owner, tuple(items), 0
        self.stop = len(self.items)
    def more(self): return self.index < self.stop
    def peek(self): return self.items[self.index]
    def take(self):
        item = self.peek()
        self.index += 1
        return item


class Planner:
    def __init__(self, view, linear=False):
        self.view, self.linear = view, linear

    def classify(self, item, context):
        node = self.view.resolve(item, context)
        if not self.view.is_structure(node):
            return Unit("atom", node, context, item)
        kind = ("group" if self.view.is_lmx(item) or self.view.name(node) is None
                or self.view.parent(node) is not context.lexical_parent else "receiver")
        return Unit(kind, node, context, item)

    def plan(self, group, context):
        group = self.view.resolve(group, context)
        stream = ExpansionSession(self.view.fields(group), self.view, context)
        ready = []
        while True:
            item = stream.next_ready()
            if item is ABSENT: break
            if isinstance(item, DeferredOccurrence):
                raise NeedsValue(stream, ready)
            ready.append(item)
        return self.plan_ready(group, ready, context)

    def plan_ready(self, owner, items, context):
        cursor, result = Cursor(owner, items), []
        for end in range(1, len(cursor.items) + 1):
            if end == len(cursor.items) or self.view.separator_after(owner, end - 1):
                cursor.stop = end
                while cursor.more():
                    result.append(self._unit(cursor, Limit(), context))
        return tuple(result)

    def _node(self, item, context):
        if self.view.is_lmx(item):
            item = self.view.lmx_target(item, context)
        return self.view.resolve(item, context)

    def _binding(self, cursor, context):
        if not cursor.more(): return None
        node = self._node(cursor.peek(), context)
        if isinstance(node, DecoratedOperation):
            node = self._node(node.operation, context)
        return choose_binding(self.view, node, context)

    def _depth(self, occurrence, context):
        node = self._node(occurrence, context)
        return node.depth if isinstance(node, DecoratedOperation) else ABSENT

    def _unit(self, cursor, limit, context, only_atom=False):
        start = cursor.index
        def application(operation, raw, left, right):
            return Apply(operation, raw, left, self._depth(raw, context), right,
                         context, GraphRange(cursor.owner, start, cursor.index))
        first = self._binding(cursor, context)
        if first is None:
            left = self.classify(cursor.take(), context)
        else:
            if not first.can_start:
                raise ValueError("selected operator requires a left occurrence")
            raw = cursor.take()
            if not cursor.more(): raise ValueError("prefix requires one right occurrence")
            right = self._unit(cursor, first.prefix_limit(), context,
                               only_atom=self.linear or first.attached == "left")
            left = application(first, raw, ABSENT, right)
        while cursor.more():
            operation = self._binding(cursor, context)
            if operation is None or not operation.can_continue: break
            if only_atom and operation.right_name is not None: break
            if not self.linear and not limit.accepts(operation): break
            raw = cursor.take()
            # A side takes one occurrence. A following operation which needs
            # a left side cannot start the right occurrence here.
            following = self._binding(cursor, context)
            if (operation.right_name is not None and cursor.more()
                    and (following is None or following.can_start)):
                right = self._unit(cursor, operation.right_limit(), context,
                                   only_atom=self.linear)
            elif operation.right_name in operation.required:
                raise ValueError("selected operator requires a right occurrence")
            else:
                right = ABSENT
            left = application(operation, raw, left_view(left), right)
        return left


def normalize_expression(units, planner):
    """Group interiors are planned without removing their boundaries.

    The method later decides whether to obtain an expression value, inspect
    places or consume the complete group. There is no singleton/W/E opening.
    """
    memo, active = {}, {}
    def prepare(item):
        if id(item) in memo: return memo[id(item)]
        if isinstance(item, PreparedAtom): return item
        if isinstance(item, Unit) and item.kind == "group":
            context = Context(item.node, item.context.activation)
            key = (id(item.node), id(context.activation))
            if key in active:
                value = PreparedGraphEdge(active[key])
            else:
                anchor = PreparedGraphNode(item)
                active[key] = anchor
                try:
                    children = tuple(prepare(x) for x in planner.plan(item.node, context))
                    anchor.items = children
                    value = children[0] if len(children) == 1 else PreparedGroup(children)
                finally:
                    del active[key]
            result = PreparedAtom((item,), value)
        elif isinstance(item, Apply):
            left = item.left
            if left is not ABSENT:
                left = LeftView(prepare(left.occurrence), prepare(left.region))
            right = ABSENT if item.right is ABSENT else prepare(item.right)
            result = replace(item, left=left, right=right)
        else:
            result = item
        memo[id(item)] = result
        return result
    return tuple(prepare(x) for x in units)


@dataclass(frozen=True)
class MethodOutcome:
    value: Any
    consumed_left_region: Any = ABSENT


def receive_application(application, method, namespace, evaluate, obtain_depth=None):
    """Transport for an ALREADY DEMANDED application; never an eager scheduler.

    A returned lmx must go through ExpansionSession at the surrounding expression
    continuation. This helper does not recursively execute or flatten results.
    """
    def missing_depth(expression, context):
        raise NotImplementedError("dynamic depth requires namespace integration")
    # The selected profile resolves the common operation type by ordinary
    # admission. Grouping never guesses it from the first available side.
    common = method.operation_type(application.left, application.right, namespace)
    actuals = prepare_operand_arguments(common, application.left, application.right,
                                       depth_source=application.depth,
                                       obtain=obtain_depth or missing_depth)
    binding = application.operation
    fields = actuals.fields(binding.left_name, binding.right_name)
    outcome = method.invoke(actuals.operation_type, namespace=namespace,
                            evaluate=evaluate, **fields)
    if application.left is ABSENT: return outcome.value
    region = application.left.region
    if outcome.consumed_left_region is region: return outcome.value
    return evaluate(region, {id(outcome.consumed_left_region): outcome.value})


def expose_sequence(units, planner):
    """Preserve one argument per supplied occurrence, including sole groups."""
    return normalize_expression(tuple(units), planner)


def prepare_actuals(operation_type, left, right, make_reference, *, depth=ABSENT):
    """Keep each source in its own position, even for a missing left side."""
    return prepare_operand_arguments(
        operation_type,
        ABSENT if left is ABSENT else make_reference(left),
        ABSENT if right is ABSENT else make_reference(right),
        depth_source=depth)


def elementwise_assignment(targets, right_items, read_once, validate_all, write):
    """Receiver-owned snapshot/admit/store after selecting groups or arrays."""
    targets = tuple(targets)
    values = tuple(read_once(item) for item in right_items)
    if len(targets) != len(values):
        raise ValueError("elementwise assignment shape mismatch")
    validate_all(targets, values)
    for target, value in zip(targets, values): write(target, value)

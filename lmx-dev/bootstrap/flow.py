"""Conservative initialization analysis of the selected bootstrap entry closure.

This pass propagates presence and reference identity, never numerical values.
It executes no source methods or C calls. Branches meet, loops retain their
zero-iteration path, and a recursive edge contributes no unproved writes.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from itertools import compress
import json
import os
import time

from compiler import ensure_typed
from ctables import SIZE, STRUCTURE_REFERENCE
from model import (Field, Program, Scope, Signature, Type, _member, c_member_base, member_owner, method_parameters,
                   parse_type, pointer_depth_message, resolve, string_pointer_record)
from semantic import ASSIGNMENTS, LOGICAL
from syntax import BootstrapError, Expr, Statement, bare, destination_root, is_destination, literal_value


@dataclass(frozen=True)
class Place:
    space: str
    field: Field
    activation: int = 0
    parent: Place | None = None
    _hash: int = field(init=False, repr=False, compare=False)

    def __post_init__(self):
        object.__setattr__(self, "_hash", hash((self.space, self.field, self.activation, self.parent)))

    def __hash__(self):
        return self._hash


@dataclass(frozen=True)
class Value:
    target: Scope | Place | None = None
    type: Type | None = None


@dataclass(frozen=True)
class Cell:
    ready: bool = False
    pending: Expr | None = None
    origin: Scope | None = None
    value: Value = field(default_factory=Value)
    bindings: dict[Scope, tuple[str, int]] | None = None
    # Direct reference to one deferred fact, never another frame's cell.
    deferred_source: Place | None = None
    maybe_ready: bool = False
    unresolved_source: bool = False


@dataclass
class State:
    active: dict[Scope, int] = field(default_factory=dict)
    cells: dict[Place, Cell] = field(default_factory=dict)
    fallbacks: dict[Scope, int] = field(default_factory=dict)

    def fork(self) -> State:
        return State(dict(self.active), dict(self.cells), dict(self.fallbacks))


@dataclass
class Context:
    scope: Scope
    invocation: int = 0
    blocks: list[dict[str, Place]] = field(default_factory=list)
    bindings: dict[Scope, tuple[str, int]] = field(default_factory=dict)
    receivers: dict[str, Place] | None = None   # inside an actual: the receiving call's places (semantics 6.1.3)
    rooted: tuple[Expr, Place] | None = None    # inside such an assignment: its destination's first name and place

    def nested(self) -> Context:
        return replace(self, blocks=[*self.blocks, {}])


@dataclass
class Exit:
    kind: str
    state: State
    value: Value = field(default_factory=Value)


class _NoMatch(Exception):
    """A recorded footprint does not match the current state, so the memo cannot be used."""


def _changed(before: dict, after: dict):
    """The keys of two dicts whose entries may differ: those not held as the same key and value objects in both.  The
    comparison is of identities alone, so it calls no hash or equality of the keys."""
    if before is after:
        return ()
    old = set(zip(map(id, before), map(id, before.values())))
    new = set(zip(map(id, after), map(id, after.values())))
    differing = {key for key, _ in old ^ new}
    if not differing:
        return ()
    return [key for entries in (before, after) for key in entries if id(key) in differing]


MEMO_REPORT: dict = {}


def _first_of(outer: dict, inner: dict) -> dict:
    """The union of two footprints, where the outer entries come first; it reuses the larger dict, so a chain of nested
    regions passes each entry up at the cost of the smaller side."""
    if len(inner) > len(outer):
        inner.update(outer)
        return inner
    for key in inner.keys() - outer.keys():
        outer[key] = inner[key]
    return outer


@dataclass
class _Recorder:
    """The footprint of one callee region being analysed: pre-states at first touch and the call states it tests.

    deps records, for each call state the region tests against the call stack, whether that state was on the stack
    outside the region. A state whose every occurrence lies inside the region is fixed by the region and is not recorded.
    """

    target: Scope
    serial0: int
    table: dict
    callbacks: int
    key: tuple = ()
    depth: int = 0
    deps: dict = field(default_factory=dict)
    pre: dict = field(default_factory=dict)
    owners: dict = field(default_factory=dict)
    snapshot: dict = field(default_factory=dict)
    active_snapshot: dict = field(default_factory=dict)
    fallback_snapshot: dict = field(default_factory=dict)
    recursions: int = 0  # the recursive calls counted when it began
    shape: tuple = ()    # the lexical bindings of its context, owner and kind


@dataclass(frozen=True, slots=True)
class _Memo:
    """A region outcome in symbolic form: the footprint to check, the effects to replay, and the returned value.

    A region that met no call already on the stack depends on the state only through its footprint and on the stack only
    through its callees (itself among them): it is found by its footprint, whatever the call state, and replays where none
    of them is on the stack.  A recursive region replays at its call state, with the stack answering as in deps."""

    footprint: tuple
    owners: tuple
    effects: tuple
    owner_effects: tuple
    returned: tuple
    had_exits: bool
    width: int
    deps: tuple
    entry: tuple
    callees: int = 0
    off: int = 0         # the targets a replay needs off the stack
    recursive: bool = True


def _number_table(state: State, context: Context) -> dict:
    table = {number: ("act", owner, "fallback" if state.fallbacks.get(owner) == number else "data")
             for owner, number in state.active.items()}
    table[context.invocation] = ("self",)
    for owner, (space, number) in context.bindings.items():
        if space == "fallback":
            table[number] = ("fb", owner)
    return table


def _sym_number(number: int, table: dict, serial0=None, serial_end=None) -> tuple:
    symbol = table.get(number)
    if symbol is not None:
        return symbol
    if serial0 is not None and serial0 < number <= serial_end:
        return ("new", number - serial0)
    return ("raw", number)


def _sym_place(place: Place, table: dict, serial0=None, serial_end=None) -> tuple:
    parent = None if place.parent is None else _sym_place(place.parent, table, serial0, serial_end)
    return ("P", place.space, place.field, _sym_number(place.activation, table, serial0, serial_end), parent)


def _sym_value(value: Value, table: dict, serial0=None, serial_end=None) -> tuple:
    target = value.target
    if target is None:
        symbol = None
    elif isinstance(target, Scope):
        symbol = ("S", target)
    else:
        symbol = _sym_place(target, table, serial0, serial_end)
    return (symbol, value.type)


def _sym_cell(cell: Cell, table: dict, serial0=None, serial_end=None) -> tuple:
    bindings = None
    if cell.bindings is not None:
        bindings = frozenset((owner, (space, _sym_number(number, table, serial0, serial_end)))
                             for owner, (space, number) in cell.bindings.items())
    fact = None if cell.deferred_source is None else _sym_place(cell.deferred_source, table, serial0, serial_end)
    return (cell.ready, cell.pending, cell.origin, _sym_value(cell.value, table, serial0, serial_end), bindings,
            fact, cell.maybe_ready, cell.unresolved_source)


def _has_new(symbol) -> bool:
    if symbol is None:
        return False
    if symbol[0] == "new":
        return True
    if symbol[0] == "P":
        return _has_new(symbol[3]) or _has_new(symbol[4])
    return False


def _concrete_number(symbol, state: State, context: Context, base):
    kind = symbol[0]
    if kind == "act":
        number = state.active.get(symbol[1])
        if number is None:
            raise _NoMatch()
        space = "fallback" if state.fallbacks.get(symbol[1]) == number else "data"
        if len(symbol) > 2 and symbol[2] != space:
            raise _NoMatch()
        return number
    if kind == "self":
        return context.invocation
    if kind == "fb":
        binding = context.bindings.get(symbol[1])
        if binding is None or binding[0] != "fallback":
            raise _NoMatch()
        return binding[1]
    if kind == "new":
        if base is None:
            raise _NoMatch()
        return base + symbol[1]
    return symbol[1]


def _concrete_place(symbol, state: State, context: Context, base) -> Place:
    _, space, field_, number, parent = symbol
    return Place(space, field_, _concrete_number(number, state, context, base),
                 None if parent is None else _concrete_place(parent, state, context, base))


def _concrete_value(symbol, state: State, context: Context, base) -> Value:
    target, typ = symbol
    if target is None:
        concrete = None
    elif target[0] == "S":
        concrete = target[1]
    else:
        concrete = _concrete_place(target, state, context, base)
    return Value(concrete, typ)


def _concrete_cell(symbol, state: State, context: Context, base) -> Cell:
    ready, pending, origin, value, bindings, fact, maybe_ready, unresolved_source = symbol
    concrete_bindings = None
    if bindings is not None:
        concrete_bindings = {owner: (space, _concrete_number(number, state, context, base))
                             for owner, (space, number) in bindings}
    deferred = None if fact is None else _concrete_place(fact, state, context, base)
    return Cell(ready, pending, origin, _concrete_value(value, state, context, base), concrete_bindings,
                deferred, maybe_ready, unresolved_source)


def _unwrap(expr: Expr) -> Expr:
    while expr.kind == "group" and len(expr.args) == 1:
        expr = expr.args[0]
    return expr


def _path(expr: Expr) -> str | None:
    expr = _unwrap(expr)
    if expr.kind == "name":
        return str(expr.value)
    if expr.kind == "path" and expr.token is not None and expr.token.text == "\\":
        head = _path(expr.args[0])
        return head + "\\" + str(expr.value) if head is not None else None
    return None


def _c_name(expr: Expr) -> str | None:
    expr = _unwrap(expr)
    if expr.kind == "name" and str(expr.value).startswith("c."):
        return str(expr.value)[2:]
    return None


class FlowMemory:
    """What the flow analyses of one program may keep for the next entry of a batch (batch.py).

    Each of these facts is a property of a callee region or of a method, not of the entry that reached it: the recorded
    regions (memo, free, and the symbols and bits they are written in), the proof that a native leaf is cacheable and its
    summary, and the callbacks already checked in isolation (check_callback gives each its own empty call stack and state). A
    recorded region replays only where the state it read is the same, whichever entry is running.
    """

    def __init__(self):
        self.memo: dict = {}
        self.free: dict = {}
        self.symbols: dict = {}
        self.target_bits: dict = {}
        self.shape_bits: dict = {}
        self.leaf_inputs: dict = {}
        self.leaf_owners: dict = {}
        self.leaf_summaries: dict = {}
        self.callback_complete: set = set()


class _Analysis:
    def __init__(self, program: Program, diagnostics: bool = False, memory: FlowMemory | None = None):
        ensure_typed(program)
        memory = FlowMemory() if memory is None else memory
        self.program = program
        self.serial = 0
        self.calls: list[tuple] = []
        self.call_positions: dict[tuple, list[int]] = {}
        self.contexts: list[Context] = []
        self.preparing: list[set[Place]] = []
        self.initializing: set[Place] = set()
        self.leaf_inputs: dict[Scope, set[Field] | None] = memory.leaf_inputs
        self.leaf_owners: dict[Scope, set[Scope]] = memory.leaf_owners
        self.leaf_summaries: dict[Scope, Value] = memory.leaf_summaries
        self.callback_complete: set[tuple[Scope, Type | None]] = memory.callback_complete
        self.callback_pending: set[tuple[Scope, Type | None]] = set()
        self.diagnostics = diagnostics
        self.call_count = self.leaf_cache_hits = self.callback_hits = 0
        self.max_cells = self.max_depth = 0
        self.started = time.monotonic() if diagnostics else 0.0
        self.next_progress = self.started
        self.recorders: list[_Recorder] = []
        self.memo: dict[Scope, dict[tuple, list[_Memo]]] = memory.memo
        # the regions that met no call on the stack, by target and binding shape, then by the places they read
        self.free: dict[tuple, dict] = memory.free
        # the targets on the call stack, one bit each; of the open region, the targets it has called and those the
        # memos it replayed need off the stack; and the recursive calls counted so far
        self.target_bits: dict[Scope, int] = memory.target_bits
        self.stack_counts: dict[Scope, int] = {}
        self.stack_targets = 0
        self.collected = 0
        self.kept_off = 0
        self.recursions = 0
        # A large entry stores millions of references to a few thousand memo symbols and cell shapes: equal symbols are
        # one object, and each distinct shape of a call state is one bit of its set
        self.symbols: dict = memory.symbols
        self.shape_bits: dict[tuple, int] = memory.shape_bits
        self.memo_enabled = os.environ.get("LMX_BOOTSTRAP_FLOW_MEMO", "1") != "0"
        self.memo_verify = self.memo_enabled and os.environ.get("LMX_BOOTSTRAP_FLOW_MEMO_VERIFY") == "1"
        self.callback_touches = 0
        self.backedges = 0
        self.memo_stats = {"regions": 0, "stored": 0, "hits": 0, "free_hits": 0, "refused": 0, "invalid": 0,
                           "verified": 0, "mismatches": 0, "unrecorded": 0}
        self.memo_mismatch_log: list[dict] = []

    def _touch(self, place: Place, state: State) -> None:
        # a touch is recorded in the innermost region; the region passes it to the one around it when it ends
        if self.recorders:
            pre = self.recorders[-1].pre
            if place not in pre:
                pre[place] = state.cells.get(place)

    def _touch_owner(self, owner: Scope, state: State) -> None:
        if self.recorders:
            owners = self.recorders[-1].owners
            if owner not in owners:
                owners[owner] = state.active.get(owner)

    def _close_region(self) -> None:
        """The innermost region ends: what it saw first the region around it has seen first too, unless it had already."""
        child = self.recorders.pop()
        if self.recorders:
            parent = self.recorders[-1]
            parent.pre = _first_of(parent.pre, child.pre)
            parent.owners = _first_of(parent.owners, child.owners)

    def _mark_backedge(self) -> None:
        self.backedges += 1
        self.recursions += 1

    def _stack_query(self, key: tuple) -> bool:
        """Whether a call state is on the call stack. Each enclosing region records the dependency this query has on the
        stack outside itself, so a recorded region can be replayed only where the same call states are on the stack."""
        positions = self.call_positions.get(key)
        for recorder in self.recorders:
            if positions and positions[0] >= recorder.depth:
                continue
            recorder.deps.setdefault(key, bool(positions))
        return bool(positions)

    def _pop_position(self, key: tuple) -> None:
        positions = self.call_positions[key]
        positions.pop()
        if not positions:
            del self.call_positions[key]

    def _memo_begin(self, target: Scope, context: Context, state: State, key: tuple) -> _Recorder:
        return _Recorder(target, self.serial, _number_table(state, context), self.callback_touches,
                         key=key, depth=len(self.calls), snapshot=dict(state.cells), active_snapshot=dict(state.active),
                         fallback_snapshot=dict(state.fallbacks),
                         recursions=self.recursions, shape=self._shape(context))

    def _target_bit(self, target: Scope) -> int:
        bit = self.target_bits.get(target)
        if bit is None:
            bit = self.target_bits[target] = 1 << len(self.target_bits)
        return bit

    def _shape(self, context: Context) -> tuple:
        return tuple((id(owner), space) for owner, (space, _) in context.bindings.items())

    def _memo_find(self, target: Scope, context: Context, state: State, call_state: tuple):
        entries = self.memo.get(target, {}).get(call_state)
        if not entries:
            return None
        table = _number_table(state, context)
        resolved: dict = {}
        for memo in entries:
            if self.stack_targets & memo.off:
                continue
            if any(bool(self.call_positions.get(key)) != on_stack for key, on_stack in memo.deps):
                continue
            if self._memo_matches(memo, state, context, table, resolved):
                return memo
        return None

    def _free_find(self, target: Scope, context: Context, state: State):
        """A region that met no call on the stack, whose places and owners hold what it read."""
        groups = self.free.get((target, self._shape(context)))
        if not groups:
            return None
        table = _number_table(state, context)
        resolved: dict = {}   # a place symbol -> the symbol of its cell in this state, or _NoMatch where it does not resolve
        for order, owner_order, entries in groups.values():
            try:
                cells = []
                for place_symbol in order:
                    if place_symbol in resolved:
                        symbol = resolved[place_symbol]
                    else:
                        try:
                            cell = state.cells.get(_concrete_place(place_symbol, state, context, None))
                        except _NoMatch:
                            cell = _NoMatch
                        symbol = _NoMatch if cell is _NoMatch else (None if cell is None else _sym_cell(cell, table))
                        resolved[place_symbol] = symbol
                    if symbol is _NoMatch:
                        raise _NoMatch()
                    cells.append(symbol)
                owners = []
                for owner in owner_order:
                    current = state.active.get(owner)
                    owners.append(None if current is None else table.get(current, ("raw", current)))
                found = entries.get((tuple(cells), tuple(owners)), ())
            except (_NoMatch, TypeError):   # TypeError: a pending initializer is an unhashable Expr
                continue
            for memo in found:
                if not self.stack_targets & memo.off:
                    return memo
        return None

    def _free_add(self, key: tuple, memo: _Memo) -> bool:
        try:
            places = tuple(place for place, _ in memo.footprint)
            owners = tuple(owner for owner, _ in memo.owners)
            groups = self.free.setdefault(key, {})
            group = groups.get((frozenset(places), frozenset(owners)))
            if group is None:
                group = groups[frozenset(places), frozenset(owners)] = (places, owners, {})
            order, owner_order, entries = group
            cells, pre = dict(memo.footprint), dict(memo.owners)
            entries.setdefault((tuple(cells[place] for place in order), tuple(pre[owner] for owner in owner_order)),
                               []).append(memo)
            return True
        except TypeError:   # a pending initializer is an unhashable Expr
            return False

    def _memo_matches(self, memo: _Memo, state: State, context: Context, table: dict, resolved: dict) -> bool:
        for owner, symbol in memo.owners:
            current = state.active.get(owner)
            now = None if current is None else table.get(current, ("raw", current))
            if now != symbol:
                return False
        for place_symbol, cell_symbol in memo.footprint:
            if place_symbol in resolved:
                now = resolved[place_symbol]
                if now is _NoMatch:
                    return False
            else:
                try:
                    place = _concrete_place(place_symbol, state, context, None)
                except _NoMatch:
                    now = _NoMatch
                else:
                    cell = state.cells.get(place)
                    now = None if cell is None else _sym_cell(cell, table)
                resolved[place_symbol] = now
                if now is _NoMatch:
                    return False
            if cell_symbol is None:
                if now is not None:
                    return False
            elif now is None or now != cell_symbol:
                return False
        return True

    def _memo_apply(self, memo: _Memo, context: Context, state: State, advance: bool):
        base = self.serial
        places = [(_concrete_place(place_symbol, state, context, base), cell_symbol)
                  for place_symbol, cell_symbol in memo.effects]
        if self.recorders:
            for place_symbol, _ in memo.footprint:
                self._touch(_concrete_place(place_symbol, state, context, base), state)
            for place, _ in places:
                self._touch(place, state)
            for owner, _ in memo.owners:
                self._touch_owner(owner, state)
            for owner, _ in memo.owner_effects:
                self._touch_owner(owner, state)
        for owner, symbol in memo.owner_effects:
            state.active[owner] = _concrete_number(symbol, state, context, base)
        for place, cell_symbol in places:
            state.cells[place] = _concrete_cell(cell_symbol, state, context, base)
        returned = _concrete_value(memo.returned, state, context, base)
        if advance:
            self.serial = base + memo.width
        return returned, memo.had_exits

    def _memo_note(self, memo: _Memo) -> None:
        self.memo_stats["hits"] += 1
        self.collected |= memo.callees
        self.kept_off |= memo.off
        if memo.recursive:
            self.recursions += 1
            for key, _ in memo.deps:
                self._stack_query(key)

    def _memo_store(self, recorder: _Recorder, state: State, returned: Value, had_exits: bool) -> None:
        self.memo_stats["regions"] += 1
        if recorder.fallback_snapshot != state.fallbacks:
            self.memo_stats["invalid"] += 1
            return
        if recorder.callbacks != self.callback_touches:
            self.memo_stats["invalid"] += 1
            return
        for place in _changed(recorder.snapshot, state.cells):
            if recorder.snapshot.get(place) is not state.cells.get(place) and place not in recorder.pre:
                self.memo_stats["unrecorded"] += 1
                return
        for owner in set(recorder.active_snapshot) | set(state.active):
            if recorder.active_snapshot.get(owner) != state.active.get(owner) and owner not in recorder.owners:
                self.memo_stats["unrecorded"] += 1
                return
        table, serial0, serial_end = recorder.table, recorder.serial0, self.serial
        footprint = []
        effects = []
        for place, pre in recorder.pre.items():
            post = state.cells.get(place)
            if pre is not None and post is None:
                self.memo_stats["refused"] += 1
                return
            symbol_place = _sym_place(place, table, serial0, serial_end)
            if post is not None:
                effects.append(self._shared((symbol_place, _sym_cell(post, table, serial0, serial_end))))
            if pre is not None:
                footprint.append(self._shared((symbol_place, _sym_cell(pre, table, serial0, serial_end))))
            elif not _has_new(symbol_place):
                footprint.append(self._shared((symbol_place, None)))
        owner_footprint = []
        owner_effects = []
        for owner, pre in recorder.owners.items():
            post = state.active.get(owner)
            if pre is not None and post is None:
                self.memo_stats["refused"] += 1
                return
            owner_footprint.append((owner, None if pre is None else _sym_number(pre, table, serial0, serial_end)))
            if post is not None:
                owner_effects.append((owner, _sym_number(post, table, serial0, serial_end)))
        recursive = self.recursions != recorder.recursions
        memo = _Memo(
            self._shared(tuple(footprint)), self._shared(tuple(owner_footprint)), self._shared(tuple(effects)),
            self._shared(tuple(owner_effects)), self._shared(_sym_value(returned, table, serial0, serial_end)),
            had_exits, serial_end - serial0,
            self._shared(tuple(map(self._shared, recorder.deps.items()))) if recursive else (), recorder.key,
            self._shared(self.collected), self._shared(self.kept_off if recursive else self.collected), recursive)
        if recursive or not self._free_add((recorder.target, recorder.shape), memo):
            self.memo.setdefault(recorder.target, {}).setdefault(recorder.key, []).append(memo)
        self.memo_stats["stored"] += 1

    def _shared(self, symbol):
        """The one object of an equal symbol.  A cell with a pending initializer holds an unhashable Expr: it stays."""
        try:
            return self.symbols.setdefault(symbol, symbol)
        except TypeError:
            return symbol

    def _memo_verify(self, target: Scope, shadow: State, shadow_returned: Value, shadow_exits: bool,
                     state: State, returned: Value, had_exits: bool) -> None:
        self.memo_stats["verified"] += 1
        left = State(dict(state.active), dict(state.cells), dict(state.fallbacks))
        right = State(dict(shadow.active), dict(shadow.cells), dict(shadow.fallbacks))
        self.retire(left, returned, touch=False)
        self.retire(right, shadow_returned, touch=False)
        parts = {
            "exits": had_exits == shadow_exits,
            "returned": returned == shadow_returned,
            "active": left.active == right.active,
            "fallbacks": left.fallbacks == right.fallbacks,
            "cells": left.cells == right.cells,
        }
        if all(parts.values()):
            return
        self.memo_stats["mismatches"] += 1
        if len(self.memo_mismatch_log) < 20:
            differing = sorted(str(place.field.name) for place in set(left.cells) ^ set(right.cells)
                               if place.field is not None)
            self.memo_mismatch_log.append({
                "target": ".".join(target.path),
                "parts": [name for name, same in parts.items() if not same],
                "differingPlaces": differing[:12],
            })

    def report_progress(self, target: Scope, state: State, status="running") -> None:
        now = time.monotonic()
        record = {"event": "lmx-bootstrap-flow", "status": status,
                  "elapsedSeconds": round(now-self.started, 3), "calls": self.call_count,
                  "nativeLeafCacheHits": self.leaf_cache_hits, "callbackHits": self.callback_hits,
                  "callbackComplete": len(self.callback_complete), "callbackPending": len(self.callback_pending),
                  "maxCells": self.max_cells, "maxDepth": self.max_depth,
                  "cells": len(state.cells), "depth": len(self.calls),
                  "resolutionFacts": len(self.program.resolutions), "path": "\\".join(target.path),
                  "sourceStack": ["\\".join(context.scope.path) for context in self.contexts],
                  "pendingCallbackPaths": sorted("\\".join(item.path) for item, _ in self.callback_pending)}
        # The worker captures ordinary stderr to locate a semantic refusal.
        # Diagnostics deliberately use fd2 without entering that message buffer.
        os.write(2, (json.dumps(record, sort_keys=True)+"\n").encode("utf-8"))
        self.next_progress = now+30.0

    def check_callback(self, target: Scope, argument: Value, actual: Expr) -> None:
        """Check an isolated entry once for its exact empty input state.

        The explicit actual is read by the caller before this operation. Each
        entry receives only its TYPE, with no tracked alias or active DATA.
        Its call stack is private too: an ordinary caller's recursive proof
        cannot stand in for checking the fresh callback activation. Recursive
        callback edges revisit the same entry contract and promise no writes
        to the creator's analyzer state.
        """
        self.callback_touches += 1
        key = (target, argument.type)
        if key in self.callback_complete or key in self.callback_pending:
            if self.diagnostics:
                self.callback_hits += 1
            return
        self.callback_pending.add(key)
        previous = self.calls, self.contexts, self.initializing, self.preparing
        self.calls, self.contexts, self.initializing, self.preparing = [], [], set(), []
        try:
            if len(method_parameters(target)) == 1:   # else the compiler refuses the callback
                self.call(target, [(0, actual, actual.token)], Context(target), State(),
                          supplied=[Value(type=argument.type)])
            self.callback_complete.add(key)
        finally:
            self.calls, self.contexts, self.initializing, self.preparing = previous
            self.callback_pending.remove(key)

    def native_leaf_inputs(self, target: Scope) -> set[Field] | None:
        """Prove native helper trees with initialized, unaliased inputs.

        This is a cache eligibility proof over the existing expression tree,
        not a source evaluator. Direct acyclic calls must supply every formal;
        their free lexical reads remain inputs of this proof. Nested receiving
        DATA must be private at the actual invocation. There are no DATA writes
        or tracked addresses, and C storage stays opaque under the normal flow
        contract. Every body is fully checked before its result can be reused.
        """
        if target in self.leaf_inputs:
            return self.leaf_inputs[target]
        self.leaf_inputs[target] = None
        def native(typ):
            return (typ is None or typ.kind in {"void", "scalar", "c"}
                    or typ.kind == "pointer" and (typ.target is None or native(typ.target)))
        if (not native(target.parent.result if target.parent else None)
                or any(not native(item.type) for item in method_parameters(target))):
            return None
        statements = []
        def collect(items):
            for stmt in items:
                if id(stmt) not in self.program.semantic_closers:
                    statements.append(stmt)
                    collect(stmt.children)
        collect(target.statements)
        locals_ = [item for stmt in statements for item in self.program.code_fields(stmt)]
        local_names = {item.name for item in locals_}
        # A name declared again in a sibling block is the same local for this proof: the names only tell a local from an
        # input, every local must be native, and a name that is also an ancestor field is refused just below.
        if any(not native(item.type) for item in locals_):
            return None
        ancestor = target.parent
        while ancestor is not None:
            if local_names.intersection(ancestor.fields):
                return None
            ancestor = ancestor.parent
        inputs = set()
        owners = set()
        def expression(expr):
            if expr is None:
                return True
            if expr.kind == "name":
                name = str(expr.value)
                if name.startswith("c.") or name in local_names:
                    return True
                try:
                    item = resolve(target, name, self.program, token=expr.token)
                except BootstrapError:
                    return False
                if not isinstance(item, Field) or not native(item.type):
                    return False
                inputs.add(item)
                return True
            if expr.kind == "call":
                analysis = self.stored(expr)
                if analysis is None or analysis.callee is None or analysis.actuals is None:
                    return False
                if analysis.callee.kind == "operator":
                    return True   # sizeof and its kin read nothing at run time
                if analysis.callee.kind == "door":
                    if _c_name(expr.args[0]) is None:   # the sys\c forms and length are not proved
                        return False
                    return all(expression(actual.args[0] if actual.kind == "named" else actual)
                               for actual in expr.args[1:])
                if analysis.callee.kind != "method":
                    return False
                callee = analysis.callee.scope
                try:
                    nested_inputs = self.native_leaf_inputs(callee)
                    if nested_inputs is None:
                        return False
                    mapping = self.actual_mapping(callee, analysis.actuals)
                except BootstrapError:
                    return False
                parameters = set(method_parameters(callee))
                # every formal supplied; an assignment that supplies nothing writes DATA and rules the proof out
                if {item for item, _ in mapping} != parameters:
                    return False
                # Actual expressions and local initializers can themselves
                # contain calls. Collect their inputs and owners as well.
                if not all(expression(actual) for _, actual in mapping):
                    return False
                inputs.update(nested_inputs - parameters)
                if callee.parent is not None:
                    owners.add(callee.parent)
                owners.update(self.leaf_owners[callee])
                return True
            if expr.kind == "cast" and not native(parse_type(expr.value, target, self.program)):
                return False
            if expr.kind == "unary" and expr.value == "@":
                # A native field address is opaque. An address of an LMX
                # scalar/local would transport a tracked alias and is excluded.
                return expr.args[0].kind == "path" and expression(expr.args[0])
            modifying = (expr.kind == "binary" and expr.value in ASSIGNMENTS
                or expr.kind in {"unary", "postfix"} and expr.value in {"++", "--"})
            if modifying:
                destination = _unwrap(expr.args[0])
                if destination.kind == "name" and destination.value not in local_names:
                    return False
            return all(expression(arg) for arg in expr.args)
        for stmt in statements:
            tokens = stmt.tokens
            name = tokens[0].text
            if name in {"else", "break", "continue"}:
                continue
            expressions = ([expr for _, _, expr in self.program.code_steps(stmt)]
                           if id(stmt) in self.program.code_head_groups
                           else [self.program.statement_expression(stmt)])
            if not all(expression(expr) for expr in expressions):
                return None
        self.leaf_inputs[target] = inputs
        self.leaf_owners[target] = owners
        return inputs

    def leaf_ready(self, inputs: set[Field], context: Context, state: State,
                   created: set[Place]) -> bool:
        for item in inputs:
            binding = context.bindings.get(item.scope)
            if binding is None:
                return False
            space, activation = binding
            place = Place(space, item, activation)
            self._touch(place, state)
            if place not in state.cells:
                created.add(place)
            cell = self.cell(place, state)
            if not cell.ready or cell.value.target is not None:
                return False
        return True

    def fresh(self) -> int:
        self.serial += 1
        return self.serial

    def context(self, scope: Scope, state: State) -> Context:
        bindings: dict[Scope, tuple[str, int]] = {}
        owner = scope.parent if scope.is_method else scope
        while owner is not None:
            self._touch_owner(owner, state)
            if owner in state.active:
                space = "fallback" if state.fallbacks.get(owner) == state.active[owner] else "data"
                bindings[owner] = (space, state.active[owner])
            else:
                bindings[owner] = ("fallback", self.fresh())
            owner = owner.parent
        return Context(scope, self.fresh(), [{}] if scope.is_method else [], bindings)

    def call_state(self, target: Scope, state: State) -> tuple:
        """Memoize presence/alias states, not recursive invocation numbers."""
        def place_shape(place: Place) -> tuple:
            return (place.space, id(place.field), place_shape(place.parent) if place.parent else ())

        def value_shape(value: Value) -> tuple:
            if isinstance(value.target, Scope):
                return ("method", id(value.target))
            if isinstance(value.target, Place):
                pointed = state.cells.get(value.target)
                return ("place", place_shape(value.target),
                        pointed.ready if pointed is not None else None,
                        pointed.pending is not None if pointed is not None else None)
            return ()

        shapes = 0    # the set of the cell shapes, one bit of shape_bits each
        for place, cell in state.cells.items():
            if place.space in {"local", "fallback"}:
                continue
            if place.space == "data" and state.active.get(place.field.scope) != place.activation:
                continue
            fact = state.cells.get(cell.deferred_source) if cell.deferred_source is not None else None
            fact_shape = (() if fact is None else
                          (place_shape(cell.deferred_source), fact.ready, fact.maybe_ready,
                           fact.pending is not None, value_shape(fact.value)))
            shape = (place_shape(place), cell.ready, cell.maybe_ready, cell.unresolved_source,
                     cell.pending is not None, fact_shape, value_shape(cell.value))
            bit = self.shape_bits.get(shape)
            if bit is None:
                bit = self.shape_bits[shape] = 1 << len(self.shape_bits)
            shapes |= bit
        spaces = frozenset(owner for owner, number in state.fallbacks.items() if state.active.get(owner) == number)
        return (target, shapes, spaces)

    def graph_place(self, item: Field) -> Place:
        return Place("graph", item)

    def retire(self, state: State, returned: Value, touch: bool = True) -> None:
        """Drop facts for unreachable completed activations, retaining aliases.

        These are analyzer facts, not runtime objects. Keeping dead call locals
        made every later branch copy the entire call history. Active DATA,
        lexical fallback bindings, source graph places and explicit pointers
        remain roots; a pointer result is retained until its caller receives it.
        """
        invocations = {context.invocation for context in self.contexts}
        bindings = {(owner, space, activation) for context in self.contexts
                    for owner, (space, activation) in context.bindings.items()}
        bound = None
        roots = [place for place in state.cells if place.space == "graph"
                 or place.space == "data" and state.active.get(place.field.scope) == place.activation
                 or place.space == "local" and place.activation in invocations
                 or (place.field.scope, place.space, place.activation) in bindings]
        roots.extend(place for frame in self.preparing for place in frame)
        if isinstance(returned.target, Place):
            roots.append(returned.target)
        live = set()
        while roots:
            place = roots.pop()
            if place in live:
                continue
            live.add(place)
            if place.parent is not None:
                roots.append(place.parent)
            cell = state.cells.get(place)
            if cell is None:
                continue
            if isinstance(cell.value.target, Place):
                roots.append(cell.value.target)
            if cell.deferred_source is not None:
                roots.append(cell.deferred_source)
            for owner, (space, activation) in (cell.bindings or {}).items():
                if bound is None:
                    bound = {}
                    for candidate in state.cells:
                        bound.setdefault((candidate.field.scope, candidate.space, candidate.activation), []).append(candidate)
                roots.extend(bound.get((owner, space, activation), ()))
        dead = [place for place in state.cells if place not in live]
        if not dead:
            return
        if touch and self.recorders:
            for place in dead:
                self._touch(place, state)
        cells = dict(state.cells)
        for place in dead:
            del cells[place]
        state.cells = cells

    def cell(self, place: Place, state: State) -> Cell:
        self._touch(place, state)
        if place in state.cells:
            return state.cells[place]
        item = place.field
        graph = place.space in {"graph", "member"}
        source = None
        if place.space in {"data", "fallback"}:
            source_place = self.graph_place(item)
            self._touch(source_place, state)
            source = state.cells.get(source_place)
        if source is not None and source.ready and item.type.kind in {"scalar", "pointer", "record"}:
            # A new activation sees a terminal source value as it exists now.
            # The early return above preserves an already-active DATA place.
            cell = Cell(True, value=Value(source.value.target, item.type))
        elif item.type.kind == "array" and item.init is not None and place.space in {"data", "fallback"}:
            # The descriptor is an own place, but an initializer can have
            # effects and must be analyzed when that value is demanded.
            fact = Place("fact", item, place.activation, place.parent)
            self._touch(fact, state)
            state.cells[fact] = Cell(False, item.init, item.scope, Value(type=item.type))
            cell = Cell(deferred_source=fact)
        elif item.type.kind == "array":
            # An Array place owns its descriptor; an Array actual copies into
            # it. An explicit pointer to Array separately transports an alias.
            cell = Cell(True, value=Value(place, item.type))
        # a string given to a pointer is a record (the record rule of 8 December); any other string taken by a pointer place
        # is converted to an address, and the written field holds no ready value
        elif literal_value(item.init) and not (place.space == "graph" and bare(item.init).kind == "string"
                                               and not string_pointer_record(item.type, item.init)):
            cell = Cell(True, value=Value(type=item.type))
        elif item.init is not None and not graph:
            if place.space in {"data", "fallback"}:
                fact = Place("fact", item, place.activation, place.parent)
                self._touch(fact, state)
                state.cells[fact] = Cell(False, item.init, item.scope, Value(type=item.type))
                cell = Cell(deferred_source=fact)
            else:
                cell = Cell(False, item.init, item.scope, Value(type=item.type))
        elif item.init is not None and item.type.kind == "pointer":
            # An address initializer can be resolved without evaluating code.
            candidate = _unwrap(item.init)
            if candidate.kind == "unary" and candidate.value == "@":
                candidate = candidate.args[0]
            path = _path(candidate)
            if path is not None:
                target = resolve(item.scope, path, self.program)
                if isinstance(target, Scope):
                    cell = Cell(True, value=Value(target, item.type))
                else:
                    # A place address needs its execution binding. The source
                    # retains that computation rather than a ready pointer.
                    cell = Cell()
            else:
                cell = Cell()
        else:
            cell = Cell()
        state.cells[place] = cell
        return cell

    def read(self, place: Place, context: Context, state: State, expr: Expr) -> Value:
        cell = self.cell(place, state)
        if cell.unresolved_source:
            raise BootstrapError("branch-dependent deferred input has no proven source", expr.token)
        if cell.maybe_ready:
            # Only the pending arm demands the initializer. Meet its effects
            # with the already-ready arm before recording the place as ready.
            pending_state = state.fork()
            pending_state.cells[place] = replace(cell, maybe_ready=False)
            pending_value = self.read(place, context, pending_state, expr)
            merged = self.meet([state, pending_state])
            self.overwrite(state, merged)
            target = cell.value.target if cell.value.target == pending_value.target else None
            value = Value(target, place.field.type)
            state.cells[place] = Cell(True, value=value)
            return value
        if not cell.ready and cell.deferred_source is not None:
            fact = cell.deferred_source
            fact_cell = state.cells.get(fact)
            if fact_cell is None or fact.space != "fact" or fact_cell.deferred_source is not None:
                raise BootstrapError("demanded inherited deferred input needs a proven source", expr.token)
            value = self.read(fact, context, state, expr)
            updated = state.cells.get(place)
            if updated is not None and updated.ready and updated.deferred_source is None:
                return updated.value
            target = place if place.field.type.kind == "array" else value.target
            cell = Cell(True, origin=cell.origin, value=Value(target, place.field.type))
            state.cells[place] = cell
        if not cell.ready and cell.pending is not None:
            if place in self.initializing:
                raise BootstrapError("cyclic demanded initializer in the bootstrap closure", expr.token)
            self.initializing.add(place)
            saved_owners = {}
            try:
                origin = Context(cell.origin or context.scope, bindings=cell.bindings or context.bindings)
                if place.space == "fact":
                    for owner, (space, activation) in origin.bindings.items():
                        self._touch_owner(owner, state)
                        saved_owners[owner] = (state.active.get(owner), state.fallbacks.get(owner))
                        state.active[owner] = activation
                        if space == "fallback":
                            state.fallbacks[owner] = activation
                        else:
                            state.fallbacks.pop(owner, None)
                value = self.expression(cell.pending, origin, state)
            finally:
                for owner, (previous, previous_fallback) in saved_owners.items():
                    self._touch_owner(owner, state)
                    if previous is None:
                        state.active.pop(owner, None)
                    else:
                        state.active[owner] = previous
                    if previous_fallback is None:
                        state.fallbacks.pop(owner, None)
                    else:
                        state.fallbacks[owner] = previous_fallback
                self.initializing.remove(place)
            cell = Cell(True, origin=cell.origin, value=Value(value.target, place.field.type))
            state.cells[place] = cell
        if not cell.ready:
            raise BootstrapError(f"read of uninitialized place {place.field.name!r}", expr.token)
        return cell.value

    def bare(self, name: str, context: Context, state: State, expr: Expr) -> Scope | Signature | Place:
        if expr.kind == "lexical":
            return context.scope.parent if context.scope.is_method and context.scope.parent else context.scope
        for block in reversed(context.blocks):
            if name in block:
                return block[name]
        item = resolve(context.scope, name, self.program, token=expr.token)
        if not isinstance(item, Field):
            return item
        if item.scope.is_method:
            # The complete source is visible to name analysis, but a CODE local
            # is a place only after its declaration has been reached.
            raise BootstrapError(f"local {name!r} is read before its declaration", item.node.tokens[0])
        if item.scope not in context.bindings:
            raise BootstrapError(f"no lexical binding context for {name!r}", expr.token)
        space, activation = context.bindings[item.scope]
        place = Place(space, item, activation)
        cell = self.cell(place, state)
        if cell.deferred_source is not None:
            fact = state.cells.get(cell.deferred_source)
            if fact is not None and fact.bindings is None:
                self._touch(cell.deferred_source, state)
                state.cells[cell.deferred_source] = replace(fact, bindings=context.bindings)
        if cell.pending is not None and cell.bindings is None:
            state.cells[place] = replace(cell, bindings=context.bindings)
        return place

    def destination(self, expr: Expr, context: Context, state: State) -> Scope | Signature | Place | None:
        """Where an assignment writes; inside an actual, through the receiving call's place (semantics 6.1.3). None for
        a form the compiler refuses."""
        if context.receivers is None or not is_destination(expr):
            return self.location(expr, context, state)
        root = destination_root(expr)
        place = context.receivers.get(str(root.value)) if root.kind == "name" else None
        if place is None:
            return None
        cell = self.cell(place, state)
        if cell.deferred_source is not None:
            fact = state.cells.get(cell.deferred_source)
            if fact is not None and fact.bindings is None:
                bindings = self.context(place.field.scope, state).bindings
                bindings[place.field.scope] = ("data", place.activation)
                self._touch(cell.deferred_source, state)
                state.cells[cell.deferred_source] = replace(fact, bindings=bindings)
        if cell.pending is not None and cell.bindings is None:
            # a computed default reads the names of the receiving call, as in bare()
            bindings = self.context(place.field.scope, state).bindings
            bindings[place.field.scope] = ("data", place.activation)
            state.cells[place] = replace(cell, bindings=bindings)
        if bare(expr) is root:
            return place
        return self.location(expr, replace(context, rooted=(root, place)), state)

    def location(self, expr: Expr, context: Context, state: State) -> Scope | Signature | Place | None:
        expr = _unwrap(expr)
        if context.rooted is not None and expr is context.rooted[0]:
            return context.rooted[1]
        if expr.kind in ("name", "lexical"):
            if _c_name(expr) is not None:
                return None
            return self.bare(str(expr.value), context, state, expr)
        if expr.kind == "path" and expr.token is not None and expr.token.text == ".":
            # Described native C fields are foreign storage, not LMX DATA places.
            # The backend checks their types and names. Read the base here so an
            # uninitialized pointer cannot acquire a value through field access.
            self.expression(expr.args[0], context, state)
            return None
        if expr.kind == "path" and expr.token is not None and expr.token.text == "\\":
            base = self.location(expr.args[0], context, state)
            if isinstance(base, Scope):
                member = _member(base, str(expr.value))
                if member is None:
                    return None
                return self.graph_place(member) if isinstance(member, Field) else member
            if isinstance(base, Place):
                value = self.read(base, context, state, expr.args[0])
            else:
                value = self.expression(expr.args[0], context, state)
            if isinstance(value.target, Scope):
                member = _member(value.target, str(expr.value))
                if member is None:
                    return None
                return self.graph_place(member) if isinstance(member, Field) else member
            native = c_member_base(value.type)
            if native is not None:
                # Reading the base above checks pointer initialization. The
                # C layout checker owns native field names and storage.
                return None
            owner = member_owner(value.type)
            item = None if owner is None else owner.fields.get(str(expr.value))
            if item is None:
                return None
            # Opaque C storage has no statically known LMX place. Its native L2
            # memory operations remain governed by its explicit C contract.
            return Place("member", item, parent=value.target) if isinstance(value.target, Place) else None
        if expr.kind == "postfix" and expr.value == "@":
            value = self.expression(expr.args[0], context, state)
            return value.target if isinstance(value.target, Place) else None
        if expr.kind == "index":
            self.expression(expr.args[0], context, state)
            self.expression(expr.args[1], context, state)
            return None
        return None   # not a place: the compiler refuses the form that needs one

    def write(self, destination: Scope | Signature | Place | None, value: Value,
              state: State, expr: Expr) -> None:
        if not isinstance(destination, Place):
            return
        cell = self.cell(destination, state)
        if destination.space in {"graph", "member"} and not cell.ready:
            raise BootstrapError("an absent source-graph value has no payload to write", expr.token)
        target = destination if destination.field.type.kind == "array" else value.target
        state.cells[destination] = replace(cell, ready=True, pending=None,
                                           value=Value(target, destination.field.type), bindings=None,
                                           deferred_source=None, maybe_ready=False, unresolved_source=False)

    def stored(self, expr: Expr):
        """The stored analysis, or None inside a form the analysis refuses without entering it: the compiler refuses."""
        found = self.program.results.get(id(expr))
        return found[1] if found is not None and found[0] is expr else None

    def native_type(self, expr: Expr) -> Type | None:
        """Inspect described storage without inventing an LMX place for it."""
        analysis = self.stored(expr)
        return None if analysis is None else analysis.type

    def expression(self, expr: Expr, context: Context, state: State) -> Value:
        expr = _unwrap(expr)
        if expr.kind in {"number", "char", "string"}:
            return Value()
        if expr.kind in {"name", "lexical", "path", "index"}:
            if _c_name(expr) is not None:
                return Value()
            where = self.location(expr, context, state)
            if isinstance(where, Place):
                return self.read(where, context, state, expr)
            if isinstance(where, Scope):
                return Value(where, Type("record", target=where))
            if where is None:
                return Value(type=self.native_type(expr))
            return Value()   # a signature is no value: the compiler refuses it
        if expr.kind == "unary":
            if expr.value == "@":
                where = self.location(_unwrap(expr.args[0]), context, state)
                if isinstance(where, Scope):
                    return Value(where, Type("pointer", target=Type("record", target=where)))
                if isinstance(where, Place):
                    cell = self.cell(where, state)
                    if cell.deferred_source is not None or cell.unresolved_source:
                        self.read(where, context, state, expr)
                    return Value(where, Type("pointer", target=where.field.type))
                return Value()
            if expr.value == "\\":
                where = self.location(expr, context, state)
                return self.read(where, context, state, expr) if isinstance(where, Place) else Value()
            if expr.value in {"++", "--"}:
                where = self.location(expr.args[0], context, state)
                value = self.read(where, context, state, expr) if isinstance(where, Place) else Value()
                self.write(where, value, state, expr)
                return value
            self.expression(expr.args[0], context, state)
            return Value()
        if expr.kind == "postfix":
            if expr.value == "@":
                where = self.location(expr, context, state)
                return self.read(where, context, state, expr) if isinstance(where, Place) else Value()
            where = self.location(expr.args[0], context, state)
            value = self.read(where, context, state, expr) if isinstance(where, Place) else Value()
            self.write(where, value, state, expr)
            return value
        if expr.kind == "binary":
            if expr.value in ASSIGNMENTS:
                where = self.destination(expr.args[0], context, state)
                if expr.value != ":=" and isinstance(where, Place):
                    self.read(where, context, state, expr.args[0])
                value = self.expression(expr.args[1], context, state)
                self.write(where, value, state, expr)
                return value
            self.expression(expr.args[0], context, state)
            if expr.value in LOGICAL:
                branch = state.fork()
                self.expression(expr.args[1], context, branch)
                self.overwrite(state, self.meet([state, branch]))
            else:
                self.expression(expr.args[1], context, state)
            return Value()
        if expr.kind == "conditional":
            self.expression(expr.args[0], context, state)
            yes, no = state.fork(), state.fork()
            y = self.expression(expr.args[1], context, yes)
            n = self.expression(expr.args[2], context, no)
            self.overwrite(state, self.meet([yes, no]))
            return y if y == n else Value()
        if expr.kind == "cast":
            value = self.expression(expr.args[0], context, state)
            return Value(value.target, parse_type(expr.value, context.scope, self.program))
        if expr.kind == "array":
            for item in expr.args:
                self.expression(item, context, state)
            return Value()
        if expr.kind == "call":
            return self.invocation(expr, context, state)
        return Value()   # any other form is outside the subset and the compiler refuses it

    def invocation(self, expr: Expr, context: Context, state: State) -> Value:
        """A call: the analysis says what it calls and how its actuals pair; the state says which method a reference
        holds. A call the compiler refuses has no effect here."""
        analysis = self.stored(expr)
        callee = None if analysis is None else analysis.callee
        if callee is not None and callee.kind == "operator":
            return Value()   # an operator evaluates nothing
        if callee is not None and callee.kind == "door":
            return self.door(expr, callee.name, replace(context, receivers={}), state)
        if callee is None or analysis.actuals is None:
            return Value()
        where = self.location(expr.args[0], context, state)
        if callee.kind == "method":
            return self.call(callee.scope, analysis.actuals, context, state)
        value = (self.read(where, context, state, expr.args[0]) if isinstance(where, Place)
                 else self.expression(expr.args[0], context, state))
        if isinstance(value.target, Scope):
            return self.call(value.target, analysis.actuals, context, state)
        candidates = self.signature_targets(callee.scope, expr.token)
        if not candidates:
            # no method of the program can be held by this reference, so the call reaches no target: its actuals are still
            # evaluated in written order (as the compiler evaluates them), and its value is unknown
            for _, value_expr, _ in analysis.actuals:
                self.expression(value_expr, context, state)
            return Value(type=callee.scope.result)
        outcomes = []
        for target in candidates:
            branch = state.fork()
            outcomes.append((branch, self.call(target, analysis.actuals, context, branch)))
        self.overwrite(state, self.meet([branch for branch, _ in outcomes]))
        values = [value for _, value in outcomes]
        return values[0] if all(value == values[0] for value in values) else Value(type=callee.scope.result)

    def door(self, expr: Expr, name: str, context: Context, state: State) -> Value:
        """A door's actuals are read by the caller; it has no places of its own (context.receivers is empty)."""
        if name == "sys\\c\\zero":
            if len(expr.args) != 2 or expr.args[1].kind != "name":
                return Value()
            return Value(type=parse_type([expr.args[1].token], context.scope, self.program))
        if name == "sys\\c\\callback":
            if len(expr.args) != 3:
                return Value()
            reference = self.expression(expr.args[1], context, state)
            argument = self.expression(expr.args[2], context, state)
            if not isinstance(reference.target, Scope) and self.signature(reference.type) is None:
                return Value()
            # An OS invocation receives one explicit argument in a fresh namespace. It never inherits the creator's
            # active DATA.
            candidates = ([reference.target] if isinstance(reference.target, Scope)
                          else self.signature_targets(self.signature(reference.type), expr.token))
            for target in candidates:
                self.check_callback(target, argument, expr.args[2])
            return Value(type=Type("pointer", target=Type("c", "LmxCallback")))
        if name in ("length", "parent"):
            if len(expr.args) != 2 or expr.args[1].kind == "named":
                return Value()
            self.expression(expr.args[1], context, state)
            return Value(type=SIZE if name == "length" else STRUCTURE_REFERENCE)
        for actual in expr.args[1:]:
            self.expression(actual.args[0] if actual.kind == "named" else actual, context, state)
        return Value()

    @staticmethod
    def signature(type_: Type | None) -> Scope | None:
        if type_ is not None and type_.kind == "pointer" and isinstance(type_.target, Type):
            type_ = type_.target
        return type_.target if type_ is not None and type_.kind == "signature" else None

    def signature_targets(self, signature: Scope | None, token) -> list[Scope]:
        if signature is None:
            raise BootstrapError("call target requires a declared method signature", token)
        result = signature.result or Type("void", "void")
        types = [field.type for field in signature.fields.values()]
        # A reference holds only a formed method with the signature. Which methods are formed depends on what the entry
        # reaches, so the list may be empty: that is no refusal, the call then reaches no target (invocation).
        return [method for method in self.program.methods
                if method in self.program.formed
                and [field.type for field in method_parameters(method)] == types
                and (method.parent.result or Type("void", "void")) == result]

    @staticmethod
    def actual_mapping(target: Scope, pairs) -> list[tuple[Field | None, Expr]]:
        """(parameter, expression) in written order; no parameter for an assignment that supplies nothing."""
        parameters = method_parameters(target)
        return [(None if index is None else parameters[index], value) for index, value, _ in pairs]

    def call(self, target: Scope, pairs, caller: Context, state: State, supplied: list[Value] | None = None) -> Value:
        if self.diagnostics:
            self.call_count += 1
            self.max_cells = max(self.max_cells, len(state.cells))
            self.max_depth = max(self.max_depth, len(self.calls))
            if self.call_count % 1024 == 1 and time.monotonic() >= self.next_progress:
                self.report_progress(target, state)
        mapping = self.actual_mapping(target, pairs)
        returned = Value()
        cached = False
        created_places: set[Place] = set()
        created: dict[Scope, tuple[int | None, int | None, int]] = {}
        created_fallbacks: dict[Scope, int] = {}
        prepared_cells: dict[Place, Cell] = {}
        prepared_bindings: dict[Scope, dict[Scope, tuple[str, int]]] = {}
        for owner in ([target.parent] if target.parent is not None else []):
            self._touch_owner(owner, state)
            previous = state.active.get(owner)
            previous_fallback = state.fallbacks.get(owner)
            activation = self.fresh()
            created[owner] = (previous, previous_fallback, activation)
            bindings = None
            for item in owner.fields.values():
                place = Place("data", item, activation)
                created_places.add(place)
                prepared_cells[place] = self.cell(place, state)
                fact_place = prepared_cells[place].deferred_source
                if fact_place is not None:
                    if bindings is None:
                        bindings = self.context(owner, state).bindings
                        bindings[owner] = ("data", activation)
                        prepared_bindings[owner] = bindings
                    self._touch(fact_place, state)
                    state.cells[fact_place] = replace(state.cells[fact_place], bindings=bindings)
        self.preparing.append(created_places)
        try:
            places = {parameter.name: Place("data", parameter, created[parameter.scope][2])
                      for parameter in method_parameters(target)}
            bound = []
            for index, (parameter, expression) in enumerate(mapping):
                value = (supplied[index] if supplied is not None
                         else self.expression(expression, replace(caller, receivers=places), state))
                if parameter is None:
                    continue
                message = pointer_depth_message(parameter.type, value.type)
                if message:
                    raise BootstrapError(message, expression.token)
                bound.append((parameter, value, expression))
            # The source is sampled after all actuals. A receiving actual has
            # already written the unpublished place and is never overwritten.
            supplied_parameters = {parameter for parameter, _, _ in bound}
            for owner, (previous, previous_fallback, activation) in created.items():
                if previous is not None:
                    for item in owner.fields.values():
                        place = Place("data", item, activation)
                        if item in supplied_parameters or state.cells.get(place) is not prepared_cells[place]:
                            continue
                        source_space = "fallback" if previous_fallback == previous else "data"
                        source = Place(source_space, item, previous)
                        source_cell = self.cell(source, state)
                        if source_cell.ready:
                            value_target = place if item.type.kind == "array" else source_cell.value.target
                            state.cells[place] = Cell(True, value=Value(value_target, item.type))
                        elif source_cell.unresolved_source:
                            state.cells[place] = Cell(unresolved_source=True)
                        elif source_cell.deferred_source is not None:
                            state.cells[place] = Cell(value=source_cell.value,
                                                      deferred_source=source_cell.deferred_source,
                                                      maybe_ready=source_cell.maybe_ready)
                        elif source_cell.pending is not None:
                            raise BootstrapError("inherited initializer has no proven deferred fact", item.node.tokens[0])
                state.active[owner] = activation
                state.fallbacks.pop(owner, None)
            for bindings in prepared_bindings.values():
                for owner, (space, activation) in bindings.items():
                    if space == "fallback" and owner not in state.active:
                        self._touch_owner(owner, state)
                        state.active[owner] = activation
                        state.fallbacks[owner] = activation
                        created_fallbacks[owner] = activation
            # Ordinary actual values bind only after every actual is evaluated.
            for parameter, value, expression in bound:
                self._touch_owner(parameter.scope, state)
                self.write(Place("data", parameter, state.active[parameter.scope]), value, state, expression)
            context = self.context(target, state)
            for owner, (space, activation) in context.bindings.items():
                if space == "fallback" and owner not in state.active:
                    self._touch_owner(owner, state)
                    state.active[owner] = activation
                    state.fallbacks[owner] = activation
                    created_fallbacks[owner] = activation
            bit = self._target_bit(target)
            self.collected |= bit
            leaf_inputs = self.native_leaf_inputs(target)
            cacheable = False
            if leaf_inputs is not None:
                for owner in self.leaf_owners[target]:
                    self._touch_owner(owner, state)
                cacheable = (not self.leaf_owners[target].intersection(state.active)
                             and self.leaf_ready(leaf_inputs | set(method_parameters(target)), context, state,
                                                 created_places))
            if cacheable and target in self.leaf_summaries:
                if self.diagnostics:
                    self.leaf_cache_hits += 1
                returned = self.leaf_summaries[target]
                cached = True
                return returned
            call_state = self.call_state(target, state)
            if self._stack_query(call_state):
                self._mark_backedge()
                return Value()
            recording = self.memo_enabled and not self.initializing
            shadow = None
            if recording:
                match = self._free_find(target, context, state)
                if match is not None:
                    self.memo_stats["free_hits"] += 1
                else:
                    match = self._memo_find(target, context, state, call_state)
                if match is not None:
                    if not self.memo_verify:
                        returned, had_exits = self._memo_apply(match, context, state, advance=True)
                        self._memo_note(match)
                        if had_exits and cacheable and returned.target is None:
                            self.leaf_summaries[target] = returned
                        return returned
                    shadow_state = State(dict(state.active), dict(state.cells), dict(state.fallbacks))
                    shadow_returned, shadow_exits = self._memo_apply(match, context, shadow_state, advance=False)
                    shadow = (shadow_state, shadow_returned, shadow_exits)
            recorder = self._memo_begin(target, context, state, call_state) if recording else None
            if recorder is not None:
                self.recorders.append(recorder)
            outer = self.collected, self.kept_off
            self.collected, self.kept_off = bit, 0
            try:
                self.calls.append(call_state)
                self.call_positions.setdefault(call_state, []).append(len(self.calls) - 1)
                self.contexts.append(context)
                self.stack_counts[target] = self.stack_counts.get(target, 0) + 1
                self.stack_targets |= bit
                try:
                    exits = self.block(target.statements, self.contexts[-1], state)
                finally:
                    self.stack_counts[target] -= 1
                    if not self.stack_counts[target]:
                        self.stack_targets &= ~bit
                    self.contexts.pop()
                    self._pop_position(call_state)
                    self.calls.pop()
                if any(out.kind in {"break", "continue"} for out in exits):
                    raise BootstrapError("loop control outside a loop", target.node.tokens[0])
                if not exits:
                    returned = Value()
                else:
                    self.overwrite(state, self.meet([out.state for out in exits]))
                    values = [out.value for out in exits]
                    returned = values[0] if all(value == values[0] for value in values) else Value()
                    if cacheable and returned.target is None:
                        self.leaf_summaries[target] = returned
                if shadow is not None:
                    self._memo_verify(target, shadow[0], shadow[1], shadow[2], state, returned, bool(exits))
                if recorder is not None:
                    self._memo_store(recorder, state, returned, bool(exits))
            finally:
                self.collected |= outer[0]
                self.kept_off |= outer[1]
                if recorder is not None:
                    self._close_region()
            return returned
        finally:
            self.preparing.pop()
            for owner in created_fallbacks:
                self._touch_owner(owner, state)
                state.active.pop(owner, None)
                state.fallbacks.pop(owner, None)
            for owner, (previous, previous_fallback, _) in created.items():
                self._touch_owner(owner, state)
                if previous is None:
                    state.active.pop(owner, None)
                else:
                    state.active[owner] = previous
                if previous_fallback is None:
                    state.fallbacks.pop(owner, None)
                else:
                    state.fallbacks[owner] = previous_fallback
            if cached:
                for place in created_places:
                    state.cells.pop(place, None)
            else:
                self.retire(state, returned)

    def block(self, statements: list[Statement], context: Context, state: State) -> list[Exit]:
        statements = [stmt for stmt in statements if id(stmt) not in self.program.semantic_closers]
        current: State | None = state
        completed: list[Exit] = []
        index = 0
        while index < len(statements) and current is not None:
            stmt = statements[index]
            tokens = stmt.tokens
            head = tokens[0].text
            if head == "if" and len(tokens) > 1 and tokens[1].text == ":":
                self.expression(self.program.statement_expression(stmt), context, current)
                yes = self.block(stmt.children, context.nested(), current.fork())
                if index + 1 < len(statements) and statements[index + 1].tokens[0].text == "else":
                    index += 1
                    no = self.block(statements[index].children, context.nested(), current.fork())
                else:
                    no = [Exit("normal", current.fork())]
                all_exits = [*yes, *no]
                completed.extend(out for out in all_exits if out.kind != "normal")
                onward = [out.state for out in all_exits if out.kind == "normal"]
                current = self.meet(onward) if onward else None
            elif head == "while" and len(tokens) > 1 and tokens[1].text == ":":
                condition = self.program.statement_expression(stmt)
                self.expression(condition, context, current)
                exits = self.block(stmt.children, context.nested(), current.fork())
                onward = [current]
                for out in exits:
                    if out.kind == "return":
                        completed.append(out)
                    else:
                        if out.kind != "break":
                            self.expression(condition, context, out.state)
                        onward.append(out.state)
                current = self.meet(onward)
            elif head == "else":
                raise BootstrapError("else has no preceding if", tokens[0])
            elif head == "return":
                value = self.program.statement_expression(stmt)
                value = self.expression(value, context, current) if value is not None else Value()
                completed.append(Exit("return", current, value))
                current = None
            elif head in {"break", "continue"} and len(tokens) == 1:
                completed.append(Exit(head, current))
                current = None
            else:
                steps = self.program.code_steps(stmt)
                if steps:
                    for kind, item, expression in steps:
                        if kind == "write":
                            self.expression(expression, context, current)
                            continue
                        value = self.expression(item.init, context, current) if item.init is not None else Value()
                        place = Place("local", item, context.invocation)
                        descriptor = item.type.kind in {"record", "array"}
                        if descriptor:
                            value = Value(place, item.type)
                        self._touch(place, current)
                        current.cells[place] = Cell(item.init is not None or descriptor,
                                                    value=Value(value.target, item.type))
                        context.blocks[-1][item.name] = place
                else:
                    self.expression(self.program.statement_expression(stmt), context, current)
            index += 1
        if current is not None:
            completed.append(Exit("normal", current))
        return completed

    def meet(self, states: list[State]) -> State:
        if not states:
            return State()
        if len(states) == 1:
            return states[0].fork()
        first, *others = states
        if all(state.active == first.active and state.cells == first.cells and state.fallbacks == first.fallbacks for state in others):
            return first.fork()
        active = {scope: frame for scope, frame in first.active.items()
                  if all(state.active.get(scope) == frame for state in others)}
        fallbacks = {scope: frame for scope, frame in first.fallbacks.items()
                     if active.get(scope) == frame and all(state.fallbacks.get(scope) == frame for state in others)}
        result = State(active, dict(first.cells), fallbacks)
        # only the cells that some state does not hold as the same objects are met; the others stay as in the first
        held = set(zip(map(id, first.cells), map(id, first.cells.values())))
        kept = held
        for state in others:
            kept = kept.intersection(zip(map(id, state.cells), map(id, state.cells.values())))
        differing = held - kept
        met = compress(first.cells, map(differing.__contains__,
                                        zip(map(id, first.cells), map(id, first.cells.values()))))
        for key in met:
            cells = [first.cells[key], *(state.cells.get(key) for state in others)]
            if any(cell is None for cell in cells):
                del result.cells[key]
                continue
            if all(cell is cells[0] for cell in cells):
                continue
            ready = all(cell.ready for cell in cells)
            not_ready = [cell for cell in cells if not cell.ready]
            pending = next((cell.pending for cell in not_ready if cell.pending is not None), None)
            if any(cell.pending is None and cell.deferred_source is None for cell in not_ready):
                pending = None
            sources = {cell.deferred_source for cell in not_ready if cell.deferred_source is not None}
            missing = any(cell.pending is None and cell.deferred_source is None for cell in not_ready)
            unresolved = any(cell.unresolved_source for cell in cells) or len(sources) > 1
            source = next(iter(sources)) if len(sources) == 1 and not missing and not unresolved else None
            maybe = (not ready and not missing and not unresolved and (pending is not None or source is not None)
                     and any(cell.ready or cell.maybe_ready for cell in cells))
            value = cells[0].value if all(cell.value == cells[0].value for cell in cells) else Value(type=key.field.type)
            origin_cell = next((cell for cell in cells if not cell.ready and cell.pending is not None), cells[0])
            result.cells[key] = Cell(ready, pending, origin_cell.origin, value, None if ready else origin_cell.bindings,
                                     source, maybe, unresolved)
        return result

    @staticmethod
    def overwrite(target: State, source: State) -> None:
        target.active, target.cells, target.fallbacks = source.active, source.cells, source.fallbacks


def validate_entry(program: Program, entry: Scope, memory: FlowMemory | None = None) -> None:
    """Reject a provably absent scalar/pointer read in the selected call closure.

    C memory writes and values are opaque. Array element initialization and
    arbitrary pointer-target inference are not claimed by this presence pass;
    no language-level interpreter or accepting-test phase is implemented here.
    """
    diagnostics = os.environ.get("LMX_BOOTSTRAP_FLOW_DIAGNOSTICS") == "1"
    # A failed revalidation must not reuse a proof from an earlier attempt.
    program.frame_proof_entries.discard(entry)
    analysis = _Analysis(program, diagnostics=diagnostics, memory=memory)
    state = State()
    complete = False
    try:
        analysis.call(entry, [], Context(entry), state)
        program.frame_proof_entries.add(entry)
        complete = True
    finally:
        MEMO_REPORT.clear()
        MEMO_REPORT.update(analysis.memo_stats, mismatches=analysis.memo_stats["mismatches"],
                           mismatchLog=analysis.memo_mismatch_log, backedges=analysis.backedges)
        if diagnostics:
            analysis.report_progress(entry, state, "complete" if complete else "stopped")

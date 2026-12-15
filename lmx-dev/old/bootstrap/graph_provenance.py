"""Per-translation provenance written while the ordinary graph is constructed.

Temporary construction rows never become live LMX slots.  A committed result is
owned by its translation context and records physical parent/slot separately
from catalogue file attribution.
"""
from dataclasses import dataclass
import hashlib
import uuid
from types import MappingProxyType
from syntax import BootstrapError


@dataclass(frozen=True, slots=True)
class GraphNode:
    """Compact immutable evidence for one emitted slot, not an LMX object."""
    id: int
    file: str
    parent: int | None
    idx: int
    kind: str
    head: str
    type: str | None
    value: str | None
    context: str | None
    start: tuple | None
    end: tuple | None
    runtime_parent: int | None
    runtime_slot: int
    synthetic: bool
    catalogue_error: object = None
    numeric_target: str | None = None

    def __getitem__(self, name):
        return getattr(self, name)

    def get(self, name, default=None):
        return getattr(self, name, default)


@dataclass(frozen=True)
class OccurrencePlace:
    """A physical occurrence within this result, not a live LMX slot."""
    owner: object
    head_node: int
    field_node: int
    field_slot: int


@dataclass(frozen=True)
class NestedFieldPath:
    """Per-translation source-graph place, never a durable address."""
    owner: object
    slots: tuple
    occurrence: object


@dataclass(frozen=True)
class GraphBuildResult:
    result_id: str
    program: object
    abi: object
    projection_available: bool
    entry_path: tuple | None
    target_os: str | None
    source_text_hashes: object
    source_raw_hashes: object
    observed_os_branches: tuple
    nodes: tuple
    field_nodes: object
    statement_nodes: object
    occurrence_places: object
    file_roots: object
    runtime_root: int
    nested_field_paths: object


class GraphProvenance:
    def __init__(self, program, capture=True, entry=None):
        self.program = program
        self.capture = capture
        self.entry_path = tuple(entry.path) if entry is not None else None
        self.rows = []
        self.field_nodes = {}
        self.statement_nodes = {}
        self.occurrence_places = {}
        self.file_roots = {}
        # A file wrapper is a catalogue view; all top-level occurrences share
        # one physical runtime root, identified separately by zero.
        if capture:
            for name in program.files:
                self.file_roots[name] = self.add(name, None, 0, 'structure', type_='Structure', synthetic=True)

    def add(self, source, parent, slot, kind, *, head='', type_=None, value=None, context=None,
            tokens=(), statement=None, field=None, runtime_parent=None, runtime_slot=None, synthetic=False):
        node_id = len(self.rows) + 1
        row = {'id': node_id, 'file': source, 'parent': parent, 'idx': slot,
               'kind': kind, 'head': head, 'type': type_, 'value': value,
               'context': context, 'start': None, 'end': None,
               'runtime_parent': runtime_parent if runtime_parent is not None else parent,
               'runtime_slot': runtime_slot if runtime_slot is not None else slot,
               'synthetic': synthetic}
        self.rows.append(row)
        self.add_tokens(node_id, tokens)
        if statement is not None and statement.tokens:
            token = statement.tokens[0]
            self.statement_nodes[(token.source, token.line, token.column)] = node_id
        if field is not None:
            from model import binding_token
            token = binding_token(field)
            if token is None:
                raise BootstrapError('graph field has no source occurrence')
            self.field_nodes[(token.source, token.line, token.column)] = node_id
        return node_id

    def add_tokens(self, node_id, tokens):
        row = self.rows[node_id - 1]
        for token in tokens:
            if token.source != row['file']:
                raise BootstrapError('graph provenance crosses a source file', token)
            lines = token.text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
            start = (token.line, token.column)
            end = (token.line + len(lines) - 1,
                   len(lines[-1]) + 1 if len(lines) > 1 else token.column + len(lines[-1]))
            row['start'] = start if row['start'] is None else min(start, row['start'])
            row['end'] = end if row['end'] is None else max(end, row['end'])

    def occurrence(self, occurrence, owner, head_node, field_node, slot):
        key = (id(occurrence.owner), occurrence.ordinal)
        if key in self.occurrence_places:
            raise BootstrapError('graph occurrence was written twice', occurrence.tokens[0])
        row = self.rows[field_node - 1]
        if row['parent'] != head_node or row['idx'] != slot:
            raise BootstrapError('graph occurrence physical slot does not match', occurrence.tokens[0])
        self.occurrence_places[key] = OccurrencePlace(owner, head_node, field_node, slot)

    def finish(self, abi, nested_field_paths=None):
        # Parents are registered before their children by the same producer.
        # Resolve source-range dependencies once, over metadata only; no
        # Statement, _items or graph producer is traversed again.
        for row in reversed(self.rows):
            parent_id = row['parent']
            if parent_id is None or row['start'] is None:
                continue
            if parent_id >= row['id']:
                raise BootstrapError('graph provenance parent order is invalid')
            parent = self.rows[parent_id - 1]
            if parent['file'] != row['file']:
                raise BootstrapError('graph provenance crosses a source file')
            parent['start'] = row['start'] if parent['start'] is None else min(parent['start'], row['start'])
            parent['end'] = row['end'] if parent['end'] is None else max(parent['end'], row['end'])
        # Keep only compact immutable slot evidence after the mutable build;
        # do not retain a second dictionary-shaped graph for catalogue output.
        hashes = {name: hashlib.sha256(text.encode("utf-8")).hexdigest()
                  for name, text in self.program.source_texts.items()}
        raw = (None if self.program.source_raw_hashes is None else
               MappingProxyType(dict(self.program.source_raw_hashes)))
        result = GraphBuildResult(uuid.uuid4().hex, self.program, abi, self.capture, self.entry_path, self.program.target_os, MappingProxyType(hashes), raw,
            tuple(sorted(self.program.os_branches)), tuple(GraphNode(**row) for row in self.rows),
            MappingProxyType(self.field_nodes), MappingProxyType(self.statement_nodes),
            MappingProxyType(self.occurrence_places), MappingProxyType(self.file_roots), 0,
            MappingProxyType(dict(nested_field_paths or {})))
        self.rows = ()
        self.field_nodes = self.statement_nodes = self.occurrence_places = self.file_roots = None
        return result


def target_coverage(result: GraphBuildResult, phase: str) -> dict:
    """Evidence from the completed builder, never a copied request pair."""
    primary = result.target_os
    observed = [name for name in result.observed_os_branches
                if name != primary and (name != 'default' or primary in result.observed_os_branches)]
    return {'resultId': result.result_id, 'primary': {'targetOs': primary, 'dataModel': result.abi.name},
            'phase': phase, 'entry': '\\'.join(result.entry_path) if result.entry_path is not None else None,
            'physicalGraph': 'primary-only', 'secondary': 'not-translated',
            'projectionAvailable': result.projection_available,
            'observedOtherOsBranches': observed, 'branchInventory': 'selected-path-only',
            'sourceTextHashes': dict(result.source_text_hashes),
            'sourceHashKind': 'utf8-sig+universal-newlines',
            'rawSourceHashes': dict(result.source_raw_hashes) if result.source_raw_hashes is not None else None}

"""Per-translation provenance written while the ordinary graph is constructed.

Temporary construction rows never become live LMX slots.  A committed result is
owned by its translation context and records physical parent/slot separately
from catalogue file attribution.
"""
from dataclasses import dataclass
import hashlib
from types import MappingProxyType
from syntax import BootstrapError


@dataclass(frozen=True)
class OccurrencePlace:
    """A physical occurrence within this result, not a live LMX slot."""
    owner: object
    head_node: int
    field_node: int
    field_slot: int


@dataclass(frozen=True)
class GraphBuildResult:
    program: object
    abi: object
    target_os: str | None
    source_hashes: object
    observed_os_branches: tuple
    nodes: tuple
    field_nodes: object
    statement_nodes: object
    occurrence_places: object
    file_roots: object
    runtime_root: int


class GraphProvenance:
    def __init__(self, program):
        self.program = program
        self.rows = []
        self.field_nodes = {}
        self.statement_nodes = {}
        self.occurrence_places = {}
        self.file_roots = {}
        # A file wrapper is a catalogue view; all top-level occurrences share
        # one physical runtime root, identified separately by zero.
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
        for token in tokens:
            lines = token.text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
            start = (token.line, token.column)
            end = (token.line + len(lines) - 1,
                   len(lines[-1]) + 1 if len(lines) > 1 else token.column + len(lines[-1]))
            current = node_id
            while current is not None:
                row = self.rows[current - 1]
                if token.source != row['file']:
                    raise BootstrapError('graph provenance crosses a source file', token)
                row['start'] = start if row['start'] is None else min(start, row['start'])
                row['end'] = end if row['end'] is None else max(end, row['end'])
                current = row['parent']

    def occurrence(self, occurrence, owner, head_node, field_node, slot):
        key = (id(occurrence.owner), occurrence.ordinal)
        if key in self.occurrence_places:
            raise BootstrapError('graph occurrence was written twice', occurrence.tokens[0])
        row = self.rows[field_node - 1]
        if row['parent'] != head_node or row['idx'] != slot:
            raise BootstrapError('graph occurrence physical slot does not match', occurrence.tokens[0])
        self.occurrence_places[key] = OccurrencePlace(owner, head_node, field_node, slot)

    def finish(self, abi):
        # Move, do not copy, the per-node dictionaries into the immutable view.
        # The mutable builder releases its references at publication.
        hashes = {name: hashlib.sha256(text.encode("utf-8")).hexdigest()
                  for name, text in self.program.source_texts.items()}
        result = GraphBuildResult(self.program, abi, self.program.target_os, MappingProxyType(hashes),
            tuple(sorted(self.program.os_branches)), tuple(MappingProxyType(row) for row in self.rows),
            MappingProxyType(self.field_nodes), MappingProxyType(self.statement_nodes),
            MappingProxyType(self.occurrence_places), MappingProxyType(self.file_roots), 0)
        self.rows = ()
        self.field_nodes = self.statement_nodes = self.occurrence_places = self.file_roots = None
        return result

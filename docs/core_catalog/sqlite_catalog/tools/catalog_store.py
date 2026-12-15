#!/usr/bin/env python3
"""Shared SQLite schema and atomic snapshots. No LMX parser or evaluator here."""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from pathlib import Path

SCHEMA = Path(__file__).resolve().parents[1] / 'schema.sql'
VERSION = '1'
SUFFIXES = {
    'snapshot': '', 'meta': '__meta', 'active': '__active', 'blobs': '__blobs',
    'files': '__files', 'facts': '__facts', 'nodes': '__nodes', 'edges': '__edges',
    'components': '__components',
    'symbols': '__symbols', 'parameters': '__parameters', 'types': '__types',
    'type_uses': '__type_uses', 'headers': '__headers', 'adapter_plans': '__adapter_plans',
    'adapter_parameters': '__adapter_parameters', 'adapter_abi': '__adapter_abi',
    'abi_descriptors': '__abi_descriptors',
    'field_slot': '__field_slot', 'fact_object': '__fact_object',
    'symbol_name': '__symbol_name', 'type_use_type': '__type_use_type',
}

def json_text(value):
    return json.dumps(value, ensure_ascii=True, separators=(',', ':'), sort_keys=True,
                      allow_nan=False)

def quote_identifier(name):
    if not isinstance(name, str) or not name or '\x00' in name:
        raise ValueError('table name must be nonempty text without NUL')
    if len(name.encode('utf-8')) > 128 or name.lower().startswith('sqlite_'):
        raise ValueError('table name exceeds 128 UTF-8 bytes or uses sqlite_ namespace')
    return '"' + name.replace('"', '""') + '"'

def names(base):
    quote_identifier(base)
    # The user limit applies before a fixed, trusted suffix is added.
    return {key: '"' + (base + suffix).replace('"', '""') + '"'
            for key, suffix in SUFFIXES.items()}

def schema_statements(base):
    table = names(base)
    source = SCHEMA.read_text(encoding='utf-8')
    text = re.sub(r'\{\{([a-z_]+)\}\}', lambda m: table[m[1]], source)
    statements, pending = [], ''
    for line in text.splitlines(keepends=True):
        pending += line
        if sqlite3.complete_statement(pending):
            statements.append(pending)
            pending = ''
    if pending.strip():
        raise ValueError('incomplete catalogue schema')
    return statements

def connect(path):
    if sqlite3.sqlite_version_info < (3,37,0):
        raise RuntimeError('this catalogue profile requires SQLite 3.37 or newer')
    connection = sqlite3.connect(str(path), isolation_level=None)
    connection.execute('PRAGMA foreign_keys=ON')
    connection.execute('PRAGMA busy_timeout=5000')
    if connection.execute('PRAGMA foreign_keys').fetchone()[0] != 1:
        connection.close()
        raise RuntimeError('foreign key enforcement unavailable')
    return connection

def initialize(connection, base):
    """Validate existing namespace or create all objects in one transaction."""
    if connection.in_transaction:
        raise ValueError('initialize requires an idle connection')
    table = names(base)
    expected = {'schema_version': VERSION,
                'schema_sha256': hashlib.sha256(SCHEMA.read_bytes()).hexdigest()}
    actual = {row[0] for row in connection.execute('SELECT name FROM sqlite_schema')}
    namespace = {base + suffix for suffix in SUFFIXES.values()}
    fold = lambda value: value.translate(str.maketrans('ABCDEFGHIJKLMNOPQRSTUVWXYZ',
                                                     'abcdefghijklmnopqrstuvwxyz'))
    expected_folded = {fold(value): value for value in namespace}
    for value in actual:
        if fold(value) in expected_folded and value != expected_folded[fold(value)]:
            raise ValueError('case-variant catalogue namespace exists: ' + value)
    existing = actual & namespace
    if existing:
        if existing != namespace:
            raise ValueError('partial or conflicting catalogue namespace: ' + base)
        if dict(connection.execute(f'SELECT key,value FROM {table["meta"]}')) != expected:
            raise ValueError('unsupported catalogue schema or hash: ' + base)
        return
    connection.execute('BEGIN IMMEDIATE')
    try:
        for statement in schema_statements(base):
            connection.execute(statement)
        connection.executemany(f'INSERT INTO {table["meta"]} VALUES(?,?)', expected.items())
        connection.execute('COMMIT')
    except BaseException:
        if connection.in_transaction:
            connection.execute('ROLLBACK')
        raise

class Snapshot:
    """One private transaction; active snapshot changes only at successful commit."""
    def __init__(self, connection, base, snapshot_id, owner_key, source_mode,
                 coverage, source_digest, created_utc, graph_lmx=None):
        if connection.in_transaction:
            raise ValueError('snapshot requires an idle connection')
        if source_mode == 'runtime-graph' and not isinstance(graph_lmx, bytes):
            raise ValueError('runtime graph requires exact toLmx bytes')
        for value in (snapshot_id,owner_key,source_mode,source_digest,created_utc):
            if not isinstance(value,str) or not value or '\x00' in value:
                raise ValueError('snapshot metadata must be nonempty UTF-8 text without NUL')
            value.encode('utf-8')
        self.connection, self.table = connection, names(base)
        self.snapshot_id, self.done = snapshot_id, False
        self.coverage = coverage
        connection.execute('BEGIN IMMEDIATE')
        try:
            active_owner = connection.execute(
                f'SELECT s.owner_key FROM {self.table["snapshot"]} s '
                f'JOIN {self.table["active"]} a ON a.snapshot_id=s.snapshot_id '
                'WHERE a.singleton=1').fetchone()
            if active_owner and active_owner[0] != owner_key:
                raise ValueError('table namespace belongs to a different owner')
            connection.execute(f'INSERT INTO {self.table["snapshot"]} VALUES(?,?,?,?,?,?,?)',
                (snapshot_id, owner_key, source_mode, graph_lmx, json_text(coverage),
                 source_digest, created_utc))
        except BaseException:
            self.rollback()
            raise

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        if not self.done:
            self.rollback()
        return False

    def insert(self, key, values):
        if self.done:
            raise ValueError('snapshot is closed')
        self.connection.execute(f'INSERT INTO {self.table[key]} VALUES('
                                + ','.join('?' for _ in range(len(values) + 1)) + ')',
                                (self.snapshot_id, *values))

    def file(self, path, content, role):
        if self.done:
            raise ValueError('snapshot is closed')
        digest = hashlib.sha256(content).hexdigest()
        # SHA collision is checked rather than silently accepting wrong content.
        old = self.connection.execute(f'SELECT bytes FROM {self.table["blobs"]} WHERE sha256=?',
                                      (digest,)).fetchone()
        if old is None:
            self.connection.execute(f'INSERT INTO {self.table["blobs"]} VALUES(?,?)',
                                    (digest, content))
        elif old[0] != content:
            raise ValueError('content hash collision')
        self.insert('files', (path, digest, role))

    def fact(self, key, kind, subject, predicate='', object_key=None, ordinal=None,
             name_bytes=None, type_lmx=None, value_lmx=None, evidence='graph-observed'):
        for blob in (name_bytes, type_lmx, value_lmx):
            if blob is not None and not isinstance(blob, bytes):
                raise TypeError('exact graph names/types/values must be bytes or None')
        self.insert('facts', (key, kind, subject, predicate, object_key, ordinal,
                             name_bytes, type_lmx, value_lmx, evidence))

    def commit(self):
        if self.done:
            raise ValueError('snapshot is closed')
        # References outside an admitted observation have explicit evidence;
        # every other projected edge must point to an observed node.
        broken = self.connection.execute(
            f'SELECT f.record_key FROM {self.table["facts"]} f '
            'WHERE f.snapshot_id=? '
            "AND f.evidence<>'external-reference' AND ((f.object_key IS NOT NULL AND NOT EXISTS ("
            f'SELECT 1 FROM {self.table["facts"]} n WHERE n.snapshot_id=f.snapshot_id '
            "AND n.record_kind='node' AND n.record_key=f.object_key)) OR "
            "(f.record_kind IN ('field','relation','arena-table') AND NOT EXISTS ("
            f'SELECT 1 FROM {self.table["facts"]} n WHERE n.snapshot_id=f.snapshot_id '
            "AND n.record_kind='node' AND n.record_key=f.subject_key))) LIMIT 1",
            (self.snapshot_id,)).fetchone()
        if broken:
            raise ValueError('dangling projected graph edge: ' + broken[0])
        self.connection.execute(f'DELETE FROM {self.table["active"]} WHERE singleton=1')
        self.connection.execute(f'INSERT INTO {self.table["active"]} VALUES(1,?)',
                                (self.snapshot_id,))
        self.connection.execute('COMMIT')
        self.done = True

    def rollback(self):
        if not self.done and self.connection.in_transaction:
            self.connection.execute('ROLLBACK')
        self.done = True

def active_snapshot(connection, base):
    row = connection.execute(f'SELECT snapshot_id FROM {names(base)["active"]} WHERE singleton=1').fetchone()
    return row[0] if row else None

def read_adapter_plan(connection, base, snapshot_id, entry_id):
    """Lossless plan reconstruction from pooled immutable ABI descriptors."""
    table=names(base)
    row=connection.execute(f'SELECT core_json FROM {table["adapter_plans"]} '
                           'WHERE snapshot_id=? AND entry_id=?',(snapshot_id,entry_id)).fetchone()
    if row is None:
        raise KeyError(entry_id)
    plan=json.loads(row[0])
    plan['parameters']=[]
    rows=connection.execute(f'SELECT p.role,p.ordinal,p.descriptor_json,a.descriptor_json '
        f'FROM {table["adapter_parameters"]} p JOIN {table["abi_descriptors"]} a '
        'ON a.descriptor_key=p.abi_key WHERE p.snapshot_id=? AND p.entry_id=? '
        'ORDER BY p.role,p.ordinal',(snapshot_id,entry_id))
    has_return=False
    for role,ordinal,payload,abi in rows:
        descriptor=json.loads(payload)
        descriptor['abi']=json.loads(abi)
        if role=='return':
            if has_return or ordinal!=-1: raise ValueError('duplicate/malformed return descriptor')
            plan['return']=descriptor;has_return=True
        else:
            if ordinal!=len(plan['parameters']): raise ValueError('noncontiguous adapter parameters')
            plan['parameters'].append(descriptor)
    if not has_return:
        raise ValueError('missing return descriptor')
    return plan

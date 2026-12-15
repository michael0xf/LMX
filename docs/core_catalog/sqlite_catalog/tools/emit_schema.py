#!/usr/bin/env python3
"""Generate the C schema include from the one SQL template (no new SQL dialect)."""
import hashlib
import json
import re
import sqlite3
from pathlib import Path
from catalog_store import SCHEMA, SUFFIXES

def emit():
    source = SCHEMA.read_text(encoding='utf-8')
    statements, pending = [], ''
    # Quote placeholder tokens only for SQLite's statement-completeness checker.
    for line in source.splitlines(keepends=True):
        pending += line
        probe = re.sub(r'\{\{([a-z_]+)\}\}', r'"\1"', pending)
        if sqlite3.complete_statement(probe):
            statements.append(pending)
            pending = ''
    if pending.strip():
        raise ValueError('incomplete SQL template')
    lines = ['/* Generated from ../schema.sql; regenerate with tools/emit_schema.py. */',
             '#define SQLCAT_SCHEMA_HASH ' + json.dumps(hashlib.sha256(SCHEMA.read_bytes()).hexdigest()),
             'static const char *const sqlcat_keys[] = {']
    lines += [json.dumps(key) + ',' for key in SUFFIXES]
    lines += ['};', 'static const char *const sqlcat_suffixes[] = {']
    lines += [json.dumps(value) + ',' for value in SUFFIXES.values()]
    lines += ['};', 'static const char *const sqlcat_ddl[] = {']
    lines += [json.dumps(statement) + ',' for statement in statements]
    lines += ['};', '']
    (SCHEMA.parent / 'native/schema_generated.inc').write_text('\n'.join(lines), encoding='utf-8')

if __name__ == '__main__':
    emit()

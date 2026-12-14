#!/usr/bin/env python3
"""Read/write the explicit DATA subset of the selfbuild signature catalogue.

This is a catalogue projection, not a parser for arbitrary LMX source. Names
and source locations are provenance; a signature supplies no implementation
and does not establish native ABI compatibility.
"""
from __future__ import annotations
import json
from pathlib import Path
import re
from lmx_declarations import single, metadata_inspection_text


def current_signature(data: str):
    """Normalize this catalogue's one-formal, no-default TYPE entries."""
    def field(match):
        typ, name = match.groups()
        return match[0] if typ in {"return", "const", "throws"} else name + " :" + typ
    return re.sub(r"(?<![\w.:])([^\s:;()]+): ([A-Za-z_]\w*)(?=\s*[;)])", field, data)


def validate_signature(data: str):
    """Reject withdrawn type spellings in this catalogue's no-default subset.

    This check does not outlaw an initialized universal reference elsewhere
    in LMX. These source declarations describe typed formals, with no defaults
    that refer to a type value.
    """
    if not data.startswith('(') or not data.endswith(')'):
        raise ValueError('A catalogue signature needs one complete DATA group')
    if re.search(r'\b[A-Za-z_][A-Za-z_0-9.]*(?:@+|\[\])', data):
        raise ValueError('A catalogue type must use prefix notation')
    if re.search(r'(?:@+|\[\]):\s+[A-Za-z_]\w*\s+[A-Za-z_][\w.]*', data):
        raise ValueError('A catalogue formal must place its complete type before the colon')


def read_signatures(path: Path):
    rows = []
    current = None
    qualifier = None
    for number, raw in enumerate(path.read_text().splitlines(), 1):
        raw = metadata_inspection_text(raw)
        if not raw.strip() or raw.lstrip().startswith('#'):
            continue
        if raw in ('L2:', '    SelfbuildSignatures:', '        ---'):
            continue
        if re.fullmatch(r'        entry[0-9]+:', raw):
            current = {}
            qualifier = None
            rows.append(current)
            continue
        if current is None:
            raise ValueError(f'{path}:{number}: unexpected catalogue header')
        signature = re.fullmatch(r'            Signature :: (\(.*\))', raw)
        if signature:
            validate_signature(signature[1])
            current['signatureData'] = current_signature(signature[1])
            qualifier = None
            continue
        if raw == '            SourceReturnQualifier:':
            qualifier = current['sourceReturnQualifier'] = {}
            continue
        field = re.fullmatch(r'( {12}| {16})(\[\]char|int): (\w+) (.*)', raw)
        if not field:
            raise ValueError(f'{path}:{number}: unsupported catalogue record')
        indentation, kind, key, value = field.groups()
        record = qualifier if len(indentation) == 16 else current
        if record is None:
            raise ValueError(f'{path}:{number}: qualifier field without an owner')
        if len(indentation) == 12:
            qualifier = None
        record[key] = json.loads(value) if kind == '[]char' else int(value)
    for number, row in enumerate(rows, 1):
        required = {'name', 'source', 'sourceLine', 'signatureData', 'status', 'executed'}
        if not required <= row.keys():
            raise ValueError(f'{path}: entry {number} lacks {sorted(required - row.keys())}')
        if row['executed'] != 0:
            raise ValueError(f'{path}: a signature is not execution evidence')
    return rows


def write_signatures(path: Path, rows):
    out = [
        '# Internal L2 signature DATA; no method bodies are defined or executed.',
        '# Source paths and lines identify the source snapshot used for the catalogue.',
        '# Single formals use name :TYPE; :: describes their ordered DATA contract.',
        '# Native types and source qualifiers still require their provider/ABI contract.',
        'L2:',
        '    SelfbuildSignatures:',
    ]
    for number, row in enumerate(rows, 1):
        validate_signature(row['signatureData'])
        out.append(f'        entry{number:04d}:')
        for key in ('name', 'source', 'sourceLine'):
            value = row[key]
            kind = 'int' if isinstance(value, int) else '[]char'
            encoded = str(value) if kind == 'int' else json.dumps(value, ensure_ascii=False)
            out.append('            ' + single(key, kind, encoded))
        out.append('            Signature :: ' + current_signature(row['signatureData']))
        if qualifier := row.get('sourceReturnQualifier'):
            out.append('            SourceReturnQualifier:')
            for key, value in qualifier.items():
                out.append('                ' + single(key, '[]char', json.dumps(value, ensure_ascii=False)))
        out.append('            ' + single('status', '[]char', json.dumps(row['status'], ensure_ascii=False)))
        out.append('            executed :int 0')
        out.append('        ---')
    path.write_text('\n'.join(out) + '\n')

#!/usr/bin/env python3
"""One-shot source editing from the immutable old tree, never a compiler.

Only unchanged restored targets are eligible. Native layout names are explicit
types of the bootstrap ABI; ordinary LMX structures are not declaration types.
Quoted generated source and expected runtime output require separate review.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'tools/astra_mcp'))
import documentation_migration as dm
spec = importlib.util.spec_from_file_location('repair_test_sources', ROOT / 'tests/migrate_repair_20261214.py')
repair = importlib.util.module_from_spec(spec)
spec.loader.exec_module(repair)


def layout_types(text):
    result = set()
    inside = False
    for line in dm.masked(text).splitlines():
        if line.startswith('layout:'):
            inside = True
        elif line and not line[0].isspace() and not line.startswith('#'):
            inside = False
        if inside:
            match = re.fullmatch(r'    ([A-Za-z_]\w*):\s*', line)
            if match:
                result.add(match[1])
    return result


def public_heads(text):
    result = dm.published_group_heads(text)
    offset = 0
    inside = False
    for line in dm.masked(text).splitlines(keepends=True):
        if line.startswith('layout:'):
            inside = True
        elif line.strip() and not line[0].isspace():
            inside = False
        if inside:
            match = dm.HEAD.search(line)
            if match and dm.is_type(match['type'], set()):
                result.add(offset + match.start())
        offset += len(line)
    return result


def migrate(text, types):
    text = repair.migrate_extended_declarations(text)
    text = dm.migrate_legacy_dereferences(text)
    text, notes = dm.migrate_lmx(text, published_heads=public_heads(text), type_names=types)
    text = dm.migrate_address_paths(text, address_returns=True)
    text = repair.syntax_replace(text, r'\bdynamic(?=:(?!=))', 'context')
    text = repair.syntax_replace(text, r'\b(?:sys[\\.]typeof|typeof)(?=\s*\()', 'type')
    text = repair.syntax_replace(text, r'\bsys\\(?=[A-Za-z_])', 'sys.')
    def occurrence(m):
        return m[0] if m['name'] in dm.BUILTINS else '\\(' + m['index'] + ')' + m['name']
    text = repair.syntax_replace(text, r'\\\[(?P<index>[^\]\n]+)\](?P<name>[A-Za-z_]\w*)', occurrence)
    return text, notes


def main():
    manifest = json.loads((ROOT / 'lmx-dev/redesign/astra/restoration_manifest.json').read_text())
    records = manifest['files']
    type_names = {'uchar', 'ldouble', 'uintptr_t', 'intptr_t', 'time_t', 'timespec'}
    for item in records:
        if item['source'].endswith('.lm2'):
            type_names.update(layout_types((ROOT / item['source']).read_text()))
    report = []
    for item in records:
        target = ROOT / item['target']
        if target.suffix not in {'.lm2', '.lmx', '.lm1', '.lm3'}:
            continue
        if item['target'].startswith(('lmx-dev/bootstrap/', 'lmx-dev/js-parser/')):
            continue
        original = (ROOT / item['source']).read_bytes()
        if target.read_bytes() != original:
            report.append({'path': item['target'], 'status': 'preserved_edited_target'})
            continue
        updated, notes = migrate(original.decode(), type_names)
        target.write_text(updated)
        report.append({'path': item['target'], 'status': 'migrated_source',
                       'sourceSha256': hashlib.sha256(original).hexdigest(),
                       'editedSha256': hashlib.sha256(updated.encode()).hexdigest(),
                       'reviewNotes': notes})
    out = ROOT / 'lmx-dev/redesign/astra/restored_source_migration.json'
    out.write_text(json.dumps({'format': 'lmx.source-edit.v1', 'nativeLayoutTypes': sorted(type_names),
                               'notRuntimeEvidence': True, 'files': report}, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'files': len(report), 'nativeLayoutTypes': len(type_names),
                      'reviewNotes': sum(len(x.get('reviewNotes', [])) for x in report)}))


if __name__ == '__main__':
    main()

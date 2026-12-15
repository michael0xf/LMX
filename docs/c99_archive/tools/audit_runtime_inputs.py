#!/usr/bin/env python3
"""Reproducible source/retention audit; candidates require profile-aware review.

This scanner is not a C preprocessor and does not infer runtime requirements
merely from a filename or an unselected #ifdef branch.
"""
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path

TOKEN = re.compile(r'//[^\n]*|/\*[\s\S]*?\*/|"(?:[^"\\\n]|\\[\s\S])*"|\'(?:[^\'\\\n]|\\[\s\S])*\'')
CALL = re.compile(r'\b(?:fopen(?:64)?|freopen|open(?:64)?|dlopen|LoadLibrary\w*|getenv|json_load_file|xmlLoadCatalogs?|SDL_(?:LoadObject|GetEnvironmentVariable)|ma_dlopen)\s*\(')
RESOURCE = re.compile(r'(?:\.(?:json|conf|cfg|dat|bin|db|pem|crt|p12|pfx|so(?:\.\d+)*|dll|dylib|dtd|rng|xsd|ttf|otf|icc|sf2|onnx|nnb|ini|xml|metallib|spv))(?=$|[ /\\:])', re.I)
SUFFIXES = {'.c', '.h', '.cpp', '.cc', '.m', '.mm', '.inc'}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def lexical(text):
    """Discard comments, preserve positions and collect actual string tokens."""
    strings = []
    parts = []
    previous = 0
    for token in TOKEN.finditer(text):
        parts.append(text[previous:token.start()])
        value = token.group()
        if value.startswith(('//', '/*')):
            parts.append(re.sub(r'[^\n]', ' ', value))
        else:
            parts.append(value)
            if value.startswith('"'):
                strings.append((token.start(), value[1:-1]))
        previous = token.end()
    parts.append(text[previous:])
    return ''.join(parts), strings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--collection', type=Path, required=True)
    parser.add_argument('--retention', type=Path, required=True)
    parser.add_argument('--removed', type=Path, nargs='+', required=True)
    parser.add_argument('--quarantine', type=Path,
                        help='Optional original deleted files; omit when rechecking a delivered compact tree')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    root = args.collection.resolve()
    rows = json.loads(args.retention.read_text(encoding='utf-8'))['files']
    by_path = {row['path']: row for row in rows}
    components = {p.name: {'vendor': p.name, 'retained_files': 0,
        'production_source_files_scanned': 0, 'io_call_candidates': 0,
        'resource_literal_candidates': 0} for p in (root / 'vendor').iterdir() if p.is_dir()}
    for row in rows:
        path = Path(row['path'])
        if path.parts[0] == 'vendor':
            components[path.parts[1]]['retained_files'] += 1
    source_records = []
    literal_records = []
    calls = []
    integration_count = 0
    for row in rows:
        path = Path(row['path'])
        if row['category'] != 'B' or path.suffix.lower() not in SUFFIXES:
            continue
        full = root / path
        if not full.is_file():
            continue
        text = full.read_text(encoding='utf-8', errors='replace')
        code, strings = lexical(text)
        vendor = path.parts[1] if path.parts[0] == 'vendor' else '@integration'
        io = list(CALL.finditer(code))
        resources = [(position, s) for position, s in strings
                     if len(s) <= 512 and '\n' not in s and RESOURCE.search(s)]
        if vendor in components:
            components[vendor]['production_source_files_scanned'] += 1
            components[vendor]['io_call_candidates'] += len(io)
            components[vendor]['resource_literal_candidates'] += len(resources)
        else:
            integration_count += 1
        source_records.append({'path': path.as_posix(), 'sha256': digest(full)})
        for match in io:
            calls.append({'path': path.as_posix(), 'line': text.count('\n', 0, match.start()) + 1,
                          'call': match.group().rstrip(' (')})
        for position, literal in resources:
            literal_records.append({'path': path.as_posix(),
                'line': text.count('\n', 0, position) + 1, 'literal': literal})

    deleted = []
    for manifest in args.removed:
        data = json.loads(manifest.read_text(encoding='utf-8'))
        deleted.extend(data['files'] if isinstance(data, dict) else data)
    by_component = collections.defaultdict(list)
    for item in deleted:
        by_component[Path(item['path']).parts[1]].append(item)
    deletion_results = []
    for vendor, items in sorted(by_component.items()):
        names = {Path(item['path']).name for item in items}
        # Generic build/docs names need their full relative path to be useful.
        generic = {'CMakeLists.txt', 'Makefile.in', 'README.md', 'main.c',
                   'version.txt', '__init__.py', 'INSTALL.md.in', 'config.h.tmpl'}
        patterns = {item['path']: (Path(item['path']).name if Path(item['path']).name not in generic
                    else Path(item['path']).relative_to('vendor/' + vendor).as_posix()) for item in items}
        rx = re.compile('|'.join(re.escape(x) for x in sorted(set(patterns.values()), key=len, reverse=True)))
        hits = collections.defaultdict(list)
        for path in sorted((root / 'vendor' / vendor).rglob('*')):
            if not path.is_file() or path.stat().st_size > 8_000_000:
                continue
            data = path.read_bytes()
            if b'\0' in data[:4096]:
                continue
            text = data.decode('utf-8', errors='replace')
            for match in rx.finditer(text):
                key = match.group()
                if len(hits[key]) < 12:
                    line = text.count('\n', 0, match.start()) + 1
                    hits[key].append({'path': path.relative_to(root).as_posix(), 'line': line})
        for item in items:
            original = args.quarantine / item['path'] if args.quarantine else None
            exists = (root / item['path']).exists()
            deletion_results.append({'path': item['path'], 'bytes': item['bytes'],
                'sha256': item['sha256'], 'quarantine_sha256_matches': original.is_file() and digest(original) == item['sha256'] if original else None,
                'present_in_working_tree': exists,
                'previous_reason': item['reason'],
                'references_requiring_profile_review': hits[patterns[item['path']]]})
    args.output.mkdir(parents=True, exist_ok=True)
    summary = {'vendor_directories': len(components), 'production_source_files_scanned': len(source_records),
        'integration_source_files_scanned': integration_count, 'io_call_candidates': len(calls),
        'resource_literal_candidates': len(literal_records), 'prior_removals': len(deletion_results),
        'prior_removed_bytes': sum(x['bytes'] for x in deletion_results),
        'quarantine_hashes_verified': sum(x['quarantine_sha256_matches'] is True for x in deletion_results),
        'scope': 'Retained category B C-family sources; all vendor directories enumerated. Not preprocessing, linkage proof, or execution of every backend.'}
    for name, data in [('scan_summary.json', summary), ('vendor_scan.json', sorted(components.values(), key=lambda x:x['vendor'])),
                       ('runtime_literals.json', literal_records), ('runtime_calls.json', calls),
                       ('reviewed_source_hashes.json', source_records), ('prior_removals_recheck.json', deletion_results)]:
        (args.output / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()

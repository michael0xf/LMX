#!/usr/bin/env python3
"""Hash the final source/artifact tree, with explicitly ordered self exclusions."""
from pathlib import Path
import hashlib
import json

PATTERNS = Path(__file__).resolve().parents[1]
SPEC = PATTERNS.parent
PACKAGE = PATTERNS / 'LMX_Fn_Receivers'


def files(root, exclude):
    result = []
    for path in sorted(root.rglob('*'), key=lambda path: path.relative_to(root).as_posix()):
        if not path.is_file() or path.name in {'.DS_Store'} or path.suffix == '.pyc':
            continue
        if '__pycache__' in path.parts or '.git' in path.parts:
            continue
        relative = path.relative_to(root).as_posix()
        if relative in exclude:
            continue
        if path.is_symlink():
            raise ValueError('Unexpected symlink: ' + str(path))
        raw = path.read_bytes()
        result.append({'path': relative, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
    return result


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def main():
    verification_path = '../../tests/validation/data_frame_revision_20261130.json'
    verification = json.loads((SPEC / verification_path).read_bytes())
    edition = verification['revision']
    provenance = json.loads((PATTERNS / 'validation/tensor_baseline_20261127.json').read_text())
    base = provenance['base_archive']
    historical = provenance.get('historical_provenance', {})
    catalog = json.loads((PACKAGE / 'catalog.json').read_text())
    additions = json.loads((PACKAGE / 'CORE_ADDITIONS_20261123.json').read_text())
    current_additions = []
    for name in additions['addition_manifests']:
        current_additions.extend(json.loads((PACKAGE / name).read_text())['entries'])
    static = json.loads((PACKAGE / 'tests/STATIC_REPORT.json').read_text())
    assert not static['errors'], 'Fix source checks before publishing manifests'
    package_files = files(PACKAGE, {'MANIFEST.json'})
    write(PACKAGE / 'MANIFEST.json', {
        'revision': f'retained-data-frame-{edition}',
        'previous_revision': 'explicit-dynamic-declarations-2026-11-29',
        'base_archive': base['name'], 'base_archive_sha256': base['sha256'],
        'historical_provenance': historical,
        'public_receivers': len(catalog),
        'uploaded_public_operations_before_canonicalization': base['public_names'],
        'historical_public_additions': [row['name'] for row in current_additions],
        'historical_original_public_count': additions['baseline_public_count'],
        'other_named_pattern_symbols': len(json.loads((PACKAGE / 'value_symbols.json').read_text())),
        'implementation_layer': 'single_current_core',
        'kernel_bridges': len(static['provider_methods']),
        'provider_methods': static['provider_methods'],
        'source_parts': static['source_parts'], 'source_lines': static['source_lines'],
        'prepared_assertions': static['prepared_assertions'],
        'named_signature_form': 'Name :: Signature through the ordinary Expression operand protocol; no separate Frame',
        'type_constructor': '->: ordered TYPE inputs followed by the result TYPE',
        'prefix_type_forms': ['@Struct: ptr', '[]type: array'],
        'runtime_executed': False, 'manifest_self_excluded': True,
        'files': package_files,
    })
    sbcl = PATTERNS / 'examples/SBCL_comparison'
    sbcl_files = files(sbcl, {'MANIFEST.sha256'})
    (sbcl / 'MANIFEST.sha256').write_text(''.join(f"{row['sha256']}  {row['path']}\n" for row in sbcl_files), encoding='utf-8', newline='\n')
    pattern_files = files(PATTERNS, {'MANIFEST.sha256'})
    (PATTERNS / 'MANIFEST.sha256').write_text(''.join(f"{row['sha256']}  {row['path']}\n" for row in pattern_files), encoding='utf-8', newline='\n')
    spec_files = files(SPEC, {'ARCHIVE_MANIFEST.json'})
    write(SPEC / 'ARCHIVE_MANIFEST.json', {
        'edition': edition, 'previous_edition': '2026-11-29',
        'base_archive': verification['authoritative_input'],
        'base_archive_sha256': 'a3d26793d5c29bf16c13a1df1d3b3fe5d2a7f3803def56e8ff24866e6934f6db',
        'previous_manifest_basis': {
            'edition': '2026-11-29', 'base_archive': 'LMX.TAR(3).GZ',
            'base_archive_sha256': '1430cb4c152c2890b8aa3a360e6f3d8224a7020af11599fa9c7d354d68f90346',
        },
        'historical_provenance': historical,
        'scope': 'Complete merged specification, receiver sources, examples, comparison publications and their inventories.',
        'delivery_mode': 'changes_only',
        'delta_manifest_sha256': '61159adfb87c1abc3537f69829aba73110edb72ecac81c8a372485695408eba2',
        'source_verification': verification_path,
        'fable_answers': 'FABLE_CLARIFICATIONS.md',
        'self_excluded': True, 'excluded_metadata': ['.DS_Store', '__pycache__', '*.pyc', '.git'],
        'file_count_without_manifest': len(spec_files), 'files': spec_files,
    })
    print(json.dumps({'package_files': len(package_files), 'patterns_files': len(pattern_files),
                      'spec_files_with_manifest': len(spec_files) + 1}))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Hash the final source/artifact tree, with explicitly ordered self exclusions."""
from pathlib import Path
import argparse
from datetime import date
import hashlib
import importlib.util
import json
import os
import re
import subprocess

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


def git_input(project, commit):
    """Read the immutable input identity; never label the working tree a commit."""
    if not re.fullmatch(r'[0-9a-f]{40}', commit):
        raise ValueError('--base-commit must be an exact 40-character Git commit')
    actual = subprocess.check_output(
        ['git', 'rev-parse', '--verify', commit + '^{commit}'], cwd=project, text=True).strip()
    if actual != commit:
        raise ValueError('Base commit differs from the requested object')

    def read(name):
        return json.loads(subprocess.check_output(['git', 'show', commit + ':' + name], cwd=project))

    package = read('docs/spec/patterns/LMX_Fn_Receivers/MANIFEST.json')
    spec = read('docs/spec/ARCHIVE_MANIFEST.json')
    digest = hashlib.sha256()
    process = subprocess.Popen(['git', 'archive', '--format=tar', commit, 'docs/spec'],
                               cwd=project, stdout=subprocess.PIPE)
    assert process.stdout is not None
    for chunk in iter(lambda: process.stdout.read(1024 * 1024), b''):
        digest.update(chunk)
    process.stdout.close()
    if process.wait():
        raise ValueError('Cannot hash the baseline Git archive')
    return package, spec, digest.hexdigest()


def rebuild_current(commit):
    """Hash the current documentation after generation, without runtime claims.

    Ordered dependencies: receipt -> package -> SBCL -> comparisons -> patterns
    -> spec. Each inventory excludes itself. The receipt names source evidence,
    never a hash of an inventory which will include the receipt.
    """
    project = SPEC.parents[1]
    original_package, original_spec, archive_sha = git_input(project, commit)
    model_path = PATTERNS / 'PUBLICATION_DATA.json'
    model_bytes = model_path.read_bytes()
    model = json.loads(model_bytes)
    edition = date.fromisoformat(model['edition']).isoformat()
    revision = 'astra-language-repair-' + edition
    static_path = PACKAGE / 'tests/STATIC_REPORT.json'
    static_bytes = static_path.read_bytes()
    static = json.loads(static_bytes)
    if static['errors'] or static.get('lmx_runtime_executed'):
        raise ValueError('Expected current source checks with no errors and no runtime claim')
    definition = importlib.util.spec_from_file_location('lmx_current_assembly', PACKAGE / 'tools/assemble.py')
    assembly = importlib.util.module_from_spec(definition)
    definition.loader.exec_module(assembly)
    assembled = assembly.assembled()
    combined = PACKAGE / static['combined_file']
    if combined.read_text(encoding='utf-8') != assembled:
        raise ValueError('Reassemble current LMX sources before hashing their inventory')
    if static['source_parts'] != len(assembly.PARTS) or static['source_lines'] != len(assembled.splitlines()):
        raise ValueError('The source report has stale part/line counts')
    catalogue = json.loads((PACKAGE / 'catalog.json').read_text())
    if static['requested_receivers'] != len(catalogue):
        raise ValueError('The source report has a stale public method count')

    evidence = []
    for prefix in ('pdf_generation', 'workbook_publication'):
        path = PATTERNS / 'validation' / (prefix + '_' + edition.replace('-', '') + '.json')
        content = path.read_bytes()
        receipt = json.loads(content)
        if receipt.get('source_sha256') != hashlib.sha256(model_bytes).hexdigest():
            raise ValueError('Publication receipt uses another model: ' + str(path))
        for row in receipt['files']:
            artifact = PATTERNS / row['file']
            if row.get('sha256') and hashlib.sha256(artifact.read_bytes()).hexdigest() != row['sha256']:
                raise ValueError('Publication artifact differs from its receipt: ' + str(artifact))
            if row.get('byte_identical_to') and artifact.read_bytes() != (PATTERNS / row['byte_identical_to']).read_bytes():
                raise ValueError('Publication mirror differs: ' + str(artifact))
        evidence.append({'path': path.relative_to(SPEC).as_posix(),
                         'sha256': hashlib.sha256(content).hexdigest(), 'files': len(receipt['files'])})

    report_path = PATTERNS / 'validation' / ('documentation_repair_' + edition.replace('-', '') + '.json')
    report = {
        'revision': edition, 'revision_name': revision, 'base_commit': commit,
        'authoritative_input': 'git archive --format=tar ' + commit + ' docs/spec',
        'authoritative_input_sha256': archive_sha,
        'scope': 'Current source assembly, source report, publication receipts and hash inventories; no language execution.',
        'source_parts': len(assembly.PARTS), 'source_lines': len(assembled.splitlines()),
        'public_methods': len(catalogue), 'canonical_variants': static['canonical_variants'],
        'source_report': static_path.relative_to(SPEC).as_posix(),
        'source_report_sha256': hashlib.sha256(static_bytes).hexdigest(),
        'assembled_source_sha256': hashlib.sha256(combined.read_bytes()).hexdigest(),
        'publication_model': model_path.relative_to(SPEC).as_posix(),
        'publication_model_sha256': hashlib.sha256(model_bytes).hexdigest(),
        'publication_receipts': evidence, 'runtime_execution': 'NOT_RUN',
    }
    write(report_path, report)
    package = {k: v for k, v in original_package.items() if k != 'files'}
    package.update(
        revision=revision, previous_revision=original_package['revision'], base_commit=commit,
        base_archive=report['authoritative_input'], base_archive_sha256=archive_sha,
        public_receivers=len(catalogue), kernel_bridges=len(static['provider_methods']),
        provider_methods=static['provider_methods'], source_parts=len(assembly.PARTS),
        source_lines=len(assembled.splitlines()), prepared_assertions=static['prepared_assertions'],
        prefix_type_forms=['ptr :@Struct', 'array :[]type', 'TYPE: a := 1, b := 2'],
        operator_registration='sys.operators: operation/template; template left/right 0/1, 1/0 or 1/1',
        runtime_executed=False, manifest_self_excluded=True,
        current_revision_evidence=os.path.relpath(report_path, PACKAGE),
        files=files(PACKAGE, {'MANIFEST.json'}),
    )
    write(PACKAGE / 'MANIFEST.json', package)
    comparision = SPEC / 'comparision'
    for directory in (comparision / 'SBCL_comparison', comparision, PATTERNS):
        inventory = files(directory, {'MANIFEST.sha256'})
        (directory / 'MANIFEST.sha256').write_text(''.join(
            row['sha256'] + '  ' + row['path'] + '\n' for row in inventory), encoding='utf-8', newline='\n')
    spec_files = files(SPEC, {'ARCHIVE_MANIFEST.json'})
    spec = {k: v for k, v in original_spec.items() if k not in {'files', 'delta_manifest_sha256'}}
    spec.update(
        edition=edition, revision_name=revision, previous_edition=original_spec['edition'],
        base_commit=commit, base_archive=report['authoritative_input'], base_archive_sha256=archive_sha,
        previous_manifest_basis={k: original_spec[k] for k in
            ('edition', 'base_archive', 'base_archive_sha256', 'source_verification') if k in original_spec},
        source_verification=os.path.relpath(report_path, SPEC), delivery_mode='changes_only',
        self_excluded=True, file_count_without_manifest=len(spec_files), files=spec_files,
    )
    write(SPEC / 'ARCHIVE_MANIFEST.json', spec)
    print(json.dumps({'revision': revision, 'base_commit': commit, 'package_files': len(package['files']),
                      'spec_files_with_manifest': len(spec_files) + 1, 'source_parts': len(assembly.PARTS),
                      'runtime_execution': 'NOT_RUN'}, ensure_ascii=False))


def rebuild_revision(report_path, baseline_spec):
    """Hash the current tree while retaining immutable baseline provenance."""
    verification = json.loads(report_path.read_text())
    original_package = json.loads((baseline_spec / 'patterns/LMX_Fn_Receivers/MANIFEST.json').read_text())
    original_spec = json.loads((baseline_spec / 'ARCHIVE_MANIFEST.json').read_text())
    static = json.loads((PACKAGE / 'tests/STATIC_REPORT.json').read_text())
    if static['errors']:
        raise ValueError('Fix current source checks before publishing manifests')
    package = {k: v for k, v in original_package.items() if k != 'files'}
    package.update(
        revision=verification['revision_name'],
        previous_revision=original_package['revision'],
        base_archive=verification['authoritative_input'],
        base_archive_sha256=verification['authoritative_input_sha256'],
        public_receivers=len(json.loads((PACKAGE / 'catalog.json').read_text())),
        kernel_bridges=len(static['provider_methods']),
        provider_methods=static['provider_methods'],
        source_parts=static['source_parts'], source_lines=static['source_lines'],
        prepared_assertions=static['prepared_assertions'], runtime_executed=False,
        current_revision_evidence=os.path.relpath(report_path, PACKAGE),
        files=files(PACKAGE, {'MANIFEST.json'}),
    )
    write(PACKAGE / 'MANIFEST.json', package)
    comparision = SPEC / 'comparision'
    sbcl = comparision / 'SBCL_comparison'
    sbcl_files = files(sbcl, {'MANIFEST.sha256'})
    (sbcl / 'MANIFEST.sha256').write_text(''.join(f"{r['sha256']}  {r['path']}\n" for r in sbcl_files))
    comparison_files = files(comparision, {'MANIFEST.sha256'})
    (comparision / 'MANIFEST.sha256').write_text(''.join(
        f"{row['sha256']}  {row['path']}\n" for row in comparison_files), encoding='utf-8', newline='\n')
    pattern_files = files(PATTERNS, {'MANIFEST.sha256'})
    (PATTERNS / 'MANIFEST.sha256').write_text(''.join(f"{r['sha256']}  {r['path']}\n" for r in pattern_files))
    spec_files = files(SPEC, {'ARCHIVE_MANIFEST.json'})
    manifest = {k: v for k, v in original_spec.items() if k not in {'files', 'delta_manifest_sha256'}}
    manifest.update(
        edition=verification['revision'], revision_name=verification['revision_name'],
        previous_edition=original_spec['edition'],
        base_archive=verification['authoritative_input'],
        base_archive_sha256=verification['authoritative_input_sha256'],
        previous_manifest_basis={k: original_spec[k] for k in
            ('edition', 'base_archive', 'base_archive_sha256', 'source_verification') if k in original_spec},
        source_verification=os.path.relpath(report_path, SPEC),
        delivery_mode='changes_only', self_excluded=True,
        file_count_without_manifest=len(spec_files), files=spec_files,
    )
    write(SPEC / 'ARCHIVE_MANIFEST.json', manifest)
    print(json.dumps({'package_files': len(package['files']), 'patterns_files': len(pattern_files),
                      'spec_files_with_manifest': len(spec_files) + 1, 'revision': verification['revision_name']}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--revision-report', type=Path, help='Current revision receipt with input identity')
    parser.add_argument('--baseline-spec', type=Path, help='Immutable baseline docs/spec directory')
    parser.add_argument('--current', action='store_true', help='Inventory the current generated documentation and publication')
    parser.add_argument('--base-commit', help='Exact Git input commit for --current')
    args = parser.parse_args()
    if args.current:
        if not args.base_commit or args.revision_report or args.baseline_spec:
            parser.error('--current requires --base-commit and cannot use the archive-report options')
        rebuild_current(args.base_commit)
        return
    if args.base_commit:
        parser.error('--base-commit requires --current')
    if args.revision_report:
        if not args.baseline_spec:
            parser.error('--revision-report requires --baseline-spec')
        rebuild_revision(args.revision_report.resolve(), args.baseline_spec.resolve())
        return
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
    comparision = SPEC / 'comparision'
    sbcl = comparision / 'SBCL_comparison'
    sbcl_files = files(sbcl, {'MANIFEST.sha256'})
    (sbcl / 'MANIFEST.sha256').write_text(''.join(f"{row['sha256']}  {row['path']}\n" for row in sbcl_files), encoding='utf-8', newline='\n')
    comparison_files = files(comparision, {'MANIFEST.sha256'})
    (comparision / 'MANIFEST.sha256').write_text(''.join(
        f"{row['sha256']}  {row['path']}\n" for row in comparison_files), encoding='utf-8', newline='\n')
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

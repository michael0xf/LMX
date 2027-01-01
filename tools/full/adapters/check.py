#!/usr/bin/env python3
"""Compare L2 adapters with a native Full image. --tool also builds and runs an L2 client."""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CATALOGUE = ROOT / 'docs/core_catalog'
sys.path.insert(0, str(HERE.parent))
import audit

DYNAMIC = {'sqlite3_libversion_number', 'LZ4_versionNumber', 'ZSTD_versionNumber',
           'mz_zip_validate_file_archive'}
INLINE = {'glm_sign'}
SMOKE = DYNAMIC | INLINE


def rows():
    """Stream the two ID maps, skipping the large reverse/legacy maps in the index."""
    decoder = json.JSONDecoder()
    block = 1024 * 1024
    with gzip.open(CATALOGUE / 'bindings/index.json.gz', 'rt', encoding='utf-8') as source:
        buf = source.read(block)
        counts, _ = decoder.raw_decode(buf, buf.index('"counts":') + len('"counts":'))
        for group in ('entries', 'unavailable'):
            marker = f'"{group}":{{'
            while marker not in buf:
                part = source.read(block)
                if not part:
                    raise ValueError(f'Missing {group} in adapter index')
                buf = buf[-len(marker):] + part
            pos = buf.index(marker) + len(marker)
            for i in range(counts[group]):
                if len(buf) - pos < block // 2:
                    buf = buf[pos:] + source.read(block)
                    pos = 0
                key, pos = decoder.raw_decode(buf, pos)
                if buf[pos] != ':':
                    raise ValueError(f'Missing adapter record {key}')
                row, pos = decoder.raw_decode(buf, pos + 1)
                if row['id'] != key or buf[pos] != (',' if i + 1 < counts[group] else '}'):
                    raise ValueError(f'Invalid adapter index at {key}')
                pos += 1
                yield group, row
            buf = buf[pos:]
        if source.read().strip() or buf.strip() != '}':
            raise ValueError('Unexpected trailing adapter index data')


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n', encoding='utf-8')


def imported_names(nm, library, fmt):
    if fmt != 'ELF':
        return set()
    return {line.split()[0].split('@', 1)[0]
            for line in audit.run(nm, '-P', '-D', '-u', library) if line.split()}


def related_names(row, defined, clones):
    # These are spelling hints, never a substitute for an exact ABI match.
    name = row['native_symbol']
    possible = {row['symbol'], '_' + name}
    if row['component'] == 'extras:cglm' and name.startswith('glm_'):
        possible.add('glmc_' + name[4:])
    return ((possible - {name}) & defined) | clones.get(name, set())


def source_category(row, bodies, kinds):
    # Source evidence is independent of compiler switches selected for this image.
    if row['availability'] == 'not_built_in_target_graphics_api':
        return 'graphics_api'
    if kinds and all(k.startswith('header_') for k in kinds):
        return (next(iter(kinds)) if len(kinds) == 1 else 'header_mixed')
    if row['availability'] != 'declared_source_profile_not_link_checked':
        return row['availability']
    if not bodies:
        return 'no_indexed_body'
    if all(b['conditions'] for b in bodies):
        return 'conditional_body'
    if re.search(r'\bstatic\b', row['source_signature']):
        return 'static_declaration'
    if all('/contrib/ports/' in b['path'] for b in bodies):
        return 'port_sources'
    if all('/H5FDsubfiling/' in b['path'] for b in bodies):
        return 'hdf5_subfiling_vfd'
    if all(b['conditions'] or 'win32' in b['path'] for b in bodies):
        return 'win32_or_conditional'
    return 'check_source'


def inventory(args):
    fmt, _ = audit.image(args.library)
    exports = audit.exports(args, args.library, fmt)
    defined = audit.symbols(args.nm, args.library, fmt) | exports
    imports = imported_names(args.nm, args.library, fmt)
    clones = defaultdict(set)
    for symbol in defined:
        if re.search(r'\.(?:part|constprop|isra|llvm|cold)(?:\.|$)', symbol):
            clones[symbol.split('.', 1)[0]].add(symbol)
    with gzip.open(CATALOGUE / 'bindings/help/implementations.json.gz', 'rt', encoding='utf-8') as f:
        locations = json.load(f)['entries']
    totals = defaultdict(Counter)
    components = defaultdict(Counter)
    gaps = defaultdict(Counter)
    samples = {}
    with (args.output / 'adapters.tsv').open('w', encoding='utf-8', newline='') as f, \
            (args.output / 'review.tsv').open('w', encoding='utf-8', newline='') as review:
        out, check = (csv.writer(file, delimiter='\t', lineterminator='\n') for file in (f, review))
        header = ('adapter', 'id', 'component', 'body_path', 'native_symbol', 'image', 'source_kinds',
                  'source_profile', 'requirements', 'source_category', 'related_names', 'elf_import',
                  'declaration', 'declaration_conditions', 'implementations_and_conditions')
        out.writerow(header)
        check.writerow(header)
        for group, row in rows():
            key, name = row['id'], row['native_symbol']
            bodies = locations.get(key, [])
            kinds = {s['implementation_kind'] for s in bodies}
            state = ('exported' if name in exports else
                     'defined_not_exported' if name in defined else 'not_observed')
            category = source_category(row, bodies, kinds)
            hints = related_names(row, defined, clones) if state == 'not_observed' else set()
            evidence = [f"{s['path']}:{s['line']} [{', '.join(s['conditions'])}]" for s in bodies]
            declaration = row['source']
            fields = (group, key, row['component'], row['body_path'], name, state,
                      ','.join(sorted(kinds)) or 'unresolved', row['availability'],
                      ' | '.join(row['requirements']), category, ','.join(sorted(hints)),
                      int(name in imports) if fmt == 'ELF' else '',
                      f"{declaration['path']}:{declaration['line']}", ' | '.join(row['conditions']),
                      ' | '.join(evidence))
            out.writerow(fields)
            totals[group][state] += 1
            if group == 'entries':
                component = row['component']
                components[component][state] += 1
                if state == 'not_observed':
                    gaps[component][category] += 1
                    if category in ('check_source', 'no_indexed_body', 'static_declaration',
                                    'port_sources', 'hdf5_subfiling_vfd', 'win32_or_conditional'):
                        check.writerow(fields)
                if name in SMOKE:
                    samples[name] = row
    missing = sum(gaps.values(), Counter())
    report = dict(library=args.library.name, format=fmt,
                  sha256=hashlib.sha256(args.library.read_bytes()).hexdigest(),
                  symbol_matches=totals, adapters_by_component=components,
                  unobserved_by_source=missing, unobserved_by_component=gaps,
                  smoke_missing_exports=sorted(DYNAMIC - exports))
    write_json(args.output / 'coverage.json', report)
    print(fmt, json.dumps(totals), flush=True)
    print('Unobserved adapter names by source:', json.dumps(missing), flush=True)
    return samples, report


def extract(sample, src):
    """Take a DATA declaration and the unmodified method body from the catalogue."""
    lines = (CATALOGUE / sample['adapter_file']).read_text(encoding='utf-8').splitlines()
    package, *parents, group, name = sample['body_path'].split('\\')
    start, body = sample['data_line'] - 1, sample['body_line'] - 1
    data = lines[start:start + len(sample['data']) + 2]
    method = lines[body:body + 2]
    if (data[0].strip() != group + ':' or not data[-1].strip().startswith('return:') or
            method[0].strip() != name + ':' or
            not method[1].strip().startswith('return: ' + sample['native_gate'] + '(')):
        raise ValueError(f"Stale adapter index at {sample['id']}")
    header = ROOT / sample['source']['path']
    if header.name == 'miniz_zip.h':
        header = header.with_name('miniz.h')
        # The seed spells native aliases with the c. qualifier. Keep the exact C types.
        data = [re.sub(r'\b(mz_uint|mz_zip_error|mz_bool)\b', r'c.\1', s) for s in data]
    include = sample['native_header'] if header.name == 'util.h' else header.name
    block = [f'include: "<{include}>"']
    block.extend('    ' * n + part + ':' for n, part in enumerate(parents))
    (src / package).mkdir(exist_ok=True)
    with (src / package / (package + '.lm2')).open('a', encoding='utf-8') as f:
        f.write('\n'.join(block + data + method) + '\n')
    return header, include


def copy_header(header, target):
    """Keep the quoted-include closure of the pinned headers, including SIMD variants."""
    if target.exists():
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(header, target)
    for name in re.findall(r'^\s*#\s*include\s*"([^"]+)"', header.read_text(encoding='utf-8'), re.M):
        copy_header(header.parent / name, target.parent / name)


def write_sample(samples, dest):
    """Create a movable kit example without any dependency on the checkout at run time."""
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        raise ValueError(f'Expected an empty sample directory: {dest}')
    src = dest / 'src'
    src.mkdir()
    for filename in ('recipe.lm2', 'program.lm2'):
        shutil.copyfile(HERE / filename, src / filename)
    shutil.copy(HERE / 'check.sh', dest)
    shutil.copyfile(HERE / 'README.md', dest / 'README.md')
    with (dest / 'methods.txt').open('w', encoding='utf-8', newline='\n') as methods:
        for sample in samples.values():
            header, include = extract(sample, src)
            copy_header(header, dest / 'include' / include)
            package, *parents, name = sample['body_path'].split('\\')
            entry = '\\'.join((package, '_'.join(parents), name))
            methods.write(json.dumps(entry) + '\n')
    with zipfile.ZipFile(dest / 'sample.zip', 'w') as z:
        z.writestr(zipfile.ZipInfo('sample.txt'), b'LMX Full adapter client\n',
                   compress_type=zipfile.ZIP_DEFLATED)
    (dest / 'licenses').mkdir()
    for path in ('sqlite3/PUBLIC_DOMAIN_NOTICE.txt', 'zstd/LICENSE', 'lz4/lib/LICENSE',
                 'miniz/LICENSE', 'cglm/LICENSE'):
        shutil.copyfile(ROOT / 'third_party/lmx_c99_compact/vendor' / path,
                        dest / 'licenses' / (path.split('/')[0] + '.txt'))


def run_client(args, samples, report):
    missing = sorted((SMOKE - samples.keys()) | set(report['smoke_missing_exports']))
    if missing:
        raise ValueError('Missing L2 test adapters or exports: ' + ', '.join(missing))
    if report['format'] == 'PE' and args.tool:
        raise ValueError('PE requires a native client runner with a matching import library')
    with tempfile.TemporaryDirectory() as temp:
        sample = args.sample or Path(temp)
        write_sample(samples, sample)
        if args.tool:
            subprocess.run(['bash', sample / 'check.sh', args.tool.resolve(), args.library,
                            ROOT / 'tools/lmx_dev/target_row.sh'], check=True, timeout=300,
                           env=dict(os.environ, CC=args.cc))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('library', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--nm', default=os.environ.get('NM', 'nm'))
    parser.add_argument('--objdump', default=os.environ.get('OBJDUMP', 'objdump'))
    parser.add_argument('--cc', default=os.environ.get('CC', 'cc'))
    parser.add_argument('--tool', type=Path, help='native seed executable with its lmx.build')
    parser.add_argument('--sample', type=Path, help='create standalone LMX/abi/full/check in a new or empty directory')
    args = parser.parse_args()
    args.library = args.library.resolve(strict=True)
    args.output.mkdir(parents=True, exist_ok=True)
    for path in ('coverage.json', 'adapters.tsv', 'review.tsv', 'run.json'):
        (args.output / path).unlink(missing_ok=True)
    samples, report = inventory(args)
    result = dict(status='not_run', sha256=report['sha256'],
                  shared={k: v['body_path'] for k, v in samples.items() if k in DYNAMIC},
                  inline={k: v['body_path'] for k, v in samples.items() if k in INLINE})
    if args.tool or args.sample:
        try:
            run_client(args, samples, report)
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            result.update(status='failed', reason=str(exc))
            write_json(args.output / 'run.json', result)
            raise
        if args.tool:
            result['status'] = 'passed'
    write_json(args.output / 'run.json', result)
    print('L2 adapter test:', result['status'])


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# prepare_nb.py GEN [--dry]  (mac-haiku, 28 December 2026, as mac-opus asked)
# The neighbour tables nb0 and nb1 (build/texts, read only) keep only the rows whose name is in tools/lmx_dev/acceptance_cases.tsv
# and is not named in neighbours/exclude.txt (optional, one name per line). A kept row takes its file, entry, expectation and note
# from that table. The other rows are left out: the rows of the 231 parts (the prefixes of mac-opus's message) and any others; they are
# written to dropped-nb0.tsv and dropped-nb1.tsv here. Nothing is copied: a kept row's file must already be in GEN/sources, else the
# script stops. The count is printed; mac-opus confirmed 329 (his earlier 313 subtracted the 29 from a total that did not hold them). --dry writes nothing.
import os
import pathlib
import sys

PREFIXES = ('copy_frame_', 'immutable_build_', 'import_own_', 'copy_own_method', 'copy_path_read_refused', 'immutable_interp')
dry = '--dry' in sys.argv[1:]
gen = pathlib.Path([a for a in sys.argv[1:] if a != '--dry'][0])
out = pathlib.Path('dev/k3-work/mac-haiku/neighbours')
exclude_file = out / 'exclude.txt'


def rows(path):
    return [l for l in path.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]


table = {}
for line in rows(pathlib.Path('tools/lmx_dev/acceptance_cases.tsv')):
    table.setdefault(line.split('\t')[0], []).append(line)
excluded = set(rows(exclude_file)) if exclude_file.is_file() else set()

problems = []
total = 0
for name in ('nb0', 'nb1'):
    lines = rows(pathlib.Path('build/texts', name + '.tsv'))
    kept, dropped, differs = [], [], 0
    for line in lines:
        f = line.split('\t')
        hit = table.get(f[0])
        if hit is None or f[0] in excluded:
            dropped.append(line)
            continue
        if len(hit) > 1:
            problems.append(f'{name}: {f[0]} is listed {len(hit)} times in acceptance_cases.tsv')
        acc = hit[0].split('\t')
        if acc[1:4] != f[1:4]:
            differs += 1
            print(f'  {name}: {f[0]}: the table says {acc[3][:40]!r}, the neighbour table says {f[3][:40]!r}')
        rel = os.path.normpath(os.path.join('tests', acc[1]))  # '../programs/x' -> 'programs/x'; 'x' -> 'tests/x'
        if not (gen / 'sources' / rel).is_file():
            problems.append(f'{name}: {f[0]}: {rel} is not in the generation sources')
        kept.append(hit[0])
    total += len(kept)
    by_prefix = sum(1 for l in dropped if l.split('\t')[0].startswith(PREFIXES))
    print(f'{name}: rows {len(lines)}, kept {len(kept)}, left out {len(dropped)} (of them by the 231 prefixes: {by_prefix}); '
          f'kept rows whose file, entry or expectation differs from the table: {differs}')
    if not dry:
        out.mkdir(parents=True, exist_ok=True)
        (out / f'{name}.tsv').write_text('\n'.join(kept) + '\n', encoding='utf-8')
        (out / f'dropped-{name}.tsv').write_text('\n'.join(dropped) + '\n', encoding='utf-8')
print(f'kept in total {total} (the rule as written; confirmed by mac-opus); exclude.txt lists {len(excluded)} names')
if problems:
    print('STOP:')
    print('\n'.join(problems[:20]))
    sys.exit(3)
print('dry run ok' if dry else 'tables written')

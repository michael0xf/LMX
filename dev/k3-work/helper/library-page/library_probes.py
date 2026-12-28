#!/usr/bin/env python3
"""library_probes.py (helper, 28 December 2026; opus's order: the page by the library's road, the same script for both trees).

  make TREE OUT [--packages fx] [--names FILE]
      writes TREE/lmx-dev/kernel-3/tests/kst_NNN.lm2: one probe per catalogue variant, called BY NAME through the library
      (note `library: LIBRARY;`, and `packages: fx;` when given); OUT/table.tsv is the acceptance table (name, file, entry,
      expected, note; no header) and OUT/index.tsv the names of the probes (name, api, family, actuals).
  make TREE OUT --throws FILE [--packages fx]
      the second pass: the same probes with `throws:` of the method, only for the names in FILE (those whose refusal says the
      failure is neither caught nor declared by the caller).
  page OUT_A OUT_B LABEL_A LABEL_B PAGE.md
      the side-by-side table of the causes of refusal, from the results.tsv of two acceptance runs over the same table.
"""
import argparse
import json
import pathlib
import re
from collections import Counter

CATALOG = 'docs/spec/patterns/LMX_Fn_Receivers/catalog.json'
LIBRARY = 'docs/spec/patterns/LMX_Fn_Receivers/src'
ENTRY = 'Probe\\run'
EXPECTED = '1'

# the fixed start of each cause (the words the tool says); the rest of a refusal names the thing it is about and is not a cause of its own
CAUSES = (
    'A name that is not declared here is not written yet',
    'the name is not declared',
    'a failure of the method called is neither caught nor declared',
    'a step through a bare `@` with no written value of a known model',
    'return: value in a method whose group describes no result',
    'The parent of what an input holds is not written yet',
    'the call gives more actuals than the method has inputs',
    'an Array is no address: the address of the Array is written',
    'the library of this method is not among the components of the build',
    'an operation whose operands only a conversion joins',
    'the conversion table has no route',
    'A name whose TYPE is not known here is not written yet',
    'the address of a method whose input has a computed declared value',
    'A statement that is a bare word is not written yet',
    'A call of a method reached through a path is not written yet',
    'a field read through a bare pointer, whose Structure is not named at the place, is not written yet',
    'a path through a pointer to no Structure is not interpreted yet',
    'a place of this TYPE is not interpreted yet',
    'a call of what is not one method of the program is not interpreted yet',
    'a dereference of a null pointer',
    'a group of several expressions has no one value',
    'a return: with a value where the group describes no result is not interpreted yet',
    'a failure that no caller handles left the method that was started',
)


def arguments(variant):
    """The actuals of the call: the same rule as tools/kernel_status.py (a text is "", an @ is @fixture, an lmx is @int, else 0)."""
    values = []
    for declaration in variant['implementation_contract']['declared_inputs']:
        left, _, right = declaration.partition(':')
        type_name = (right if left.endswith(' ') else left).split()[0]
        if type_name == '[]char':
            value = '""'
        elif type_name == '@':
            value = '@fixture'
        elif type_name == 'lmx':
            value = '@int'
        else:
            value = '0'
        values.append(value)
    return ' '.join(values)


def variants(tree):
    catalogue = json.loads((tree / CATALOG).read_text(encoding='utf-8'))
    for operation in catalogue:
        for variant in operation['variants']:
            yield variant


def program(api, actuals, throws, bare):
    # bare: the call names the method only (`types(…)`), as the library's own example does (`foldl(…)`); the group path is not visible by name
    callee = api.split('\\')[-1] if bare else api
    lines = ['Probe:', '    return: int', '    run:']
    if throws:
        lines.append('        throws: copy(@(' + api + '\\throws))')
    lines += ['        fixture :[3]int [1 2 3]', '        ' + callee + '(' + actuals + ')', '        return: 1', '']
    return '\n'.join(lines)


def make(tree, out, packages, names, throws, bare):
    tests = tree / 'lmx-dev/kernel-3/tests'
    tests.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    note = ('packages: ' + packages + '; ' if packages else '') + 'library: ' + LIBRARY + '; probe by name'
    table, index = [], []
    for number, variant in enumerate(variants(tree)):
        name = 'kst_%03d' % number + ('t' if throws else '')
        if names is not None and name not in names:
            continue
        api = variant['api']
        actuals = arguments(variant)
        (tests / (name + '.lm2')).write_text(program(api, actuals, throws, bare), encoding='utf-8', newline='\n')
        table.append('\t'.join([name, name + '.lm2', ENTRY, EXPECTED, note]))
        index.append('\t'.join([name, api, variant['family'], actuals]))
    (out / 'table.tsv').write_text('\n'.join(table) + '\n', encoding='utf-8', newline='\n')
    (out / 'index.tsv').write_text('\n'.join(index) + '\n', encoding='utf-8', newline='\n')
    print('probes written: %d (throws pass: %s); table %s' % (len(table), throws, out / 'table.tsv'))


def cause(text):
    for start in CAUSES:
        if text.startswith(start):
            return start
    return text[:90]


def classify(result):
    """One acceptance result -> (kind, words)."""
    if result.startswith('PASS'):
        return 'pass', ''
    if result.startswith('REFUSED'):
        match = re.search(r'exit \d+: (.*)$', result)
        words = match.group(1) if match else result
        return 'refused', cause(words)
    if result.startswith('PREPARE'):
        return 'not prepared', cause(result[len('PREPARE'):].strip())
    return 'other', cause(result)


def read_results(folder):
    rows = {}
    for line in (folder / 'results.tsv').read_text(encoding='utf-8', errors='replace').splitlines():
        if not line or line.startswith('#') or '\t' not in line:
            continue
        name, result = line.split('\t', 1)
        rows[name] = result
    return rows


def page(out_a, out_b, label_a, label_b, path):
    rows_a, rows_b = read_results(out_a), read_results(out_b)
    names = sorted(set(rows_a) | set(rows_b))
    kinds_a = Counter(classify(rows_a[n])[0] for n in names if n in rows_a)
    kinds_b = Counter(classify(rows_b[n])[0] for n in names if n in rows_b)
    words_a = Counter(classify(rows_a[n])[1] for n in names if n in rows_a and classify(rows_a[n])[0] != 'pass')
    words_b = Counter(classify(rows_b[n])[1] for n in names if n in rows_b and classify(rows_b[n])[0] != 'pass')
    causes = sorted(set(words_a) | set(words_b), key=lambda c: -(words_a[c] + words_b[c]))
    lines = [
        '# Библиотека операций по дороге библиотеки: две таблицы причин',
        '',
        'Один и тот же скрипт `library_probes.py` для двух деревьев: ' + label_a + ' и ' + label_b + '.',
        'Каждый вариант каталога — программа `Probe`, вызывающая метод по имени через `library:`; ' + label_b + ' — с пакетом `fx`.',
        '',
        '| исход | ' + label_a + ' | ' + label_b + ' |',
        '|---|---|---|',
    ]
    for kind in ('pass', 'refused', 'not prepared', 'other'):
        lines.append('| ' + kind + ' | ' + str(kinds_a[kind]) + ' | ' + str(kinds_b[kind]) + ' |')
    lines += ['', '| причина отказа | ' + label_a + ' | ' + label_b + ' |', '|---|---|---|']
    for cause_text in causes:
        lines.append('| ' + cause_text.replace('|', '\\|') + ' | ' + str(words_a[cause_text]) + ' | ' + str(words_b[cause_text]) + ' |')
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    print('page written: ' + str(path))


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = cli.add_subparsers(dest='command', required=True)
    make_cli = sub.add_parser('make')
    make_cli.add_argument('tree', type=pathlib.Path)
    make_cli.add_argument('out', type=pathlib.Path)
    make_cli.add_argument('--packages', default='')
    make_cli.add_argument('--names', type=pathlib.Path)
    make_cli.add_argument('--throws', action='store_true')
    make_cli.add_argument('--bare', action='store_true', help='the call names the method only (by name)')
    page_cli = sub.add_parser('page')
    page_cli.add_argument('out_a', type=pathlib.Path)
    page_cli.add_argument('out_b', type=pathlib.Path)
    page_cli.add_argument('label_a')
    page_cli.add_argument('label_b')
    page_cli.add_argument('md', type=pathlib.Path)
    args = cli.parse_args()
    if args.command == 'make':
        names = None
        if args.names:
            names = set(args.names.read_text(encoding='utf-8').split())
        make(args.tree, args.out, args.packages, names, args.throws, args.bare)
    else:
        page(args.out_a, args.out_b, args.label_a, args.label_b, args.md)


if __name__ == '__main__':
    main()

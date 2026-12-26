"""Generate one LMX test per JSON row. Execute the selected tests on both book roots."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from receivers import LIB, ROOT, TEXT, VARIANTS, closure, code, probe

ROWS = json.loads((LIB/'tests/standard_text_numeric_cases.json').read_text())['cases']
SKIP = {'gcd', 'lcm', 'sign', 'clamp', 'divMod', 'minMax'}
CASES = {r['id']: r for r in ROWS if r['operation'] not in SKIP and not r['id'].startswith('TN_EQ_')}
PROFILES = {(name, v['family']): v for name, v in VARIANTS}
TEXT_PROFILE = {'trim', 'trimStart', 'trimEnd', 'padLeft', 'padRight', 'cycle', 'join'}
POINTERS = {'indexOf', 'lastIndexOf', 'compare', 'removePrefix', 'removeSuffix', 'translate'}
NUMBERS = {'sum', 'product', 'minimum', 'argMax'}


def string(value):
    return json.dumps(value, ensure_ascii=False)


def array(items):
    return '[' + ' '.join(map(str, items)) + ']'


def refs(lines, kind, values):
    names = []
    for i, value in enumerate(values):
        name = f'cell{i}'
        lines.append(f'{name} :{kind} {string(value)}')
        names.append('@' + name)
    lines.append('cells :[]@ ' + array(names))
    return '@cells'


def actuals(op, inputs, lines):
    if op == 'join':
        return [refs(lines, '[]char', inputs['parts']), string(inputs['separator'])]
    if op in NUMBERS:
        values = inputs['items']
        if op == 'product' or op == 'minimum':
            arg = refs(lines, 'int', values)
        else:
            lines.append('cells :[]int ' + array(values))
            arg = '@cells'
        if 'initial_record' in inputs:
            lines.append(f"seed :int {inputs['initial_record']}")
            return [arg, '@seed']
        return [arg]
    if op == 'format':
        # Avoid narrowing the 2**80 fixture through a machine integer literal.
        value = inputs['value']
        if isinstance(value, str):
            assert int(value) == 2**80
            lines += ['factor :bigint 65536', 'n :bigint (factor * factor * factor * factor * factor)']
        else:
            lines.append(f'n :bigint {value}')
        return ['n', str(inputs['base'])]
    if op == 'parse':
        return [string(inputs['text']), str(inputs['base'])]
    if op == 'compare' and 'first_bytes' in inputs:
        for name in ('first', 'second'):
            octets = inputs[name + '_bytes']
            values = [n if n < 128 else n - 256 for n in octets]
            lines.append(f'{name} :[]char ' + array(values))
        return ['@first', '@second']
    # Preserve the distinction between an absent optional argument and an empty value.
    keys = {
        'indexOf': ('text', 'part', 'start'), 'lastIndexOf': ('text', 'part', 'start'),
        'compare': ('first', 'second'), 'translate': ('text', 'from', 'to'),
        'cycle': ('text', 'count', 'rejectNegative'),
        'removePrefix': ('text', 'affix'), 'removeSuffix': ('text', 'affix'),
        'padLeft': ('text', 'width', 'fill'), 'padRight': ('text', 'width', 'fill'),
        'trim': ('text', 'chars'), 'trimStart': ('text', 'chars'), 'trimEnd': ('text', 'chars')
    }[op]
    if inputs.keys() - set(keys):
        raise ValueError(inputs)
    args = []
    for key in keys:
        if key not in inputs:
            continue
        value = inputs[key]
        if key == 'count' and value == 'MAX_INT':
            value = 2147483647  # Linux Tool 218, C int
        if isinstance(value, str) and op in POINTERS:
            lines.append(f'{key} :[]char {string(value)}')
            args.append('@' + key)
        else:
            args.append(string(value))
    return args


def verify(call, op, expected):
    if isinstance(expected, dict) and 'failure' in expected:
        return [call, 'return: 1']
    if op in {'sum', 'product', 'minimum'}:
        out = [f'raw :@ {call}']
        if op == 'minimum':
            assert expected['identity'].startswith('second input')
            out += ['if: raw != @cell1', '    return: 3']
            expected = expected['value']
        return out + ['got :@int (cast: (@int) raw)', f'if: got@ != {expected}', '    return: 2']
    if op in ('indexOf', 'lastIndexOf', 'compare', 'argMax', 'parse'):
        kind = 'bigint' if op == 'parse' else 'int'
        return [f'got :{kind} {call}', f'if: got != {expected}', '    return: 2']
    if op in POINTERS:
        checks = [f'raw :@ {call}', 'view :@[]char (cast: (@[]char) raw)', 'got :[]char view@']
    else:
        checks = [f'got :[]char {call}']
    return checks + [f'want :[]char {string(expected)}', 'if: length(got) != length(want)',
                     '    return: 2', 'i :int 0', 'while: i < length(want)',
                     '    if: got[i] != want[i]', '        return: 3', '    i += 1']


def program(key):
    row = CASES[key]
    op, expected = row['operation'], row['expected']
    v = PROFILES[op, 'text' if op in TEXT_PROFILE else 'default']
    api = v['api']
    lines = ['# ' + key]
    args = actuals(op, row['inputs'], lines)
    call = api + '(' + ', '.join(args) + ')'
    lines.extend(verify(call, op, expected))
    failure = expected.get('failure') if isinstance(expected, dict) else None
    names = v['implementation_contract']['declared_throws']
    if failure and failure not in names:
        raise ValueError((key, failure, names))
    if not failure:
        lines.append('return: 42')
    if names:
        lines.append('catch:')
        for name in names:
            lines += [f'    {name}:', '        return: ' + ('42' if name == failure else '4')]
    return ''.join(TEXT[g] + '\n\n' for g in closure(api.split('\\')[0])) + probe(lines)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('ids', nargs='*', help='case IDs to execute, or none to validate generation only')
    p.add_argument('--all', action='store_true')
    p.add_argument('--emit', choices=CASES)
    p.add_argument('--jobs', type=int, default=1)
    p.add_argument('--lm3', type=Path, help='standalone interpreter with number, instead of both roots')
    opts = p.parse_args()
    if opts.emit:
        print(program(opts.emit), end='')
        return
    if not opts.ids and not opts.all:
        for key in CASES:
            program(key)
            print(key)
        return
    if set(opts.ids) - CASES.keys():
        p.error('unknown case ID')
    sys.path.insert(0, str(ROOT/'dev/k3-work/astra-web/books'))
    if not opts.lm3:
        import check

    def test(key):
        source = program(key)
        if opts.lm3:
            with TemporaryDirectory() as tmp:
                path = Path(tmp)/'row.lm3'
                path.write_text(source)
                try:
                    result = sp.run([opts.lm3.resolve()], cwd=tmp, text=True, input=str(path)+'\n',
                                    capture_output=True, timeout=65)
                except sp.TimeoutExpired:
                    print(key, 'timeout', sep='\t', flush=True)
                    return False
                answer = ' '.join((result.stdout + result.stderr).split())
                print(key, result.returncode, answer, sep='\t', flush=True)
                return result.returncode == 0 and answer == '42'
        package = 'number' if 'bigint' in code(source) else ''
        results = [check.run_one(source, root, False, package) for root in (check.DIRECT, check.LETTER)]
        print(key, *results, sep='\t', flush=True)
        return results == ['42', '42']

    with ThreadPoolExecutor(max_workers=opts.jobs) as pool:
        results = list(pool.map(test, CASES if opts.all else opts.ids))
    return int(not all(results))


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Probe FxKernel declarations and ordinary LMX operations on the same two paths."""

import argparse
from collections import Counter
import os
from pathlib import Path
import re
import shlex
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / 'src'
API = re.compile(r'FxKernel(\w+)API :: \((.+)\)')
CALL = re.compile(r'FxKernel\\+(\w+)\s*\(')


def inventory():
    """Count call sites, including escaped calls in generated CODE, excluding comments."""
    sites = Counter()
    probes = {}
    for path in sorted(SRC.rglob('*.lmx')):
        for line in path.read_text(encoding='utf8').splitlines():
            if line.lstrip().startswith('#'):
                continue
            if re.match(r'^\s*FxKernel\s*:', line):
                raise ValueError(f'{path}: include the new FxKernel provider in the probes')
            sites.update(CALL.findall(line))
            decl = API.fullmatch(line)
            if decl:
                name, parameters = decl.groups()
                name = name[0].lower() + name[1:]
                if name in probes:
                    raise ValueError(f'duplicate contract {name}')
                probes[name] = api_probe(line, name, parameters)
    if not probes:
        raise ValueError('no FxKernel declarations found')
    if set(sites) != set(probes):
        raise ValueError(f'unpaired calls or declarations: {set(sites) ^ set(probes)}')
    return sites, probes


def api_probe(declaration, name, parameters):
    # Ask only whether the declared interface supplies a callable path.
    # The host never synthesizes a frame, a signature or an outcome.
    fields = [s for s in parameters.split('; ') if not s.startswith('return:')]
    args = []
    for field in fields:
        if ' :' in field and ':=' not in field:
            key, kind = field.split(' :')
            args.append((key, kind))
        else:
            kind, keys = field.removesuffix(' := 0').split(': ')
            args.extend((key, kind) for key in keys.split())
    call = f"FxKernel\\{name}({' '.join(key for key, _ in args)})"
    body = [f'return: {call} != 0'] if 'return:' in parameters else [call, 'return: 1']
    values = {'@': '@item', 'int': '0', '[]char': '"E"'}
    setup = [f'{key} :{kind} {values[kind]}' for key, kind in args]
    lines = [declaration, '', 'Probe:', '    return: int', '    run:', '        item :int 7',
             *('        ' + s for s in setup + body)]
    return '\n'.join(lines) + '\n'


def run(argv, root, data=''):
    proc = subprocess.run(argv, cwd=root, text=True, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, timeout=120)
    return proc.returncode, proc.stdout.strip()


def measure(program, tool, runner, cc):
    with tempfile.TemporaryDirectory(prefix='fx-bridge-') as tmp:
        root = Path(tmp)
        source = root / 'src' / 'probe.lm2'
        source.parent.mkdir()
        source.write_text(program, encoding='utf8')
        recipe = root / 'recipe.lm2'
        recipe.write_text('recipe:\n    program: src\n    product: "lmx.c"\n    checks:\n')
        entry = root / 'program.lm2'
        entry.write_text('Probe\\run()\n')
        out = root / 'out'
        out.mkdir()
        rc, message = run([tool, recipe, root, entry, out], root)
        if rc:
            native = f'tool {rc} {message.splitlines()[0] if message else ""}'
        else:
            rc, message = run([*cc, '-o', out / 'lmx', out / 'lmx.c',
                               os.environ.get('ATOMIC', '-latomic'), '-lm'], root)
            if rc:
                detail = re.sub(r'^.*?lmx\.c:\d+: ', '', message.splitlines()[0]) if message else ''
                native = f'cc {rc} {detail}'
            else:
                rc, message = run([out / 'lmx'], root)
                native = f'run {rc} {message}'.rstrip()
        rc, message = run([runner], root, str(source) + '\n')
        return native, f'lm3 {rc} {message}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--list', action='store_true', help='count all FxKernel calls')
    parser.add_argument('--show', action='store_true', help='print the actual LMX text')
    parser.add_argument('names', nargs='*', help='probe or contract names, default all')
    args = parser.parse_args()
    sites, programs = inventory()
    if args.list:
        for name, count in sites.most_common():
            print(name, count, sep='\t')
        print('total', sum(sites.values()), sep='\t')
        return
    expected = {name: ('tool 11 the name is not declared FxKernel',
                        'lm3 1 a call of what is not one method of the program is not interpreted yet')
                for name in programs}
    for line in (HERE / 'expected.tsv').read_text(encoding='utf8').splitlines():
        if line and not line.startswith('#'):
            name, native, lm3 = line.split('\t')
            if name in programs:
                raise ValueError(f'duplicate probe {name}')
            programs[name] = (HERE / 'probes' / (name + '.lmx')).read_text(encoding='utf8')
            expected[name] = native, lm3
    names = args.names or sorted(programs)
    for name in names:
        if name not in programs:
            parser.error(f'unknown probe {name}')
    if args.show:
        for name in names:
            print(programs[name], end='\n')
        return
    if not os.environ.get('TOOL') or not os.environ.get('RUNNER'):
        parser.error('set TOOL and RUNNER to the kernel tool and the LM3 runner')
    tool, runner = [Path(os.environ[k]).resolve(strict=True) for k in ('TOOL', 'RUNNER')]
    cc = shlex.split(os.environ.get('CC', 'tcc')) + [
        '-pthread', '-D_GNU_SOURCE', '-Wimplicit-function-declaration', '-Werror',
        '-DSLJIT_CONFIG_AUTO=1', '-DSLJIT_SINGLE_THREADED=1']
    changed = 0
    for name in names:
        result = measure(programs[name], tool, runner, cc)
        matches = result == expected[name]
        print('same' if matches else 'CHANGED', name, *result, sep='\t', flush=True)
        if not matches:
            print('expected', name, *expected[name], sep='\t')
            changed += 1
    print(f'{len(names)} probes, {changed} changed')
    return int(changed != 0)


if __name__ == '__main__':
    raise SystemExit(main())

"""Reproduce one translation from the 223 survey. Never execute a probe.

Run from the LMX repository root. The output directory must be new.
Use check_forms.sh and check_marks.sh for executable examples.
"""
import argparse
import csv
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path('docs/com.mtk.map/validation').resolve()))
import kernel_status as ks


def probe(cases):
    # One caller per method, so a rejected argument remains attributable
    # to the caller. The other methods still share the same source graph.
    code, calls = [], []
    for name, args, group in cases:
        code.append(f'{group}:\n    return: int\n    run:\n        {name}({args})\n'
                    '        return: 0\n        catch:\n            reason :[]char\n'
                    '            MapFailure:\n                return: 1\n')
        calls.append(f'        {group}\\run()\n')
    return ('\n'.join(code) + '\nMixBatch:\n    return: int\n    run:\n' +
            ''.join(calls) + '        return: 0\nMixBatch\\run()\n')


def definitions(text):
    # The registration table supplies complete paths even for truncated C names.
    actual = set(re.findall(r'/\*@ definition (\w+)', text))
    found = set()
    for ident, path in re.findall(r'\{(l_lm_program__\w+), \d+, "lm_program__([^"]+)"', text):
        bits = path.replace('\\\\', '\\').split('\\')
        if ident in actual and len(bits) == 3 and bits[0] == bits[1]:
            found.add('\\'.join(bits[1:]))
    return found


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('tool', type=Path)
    cli.add_argument('output', type=Path)
    which = cli.add_mutually_exclusive_group(required=True)
    which.add_argument('--stage', help='a stage name in the runs column or examples')
    which.add_argument('--method', help=r'exact name, e.g. MapCursorNext\next')
    args = cli.parse_args()
    with Path(__file__).with_name('methods.tsv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    files = {n: (ks.SRC / (n + '.lmx')).read_text() for n in ks.ORDER}
    graph = '\n'.join(files.values())
    methods = [(name, inputs) for text in files.values() for name, inputs in ks.methods(text)]
    if [n for n, _ in methods] != [r['method'] for r in rows]:
        cli.error('method list changed since this survey')
    cases = [(name, inputs, row['probe']) for (name, inputs), row in zip(methods, rows)
             if name == args.method or args.stage in row['runs'].split(',')]
    if args.stage == 'examples':
        graph += '\n' + ''.join(p.read_text() + '\n' for p in sorted((ks.SRC.parent/'examples').glob('*.lmx')))
        program = r'''LibraryCalls:
    return: int
    run:
        result :int MapStorageCases\run()
        result += MapTagCases\run()
        MapMessageExample\submit(0 0 0 0 "" 0)
        path :[]char "test.lmx"
        result += MapLoadExample\start(0 0 path)
        return: result
        catch:
            reason :[]char
            MapFailure:
                return: 1
LibraryCalls\run()
'''
    elif cases:
        program = probe(cases)
    else:
        cli.error('no such method or stage')
    root = args.output.resolve()
    root.mkdir(parents=True, exist_ok=False)
    (root/'examples').mkdir()
    (root/'bin').mkdir()
    (root/'examples/map.lm2').write_text(graph)
    (root/'recipe.lm2').write_text(ks.RECIPE)
    (root/'program.lm2').write_text(program)
    print(f'{len(cases)} synthetic calls, {len(files)} input files', flush=True)
    run = subprocess.run([args.tool.resolve(), root/'recipe.lm2', root, root/'program.lm2', root/'bin'],
                         cwd=root)
    if run.returncode == 0 and cases:
        found = definitions((root/'bin/lmx.c').read_text())
        missing = [name for name, _, group in cases
                   if name not in found or group + '\\run' not in found]
        if missing:
            raise SystemExit(f'no matching C definition for {missing}')
        print(f'Confirmed {len(cases)} C definitions and callers. No probes executed.')
    return run.returncode


if __name__ == '__main__':
    sys.exit(main())

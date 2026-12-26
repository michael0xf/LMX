"""Exercise one Mix body per Tool invocation. Never run the synthetic calls."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess
import tempfile

SRC = Path(__file__).resolve().parents[1] / 'src'
ORDER = ('contracts collections bytes placement storage cursor values dictionary '
         'tags scope anchors persistence_marks api io factory bunch_metadata '
         'concurrency transfer').split()
RECIPE = 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n'


def methods(text):
    # Only this draft's flat groups, one declaration per input line.
    for line in text.splitlines():
        if re.match(r'^\w+:', line):
            group = line.split(':')[0]
            args = []
        elif line == '    ---':
            args = []
        elif re.match(r'^    \w+ :', line):
            args.append('""' if ':[]char' in line else '0')
        elif re.fullmatch(r'    \w+: *', line):
            yield group + '\\' + line.strip()[:-1], ', '.join(args)


def check(tool, graph, case):
    module, name, args = case
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'examples').mkdir()
        (root / 'bin').mkdir()
        (root / 'examples/map.lm2').write_text(graph)
        (root / 'recipe.lm2').write_text(RECIPE)
        call = f'{name}({args})'
        (root / 'program.lm2').write_text(
            'Probe:\n    return: int\n    run:\n        ' + call +
            '\n        return: 0\n        catch:\n            reason :[]char\n'
            '            MapFailure:\n                return: 1\nProbe\\run()\n')
        run = subprocess.run([tool, root/'recipe.lm2', root, root/'program.lm2',
                              root/'bin'], cwd=root, capture_output=True,
                             text=True, errors='replace', timeout=120)
        log = (run.stderr + run.stdout).splitlines()
        if run.returncode == 0:
            prefix = '/*@ definition l_lm_program__' + name.split('\\')[0][:18]
            result = 'C' if prefix in (root/'bin/lmx.c').read_text() else 'check C'
        else:
            # The walk may fall back to the whole graph before reporting
            # the actual method and source of the refusal.
            while len(log) > 2 and log[0].strip() == 'every method is walked, for:':
                log = log[2:]
            result = ' '.join([str(run.returncode), *log[:2]])
        return '\t'.join([module, name, result])


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('tool', type=Path)
    cli.add_argument('--jobs', type=int, default=1)
    cli.add_argument('--without-io', action='store_true')
    cli.add_argument('--match', default='')
    options = cli.parse_args()
    sources = {n: (SRC / (n+'.lmx')).read_text() for n in ORDER}
    assert set(SRC.glob('*.lmx')) == {SRC/(n+'.lmx') for n in ORDER}
    if options.without_io:
        del sources['io']
    graph = '\n'.join(sources.values())
    cases = [(n, method, args) for n, text in sources.items()
             for method, args in methods(text) if re.search(options.match, method)]
    tool = options.tool.resolve()
    with ThreadPoolExecutor(options.jobs) as pool:
        for row in pool.map(lambda case: check(tool, graph, case), cases):
            print(row, flush=True)


if __name__ == '__main__':
    main()

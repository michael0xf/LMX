"""Run individual book examples from the repository root. No changes to the corpus."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
import os
import re
import shlex
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

TOOL = Path(os.environ['TOOL']).resolve()
CC = os.environ.get('CC', 'tcc')
flags, libs = sp.check_output(
    ['sh', '-ec', '. tools/lmx_dev/target_row.sh; lmx_target "$1" "${ATOMIC:-}"; '
     'printf "%s\\n%s\\n" "$CFLAGS" "$LIBS"', 'sh', str(TOOL)+'.build'], text=True).splitlines()
RECIPE = 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n'
DIRECT = 'Probe\\run()\n'
# No ordinary call from the second root to Probe. The on-demand
# interpreter receives this method as a message to the same Thread.
LETTER = r"""BookDriver:
    turns :int 0
    result :int 126
    receive:
        value :int
        put:
            BookDriver\result := value
    ---
    return: int
    start:
        BookDriver\turns += 1
        if: BookDriver\turns = 1
            me :@ Thread.ref_lmx\current()
            post:
                ask:
                    me\Probe\run()
                answer:
                    BookDriver\receive\put
        if: BookDriver\turns < 20 && BookDriver\result = 126
            sys.endturn()
        return: BookDriver\result
BookDriver\start()
"""


def run_one(source, root, negative):
    with TemporaryDirectory() as dirname:
        folder = Path(dirname)
        (folder / 'examples').mkdir()
        (folder / 'bin').mkdir()
        (folder / 'examples/probe.lm2').write_text(source)
        recipe = RECIPE
        # Like prepare_case.sh, internal Thread tests use kernel names.
        if root == DIRECT and 'import: @layout' in source and 'Thread\\arena_graph_limit' in source:
            recipe = RECIPE.replace('program: examples', 'packages: examples')
            root = 'Probe.run()\n'
        (folder / 'program.lm2').write_text(root)
        (folder / 'recipe.lm2').write_text(recipe)
        steps = [
            ('Tool', [TOOL, folder/'recipe.lm2', folder, folder/'program.lm2', folder/'bin']),
            ('TinyCC', [CC, *shlex.split(flags), '-o', 'bin/lmx', 'bin/lmx.c', *shlex.split(libs)]),
            ('LMX', ['./bin/lmx'])]
        for stage, cmd in steps:
            if negative and stage == 'LMX' and root != LETTER:
                return 'собран без запуска'
            try:
                p = sp.run(cmd, cwd=folder, stdout=sp.PIPE, stderr=sp.STDOUT,
                           stdin=sp.DEVNULL, timeout=65)
            except sp.TimeoutExpired:
                return stage+' timeout'
            lines = p.stdout.decode(errors='replace').replace(str(folder)+'/', '').splitlines()
            lines = [line.strip() for line in lines if line.strip()
                     and not line.startswith(('tool: text:', 'tool: exit'))]
            info = re.sub(r'\s+', ' ', ' '.join(lines))[:210].strip()
            if p.returncode < 0:
                return f'{stage} signal {-p.returncode}'
            if stage == 'LMX':
                if root == LETTER and p.returncode == 126:
                    return ('нет ответа '+info).strip()
                return str(p.returncode) if not info else f'{p.returncode} {info}'
            if p.returncode:
                return f'{stage} {p.returncode} {info}'.strip()


def measure(job):
    source, expected = job
    negative = expected.startswith('отказ ')
    return run_one(source, DIRECT, negative), run_one(source, LETTER, negative)


def main():
    here = Path(__file__).resolve().parent
    with (here/'STATEMENTS.tsv').open() as fh:
        rows = list(csv.DictReader(fh, delimiter='\t'))
    wanted = set(sys.argv[1:])
    files = [r['program'] for r in rows if r['program'] != '-' and
             (not wanted or r['program'].split('/')[0] in wanted or r['program'] in wanted)]
    if not files:
        raise SystemExit('No examples selected')
    expectations = {row['program']: row['expected'] for row in rows}
    with ThreadPoolExecutor(int(os.environ.get('JOBS', '2'))) as pool:
        for name, answers in zip(files, pool.map(measure, (((here/f).read_text(), expectations[f]) for f in files))):
            print(name, *answers, sep='\t', flush=True)


if __name__ == '__main__':
    main()

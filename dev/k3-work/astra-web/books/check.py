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


# Both neighbours use the same build. Avoid matching ** in comments,
# string literals or the distinct matrix operator [**].
PACKAGES = {f'{pair}{suffix}.lm2': 'number'
            for pair in ('s0569/01', 's0569/02', 's2433/01', 'm6394/01')
            for suffix in 'ab'}


def prepare_packages(folder, packages):
    # the preparation program of this check is built by the tool under check (prepare_program.sh, LMX_PREPARE_TOOL), not by the shared tool (26 December)
    env = dict(os.environ, LMX_CASE_WAY='short', LMX_CASE_PACKAGES=packages, LMX_PREPARE_TOOL=str(TOOL))
    env.setdefault('LMX_LIBRARIES', str(Path('third_party/lmx_c99_compact/vendor').resolve()))
    # prepare_case.sh copies the package modules and resolves their C rows.
    return sp.check_output([
        'sh', '-ec', r"""
        sh tools/lmx_dev/prepare_case.sh lmx-dev/kernel-3 "$1/src" "$1/examples/probe.lm2" 'Probe\run'
        . tools/lmx_dev/target_row.sh
        lmx_target "$2" "${ATOMIC:-}"
        . tools/lmx_dev/packages.sh
        packages_apply "$1/src.packages"
        printf '%s\n%s\n%s\n' "$CFLAGS" "$LMX_CSOURCES" "$LIBS"
        """, 'sh', folder, str(TOOL)+'.build'], env=env, text=True).splitlines()


def run_one(source, root, negative, packages=''):
    with TemporaryDirectory() as dirname:
        folder = Path(dirname)
        (folder / 'examples').mkdir()
        (folder / 'bin').mkdir()
        (folder / 'examples/probe.lm2').write_text(source)
        recipe = RECIPE
        # Like prepare_case.sh, internal Thread tests use kernel names.
        if root == DIRECT and 'import: @layout' in source:
            recipe = RECIPE.replace('program: examples', 'packages: examples')
            root = 'Probe.run()\n'
        if packages:
            cflags, sources, ldflags = prepare_packages(folder, packages)
            src = folder/'src'
        else:
            cflags, sources, ldflags = flags, '', libs
            src = folder
            (src / 'recipe.lm2').write_text(recipe)
        (src / 'program.lm2').write_text(root)
        steps = [
            ('Tool', [TOOL, src/'recipe.lm2', src, src/'program.lm2', folder/'bin']),
            ('TinyCC', [CC, *shlex.split(cflags), '-o', 'bin/lmx', 'bin/lmx.c', *shlex.split(sources), *shlex.split(ldflags)]),
            ('LMX', ['./bin/lmx'])]
        notes = []
        for stage, cmd in steps:
            if negative and stage == 'LMX' and root != LETTER:
                return 'собран без запуска' + ''.join(notes)
            try:
                p = sp.run(cmd, cwd=folder, stdout=sp.PIPE, stderr=sp.STDOUT,
                           stdin=sp.DEVNULL, timeout=65)
            except sp.TimeoutExpired:
                return stage+' timeout' + ''.join(notes)
            lines = p.stdout.decode(errors='replace').replace(str(folder)+'/', '').splitlines()
            lines = [line.strip() for line in lines if line.strip()
                     and not line.startswith(('tool: text:', 'tool: exit'))]
            info = re.sub(r'\s+', ' ', ' '.join(lines))[:210].strip()
            if p.returncode < 0:
                return f'{stage} signal {-p.returncode} {info}'.strip() + ''.join(notes)
            if stage == 'LMX':
                if root == LETTER and p.returncode == 126:
                    return ('нет ответа '+info).strip() + ''.join(notes)
                value = str(p.returncode) if not info else f'{p.returncode} {info}'
                return value + ''.join(notes)
            if p.returncode:
                return f'{stage} {p.returncode} {info}'.strip() + ''.join(notes)
            if stage == 'Tool' and info:
                notes.append(' · Tool ' + info)


def measure(job):
    source, expected, name = job
    packages = PACKAGES.get(name, '')
    negative = expected.startswith('отказ ')
    return run_one(source, DIRECT, negative, packages), run_one(source, LETTER, negative, packages)


def main():
    # A failed native probe must leave no core dump on the test host.
    if sys.platform == 'linux':
        import resource
        _, hard = resource.getrlimit(resource.RLIMIT_CORE)
        resource.setrlimit(resource.RLIMIT_CORE, (0, hard))
    here = Path(__file__).resolve().parent
    wanted = set(sys.argv[1:])
    table = 'OPERATORS-218.tsv' if '--operators' in wanted else 'STATEMENTS.tsv'
    wanted.discard('--operators')
    with (here/table).open() as fh:
        rows = list(csv.DictReader(fh, delimiter='\t'))
    files = [r['program'] for r in rows if r['program'] != '-' and
             (not wanted or r['program'].split('/')[0] in wanted or r['program'] in wanted)]
    if not files:
        raise SystemExit('No examples selected')
    expectations = {row['program']: row['expected'] for row in rows}
    with ThreadPoolExecutor(int(os.environ.get('JOBS', '2'))) as pool:
        jobs = (((here/f).read_text(), expectations[f], f) for f in files)
        for name, answers in zip(files, pool.map(measure, jobs)):
            print(name, *answers, sep='\t', flush=True)


if __name__ == '__main__':
    main()

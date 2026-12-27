#!/usr/bin/env python3
# run_pkg.py (mac-haiku, 27 December 2026): the four bigint field rows with the package number (the acceptance tables' fifth column,
# packages: number), on kernel 227b, both roads. Road A: run_case_pkg.py, the translator with LMX_CASE_PACKAGES=number and the
# libraries of the repository. Road B: the twin through the LM3 runner built with the package (lm3-runner-227n).
#   python3 -B dev/k3-work/mac-haiku/step-by-name-227/run_pkg.py KERNEL TOOL RUNNER > ROWS-pkg.tsv
import os
import pathlib
import re
import shutil
import subprocess
import sys

KERNEL, TOOL, RUNNER = (pathlib.Path(p).resolve() for p in sys.argv[1:4])
ROOT = pathlib.Path('.').resolve()
HERE = ROOT / 'dev' / 'k3-work' / 'mac-haiku' / 'step-by-name-227'
OUT = ROOT / 'build' / 'mac-haiku' / 'step-by-name-227-pkg'
EXP = {}
for line in (HERE / 'EXPECTED.tsv').read_text(encoding='utf-8').split('\n')[1:]:
    if line:
        name, value = line.split('\t')
        EXP[name] = int(value) if re.fullmatch(r'-?\d+', value) else value
ENTRY = 'Probe\\run'
PKG_ENV = {'LMX_CASE_PACKAGES': 'number', 'LMX_PACKAGES': str(ROOT / 'lmx-dev' / 'libraries'),
           'LMX_LIBRARIES': str(ROOT / 'third_party' / 'lmx_c99_compact' / 'vendor')}


def clean(text):
    return text.replace('\t', ' ').replace('\n', ' ')[:300]


def road_a(name):
    folder = OUT / 'A' / name
    folder.mkdir(parents=True, exist_ok=True)
    run = subprocess.run(
        [sys.executable, '-B', 'dev/k3-work/mac-haiku/step-by-name-227/run_case_pkg.py', str(KERNEL), str(TOOL),
         str(HERE / 'programs' / f'{name}.lm2'), ENTRY, str(folder)],
        cwd=ROOT, env={**os.environ, **PKG_ENV}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=1800)
    text = run.stdout
    tool = re.search(r'^tool: (\d+) (.*)$', text, re.M)
    if tool and tool.group(1) != '0':
        return 'refusal', clean(tool.group(2))
    code = re.search(r'^program exit: (-?\d+)', text, re.M)
    if not code:
        return 'error', clean(text.strip().splitlines()[-1]) if text.strip() else 'no output'
    out = folder / 'program.out'
    printed = out.read_text(encoding='utf-8', errors='replace') if out.exists() else ''
    if printed.strip():
        return 'stop', clean(printed.strip().splitlines()[0])
    value = int(code.group(1))
    return ('crash', str(value)) if value < 0 else ('answer', str(value))


def road_b(name):
    folder = OUT / 'B' / name
    folder.mkdir(parents=True, exist_ok=True)
    script = HERE / 'twins' / f'{name}.lm3'
    run = subprocess.run([str(RUNNER)], cwd=folder, input=f'{script}\n', stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True, timeout=600)
    lines = [l.strip() for l in run.stdout.splitlines() if l.strip()]
    if not lines:
        return 'crash', f'no output, exit {run.returncode}'
    if re.fullmatch(r'-?\d+', lines[0]):
        return 'answer', lines[0]
    return 'words', clean(lines[0])


def verdict(exp, kind, value):
    if kind == 'answer':
        return 'ok' if isinstance(exp, int) and int(value) == exp else 'WRONG'
    if kind in ('stop', 'words', 'refusal'):
        if exp == 'stop':
            return 'ok' if kind == 'stop' else 'refusal'
        if exp == 'refusal':
            return 'ok' if kind in ('refusal', 'words') else 'stop'
        return kind
    if kind == 'crash':
        return 'CRASH'
    return kind


names = [n for n in sorted(EXP) if n.endswith('_pkg')]
print('\t'.join(['program', 'expected', 'translator kind', 'translator value', 'interpreter kind',
                 'interpreter value', 'verdict translator', 'verdict interpreter']))
for name in names:
    ak, av = road_a(name)
    bk, bv = road_b(name)
    print('\t'.join([name, str(EXP[name]), ak, av, bk, bv, verdict(EXP[name], ak, av), verdict(EXP[name], bk, bv)]),
          flush=True)
    shutil.rmtree(OUT / 'A' / name, ignore_errors=True)
    shutil.rmtree(OUT / 'B' / name, ignore_errors=True)

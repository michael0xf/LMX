#!/usr/bin/env python3
# run_elements.py (mac-haiku, 27 December 2026): the element matrix on the released kernel 225, both roads.
# Road A, the translator (run_case_full.py): a refusal is the tool's words; a program that prints words is a stop; otherwise
# its exit code is the answer, and a negative exit code (a signal) is a crash. Road B, the interpreter: the twin through the LM3
# runner; its first line is the answer, or the words. Expectations: EXPECTED.tsv.
#   python3 -B dev/k3-work/mac-haiku/array-element-228/run_elements.py KERNEL TOOL RUNNER > ROWS.tsv
import pathlib
import re
import subprocess
import sys

KERNEL, TOOL, RUNNER = (pathlib.Path(p).resolve() for p in sys.argv[1:4])
HERE = pathlib.Path('dev/k3-work/mac-haiku/array-element-228').resolve()
OUT = pathlib.Path('build/mac-haiku/array-element-228').resolve()
EXP = {}
for line in (HERE / 'EXPECTED.tsv').read_text(encoding='utf-8').split('\n')[1:]:
    if line:
        name, value = line.split('\t')
        EXP[name] = int(value) if re.fullmatch(r'-?\d+', value) else value
ENTRY = 'Probe\\run'


def clean(text):
    return text.replace('\t', ' ').replace('\n', ' ')[:300]


def road_a(name):
    folder = OUT / 'A' / name
    folder.mkdir(parents=True, exist_ok=True)
    run = subprocess.run(
        [sys.executable, '-B', 'dev/k3-work/mac-haiku/block-l2/run_case_full.py', str(KERNEL), str(TOOL),
         str(HERE / 'programs' / f'{name}.lm2'), ENTRY, str(folder)],
        cwd=pathlib.Path('.').resolve(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=1800)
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
            return 'ok' if kind in ('stop', 'words') else 'refusal'
        if exp == 'refusal':
            return 'ok' if kind in ('refusal', 'words') else 'stop'
        return kind
    if kind == 'crash':
        return 'CRASH'
    return kind


print('\t'.join(['program', 'expected', 'translator kind', 'translator value', 'interpreter kind',
                 'interpreter value', 'verdict translator', 'verdict interpreter']))
names = sys.argv[4].split(',') if len(sys.argv) > 4 else sorted(EXP)
for name in names:
    ak, av = road_a(name)
    bk, bv = road_b(name)
    print('\t'.join([name, str(EXP[name]), ak, av, bk, bv, verdict(EXP[name], ak, av), verdict(EXP[name], bk, bv)]),
          flush=True)

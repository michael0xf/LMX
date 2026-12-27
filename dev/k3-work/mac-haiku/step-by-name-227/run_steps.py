#!/usr/bin/env python3
# run_steps.py (mac-haiku, 27 December 2026): the step-by-name matrix on kernel 227b, both roads.
# Road A, the translator (run_case_full.py): a refusal is the tool's words; a program that prints words is a stop; otherwise
# its exit code is the answer; a negative exit code (a signal) is a crash. Road B, the interpreter: the twin through the LM3
# runner built from the parts of 227b; its first line is the answer, or the words. Expectations: EXPECTED.tsv.
#   python3 -B dev/k3-work/mac-haiku/step-by-name-227/run_steps.py KERNEL TOOL RUNNER [NAMES] > ROWS.tsv
import pathlib
import re
import shutil
import subprocess
import sys

KERNEL, TOOL, RUNNER = (pathlib.Path(p).resolve() for p in sys.argv[1:4])
if not str(KERNEL).startswith(str(pathlib.Path('build/mac-haiku').resolve())):
    sys.exit('run_steps.py: the kernel copy must be under build/mac-haiku (its tests folder is cleaned before each case)')
HERE = pathlib.Path('dev/k3-work/mac-haiku/step-by-name-227').resolve()
OUT = pathlib.Path('build/mac-haiku/step-by-name-227').resolve()
EXP = {}
for line in (HERE / 'EXPECTED.tsv').read_text(encoding='utf-8').split('\n')[1:]:
    if line:
        name, value = line.split('\t')
        EXP[name] = int(value) if re.fullmatch(r'-?\d+', value) else value
ENTRY = 'Probe\\run'


def clean(text):
    return text.replace('\t', ' ').replace('\n', ' ')[:300]


import os
TESTS = KERNEL / 'tests'
# the files of the kernel's tests folder in the commit: the released 226 by default; LMX_TESTS_COMMIT names another commit (for 227)
TESTS_COMMIT = os.environ.get('LMX_TESTS_COMMIT', 'd52cb02c7')
KEEP = {os.path.basename(p) for p in subprocess.run(
    ['git', 'ls-tree', '--name-only', TESTS_COMMIT, 'lmx-dev/kernel-3/tests/'], cwd=pathlib.Path('.').resolve(),
    stdout=subprocess.PIPE, text=True, check=True).stdout.split('\n') if p}


def clean_tests():
    # before each case, the kernel copy's tests keep only the files of the commit (mac-opus, 27 December 2026)
    removed = 0
    for f in TESTS.iterdir():
        if f.is_file() and f.name not in KEEP:
            f.unlink()
            removed += 1
    print(f'tests: {removed} files not in {TESTS_COMMIT} removed', file=sys.stderr)


def cap(name):
    return name[0].upper() + name[1:]


def entry_name(text):
    return next((line[5:].strip() for line in text.split('\n') if line.startswith('end: ')), None)


def renamed_text(text, entry, name):
    # the main Structure is named by the file name, not Probe: the entry of the program is renamed to the capitalized file name
    if entry is None or entry == cap(name):
        return text
    return re.sub(r'\b' + re.escape(entry) + r'\b', cap(name), text)


def road_a(name):
    folder = OUT / 'A' / name
    folder.mkdir(parents=True, exist_ok=True)
    clean_tests()
    program = (HERE / 'programs' / f'{name}.lm2').read_text(encoding='utf-8')
    entry = entry_name(program)
    source = OUT / 'src' / name / f'{name}.lm2'
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text(renamed_text(program, entry, name), encoding='utf-8', newline='\n')
    run = subprocess.run(
        [sys.executable, '-B', 'dev/k3-work/mac-haiku/block-l2/run_case_full.py', str(KERNEL), str(TOOL),
         str(source), (cap(name) if entry else 'Probe') + '\\run', str(folder)],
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
    program = (HERE / 'programs' / f'{name}.lm2').read_text(encoding='utf-8')
    script = OUT / 'src' / name / f'{name}.lm3'
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(renamed_text((HERE / 'twins' / f'{name}.lm3').read_text(encoding='utf-8'), entry_name(program), name),
                      encoding='utf-8', newline='\n')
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


names = sys.argv[4].split(',') if len(sys.argv) > 4 else sorted(EXP)
print('\t'.join(['program', 'expected', 'translator kind', 'translator value', 'interpreter kind',
                 'interpreter value', 'verdict translator', 'verdict interpreter']))
for name in names:
    ak, av = road_a(name)
    bk, bv = road_b(name)
    print('\t'.join([name, str(EXP[name]), ak, av, bk, bv, verdict(EXP[name], ak, av), verdict(EXP[name], bk, bv)]),
          flush=True)
    shutil.rmtree(OUT / 'A' / name, ignore_errors=True)
    shutil.rmtree(OUT / 'B' / name, ignore_errors=True)

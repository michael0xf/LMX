#!/usr/bin/env python3
# run_store.py (mac-haiku, 27 December 2026): the write-by-name matrix on one kernel and one tool, both roads.
# Road A, the translator (block-l2/run_case_full.py): a refusal is the tool's words; a program that prints words is a stop; otherwise
# its exit code is the answer (8 bits: a value above 255 comes back mod 256); a negative exit code is a crash; a clang failure is an
# error, named by its first compiler line.
# Road B, the interpreter: the twin through the LM3 runner; its first line is the answer, or the words.
# Verdicts: the expected number is ok; words where a number is expected is "no answer (words)"; a number where the program must stop
# or refuse is WRONG (silent); "record" rows keep the raw answer for judgement.
#   python3 -B dev/k3-work/mac-haiku/store-by-name-227/run_store.py KERNEL TOOL RUNNER [NAMES] > ROWS.tsv
# MT_FOLDER=<folder> runs the programs and expectations of another matrix folder (for example graph-field-227); the default is
# store-by-name-227. Its scratch outputs go to build/mac-haiku/<folder name>/.
import os
import pathlib
import re
import shutil
import subprocess
import sys

KERNEL, TOOL, RUNNER = (pathlib.Path(p).resolve() for p in sys.argv[1:4])
REPO = pathlib.Path('.').resolve()
HERE = (REPO / os.environ.get('MT_FOLDER', 'dev/k3-work/mac-haiku/store-by-name-227')).resolve()
OUT = REPO / 'build/mac-haiku' / HERE.name
if not str(KERNEL).startswith(str(REPO / 'build' / 'mac-haiku')):
    sys.exit('run_store.py: the kernel copy must be under build/mac-haiku (its tests folder is cleaned before each case)')
EXP = {}
for line in (HERE / 'EXPECTED.tsv').read_text(encoding='utf-8').split('\n')[1:]:
    if line:
        name, value = line.split('\t')
        EXP[name] = int(value) if re.fullmatch(r'-?\d+', value) else value


def clean(text):
    return text.replace('\t', ' ').replace('\n', ' ')[:300]


TESTS = KERNEL / 'tests'
# the files of the kernel's tests folder in the commit: the released 226 by default; LMX_TESTS_COMMIT names another commit (for 227)
TESTS_COMMIT = os.environ.get('LMX_TESTS_COMMIT', 'd52cb02c7')
KEEP = {os.path.basename(p) for p in subprocess.run(
    ['git', 'ls-tree', '--name-only', TESTS_COMMIT, 'lmx-dev/kernel-3/tests/'], cwd=REPO, stdout=subprocess.PIPE,
    text=True, check=True).stdout.split('\n') if p}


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
         str(source), ('-' if name in ROOT_CODE else (cap(name) if entry else 'Probe') + '\\run'), str(folder)],
        cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=1800)
    text = run.stdout
    tool = re.search(r'^tool: (\d+) (.*)$', text, re.M)
    if tool and tool.group(1) != '0':
        return 'refusal', clean(tool.group(2))
    code = re.search(r'^program exit: (-?\d+)', text, re.M)
    if not code:
        err = re.search(r'^lmx\.c:\d+:\d+: error: (.*)$', text, re.M)
        if err:
            return 'error', clean(err.group(1))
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


def verdict(exp, kind, value, road):
    if kind == 'not run':
        return 'not run'
    if exp == 'refusal/record':
        exp = 'refusal' if road == 'T' else 'record'
    if exp == 'record':
        return 'record'
    if kind == 'crash':
        return 'CRASH'
    if kind == 'error':
        return 'C не собрался' if road == 'T' else 'error'
    if isinstance(exp, int):
        if kind != 'answer':
            return 'no answer (words)'
        got = int(value)
        if got == exp:
            return 'ok'
        if road == 'T' and exp > 255 and got == exp % 256:
            return 'ok (exit code mod 256)'
        return 'WRONG'
    # the expectation is 'stop' or 'refusal': a number here is a silent answer where the program must not give one
    if kind == 'answer':
        return 'WRONG (silent)'
    return 'ok'


names = sys.argv[4].split(',') if len(sys.argv) > 4 else sorted(EXP)
print('\t'.join(['program', 'expected', 'translator kind', 'translator value', 'interpreter kind',
                 'interpreter value', 'verdict translator', 'verdict interpreter']))
SKIP_A = {n for n in os.environ.get('MT_SKIP_COMPILED', '').split(',') if n}
# MT_ROOT_CODE: the names whose file is root code (no structure): the entry is '-' (prepare_case.sh takes the file as the program)
ROOT_CODE = {n for n in os.environ.get('MT_ROOT_CODE', '').split(',') if n}
for name in names:
    if name in SKIP_A:
        ak, av = 'not run', 'compiled road not run: out of range by the book, LMX_semantics.en.md:3574'
    else:
        ak, av = road_a(name)
    if os.environ.get('MT_NO_INTERP'):
        bk, bv = 'not run', 'no interpreter runner built for this kernel here'
    else:
        bk, bv = road_b(name)
    print('\t'.join([name, str(EXP[name]), ak, av, bk, bv, verdict(EXP[name], ak, av, 'T'),
                     verdict(EXP[name], bk, bv, 'I')]), flush=True)
    shutil.rmtree(OUT / 'A' / name, ignore_errors=True)
    shutil.rmtree(OUT / 'B' / name, ignore_errors=True)

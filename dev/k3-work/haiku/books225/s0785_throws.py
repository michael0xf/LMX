r"""s0785 throws rows with a new root that catches the throws name (haiku books checker, 27 December 2026).

Each row of the s0785 family in STATEMENTS.tsv gets the two calls that check.measure() makes, with the
second root replaced: the new root catches, in the root, the handler name that the row's Probe\run
throws line names. The negative flag comes from the expected cell, as in measure(). When a negative
call stops before the run stage ("собран без запуска"), one supplementary call with negative False runs
the program; it has its own column. Nothing is judged here. The raw answers go to /tmp/k3-s0785/result.tsv
in WSL and to stdout.

Run it only through the room, from Windows:
  wsl.exe -- bash -c 'ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh python3 -B <this file>'
"""
import csv
import importlib.util
import os
import re
import resource
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
BOOKS = REPO / 'dev' / 'k3-work' / 'astra-web' / 'books'
TOOL_PATH = '/tmp/k3-haiku-225-tool/lmx'
ATOMIC_PATH = '/usr/lib/x86_64-linux-gnu/libatomic.so.1'
TCC = '/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc'
TCC_LIB = '/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc'
WORK = Path('/tmp/k3-s0785')
OUT = WORK / 'result.tsv'
FALLBACK = 'ReceiverIndex'
NO_RUN = 'собран без запуска'
NEW_ROOT = r'''r :int 0
r := Probe\run()
catch:
    NAME:
        r := 126
return: r
'''
IDENT = re.compile(r'[A-Za-z_]\w*\Z')
HEADER = ['program', 'expected', 'handler_source', 'handler',
          'original', 'original_negative_false', 'new', 'new_negative_false']


def write_shim():
    shims = WORK / 'shims'
    shims.mkdir(parents=True, exist_ok=True)
    cc = shims / 'cc'
    cc.write_text('#!/bin/sh\nexec ' + TCC + ' -B' + TCC_LIB + ' "$@"\n')
    cc.chmod(0o755)
    return str(cc)


def load_check():
    if not os.path.exists(TOOL_PATH):
        sys.exit('TOOL missing: ' + TOOL_PATH)
    if not (REPO / 'tools' / 'lmx_dev' / 'target_row.sh').exists() or not (BOOKS / 'check.py').exists():
        sys.exit('repository layout not found under ' + str(REPO))
    os.environ['TOOL'] = TOOL_PATH
    os.environ['ATOMIC'] = ATOMIC_PATH
    os.environ['CC'] = write_shim()
    # check.py runs '. tools/lmx_dev/target_row.sh' from the working directory while it is imported,
    # so the working directory is the repository root; check.py itself is loaded from the books folder.
    os.chdir(REPO)
    spec = importlib.util.spec_from_file_location('books_check', BOOKS / 'check.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def handler_of(source):
    lines = [line.strip() for line in source.splitlines()]
    if 'Probe:' not in lines:
        return None, 'no Probe: header'
    for line in lines[lines.index('Probe:') + 1:]:
        if line.startswith('throws:'):
            items = line[len('throws:'):].split()
            if items and IDENT.match(items[-1]):
                return items[-1], 'throws line'
            return None, 'throws line names no exception'
    return None, 'no throws line under Probe:'


def run_pair(chk, source, root, negative):
    answer = chk.run_one(source, root, negative, '')
    extra = ''
    if negative and answer.startswith(NO_RUN):
        extra = chk.run_one(source, root, False, '')
    return answer, extra


def measure(chk, item):
    program, expected = item
    try:
        source = (BOOKS / program).read_text(encoding='utf-8')
        negative = expected.startswith('отказ ')
        name, source_of_name = handler_of(source)
        if name is None:
            name, source_of_name = FALLBACK, 'fallback ' + FALLBACK + ' (' + source_of_name + ')'
        root = NEW_ROOT.replace('NAME', name)
        original, original_extra = run_pair(chk, source, chk.DIRECT, negative)
        new, new_extra = run_pair(chk, source, root, negative)
        return [program, expected, source_of_name, name, original, original_extra, new, new_extra]
    except Exception as exc:  # the table stays whole; the row says what broke
        return [program, expected, 'harness crash', '', repr(exc), '', '', '']


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    hard = resource.getrlimit(resource.RLIMIT_CORE)[1]
    resource.setrlimit(resource.RLIMIT_CORE, (0, hard))  # a failed native probe leaves no core dump
    with (BOOKS / 'STATEMENTS.tsv').open(encoding='utf-8') as fh:
        rows = list(csv.DictReader(fh, delimiter='\t'))
    items = [(r.get('program') or '', r.get('expected') or '') for r in rows
             if (r.get('program') or '').startswith('s0785/')]
    print('rows', len(items), flush=True)
    chk = load_check()
    with ThreadPoolExecutor(int(os.environ.get('JOBS', '2'))) as pool:
        results = list(pool.map(lambda item: measure(chk, item), items))
    lines = ['\t'.join(HEADER)]
    lines += ['\t'.join(' '.join(str(cell).split()) for cell in row) for row in results]
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('\n'.join(lines), flush=True)
    print('wrote', OUT, flush=True)


if __name__ == '__main__':
    main()

"""Run Linux acceptance cases serially, keeping translation and native checks separate."""
from collections import Counter
import csv
import fcntl
import hashlib
import os
from pathlib import Path
import re
import resource
import shutil
import signal
import subprocess
import sys
import tempfile
import time

import cases
import quiet
from continue_layouts import announce, read, save

THREADS = """two_threads post_made_inside parser_service executor_mail turn_lent
exchange_loop post_main_fails post_open_wait post_timeout watchdog_deferred
sys_thread sys_thread_two running service_text deadline_expiry watchdog_past""".split()

COMMON = ['-O0', '-g1', '-fno-omit-frame-pointer', '-fno-pie', '-no-pie']
GCC = COMMON + ['--param=ggc-min-expand=8', '--param=ggc-min-heapsize=8192']
FLAGS = {
    'address': GCC + ['-fsanitize=address,undefined'],
    'memory': COMMON + ['-fsanitize=memory', '-fsanitize-memory-track-origins=1'],
    'thread': GCC + ['-fsanitize=thread'],
}
# Track byte origins only when replaying a case. At -O0 this can take longer
# than the entire nightly slot even for the self-translation alone.
MSAN_TOOL = ['-O1', *COMMON[1:], '-fsanitize=memory']
OPTIONS = dict(ASAN_OPTIONS='detect_leaks=0:quarantine_size_mb=8:thread_local_quarantine_size_kb=128:malloc_context_size=5',
               UBSAN_OPTIONS='print_stacktrace=1',
               MSAN_OPTIONS='halt_on_error=1:exit_code=86:print_stacktrace=1',
               TSAN_OPTIONS='halt_on_error=0:exitcode=87:history_size=2')
DIAGNOSTIC = re.compile(rb'(?:Address|Leak|Memory|Thread|UndefinedBehavior)Sanitizer|runtime error:|Sanitizer CHECK failed')
SEED = ('lmx.c', 'lmx.lmx', 'lmx.build')


def choose(mode, table, root):
    if mode == 'thread':
        by_name = {c.name: c for c in table}
        # Also rotate through translated programs that explicitly create Threads.
        rows = [by_name[n] for n in THREADS]
        for c in table:
            if c.name in THREADS or c.expected.startswith(('refused:', 'cc:')):
                continue
            text = (root/'lmx-dev/kernel-3/tests'/c.file).read_text()
            if any(re.search(r'sys\.thread\(|\\launch\(', line.split('#', 1)[0])
                   for line in text.splitlines()):
                rows.append(c)
        return rows
    if mode == 'memory':
        # Keep the sample used in the 221 alignment test, even when table order changes.
        source = Path(__file__).resolve().parents[1]/'machines/alignment.tsv'
        by_name = {c.name: c for c in table}
        with source.open() as f:
            sample = [by_name[row['case']] for row in csv.DictReader(f, delimiter='\t')]
        if len({c.name for c in sample}) != 100:
            raise ValueError('need 100 distinct alignment cases')
        used = {c.name for c in sample}
        return sample + [c for c in table if c.name.startswith('interpreter_') and c.name not in used]
    return table


def build_tool(a):
    if a.mode == 'thread':
        return a.tool
    target = a.out/'translator'
    binary = target/'lmx'
    target.mkdir(exist_ok=True)
    if binary.exists() and (target/'sha256').is_file():
        if cases.sha(binary) != (target/'sha256').read_text().strip():
            raise ValueError('translator changed')
        return binary
    for name in SEED:
        shutil.copyfile(a.tool.parent/name, target/name)
    with tempfile.TemporaryDirectory(dir=a.out) as t:
        d = Path(t)
        (d/'s.packages').touch()
        for name in SEED:
            (d/name).symlink_to(target/name)
        result = cases.compile_c(a, d, d, a.tool_flags, a.cc)
        (target/'build.log').write_bytes(result.stdout + result.stderr)
        if result.returncode:
            raise RuntimeError('translator build failed, see '+str(target/'build.log'))
        (d/'lmx').replace(binary)
    (target/'sha256').write_text(cases.sha(binary)+'\n')
    return binary


def record(a, report, phase, r):
    data = r.stdout + r.stderr
    messages = [s[:320].decode(errors='replace') for s in data.splitlines() if DIAGNOSTIC.search(s)]
    code = r.returncode
    report['phases'][phase] = {'exit': code, 'diagnostics': messages[:10]}
    if messages or code != 0:
        log = a.out/'logs'/(report['case']+'.'+phase+'.log')
        if log.exists():
            log.replace(a.out/'previous'/f'{log.name}-{time.time_ns()}')
        log.write_bytes(data)
    if messages:
        report['diagnostics'].append(phase)
    return code


def translate_self(a, d, row):
    # The published seed is ordered by the component recipe, like build_from_seed.sh.
    src = a.root/'src'
    cmd = [a.translator, src/'tool/recipe.lm2', src/'kernel', src/'tool/tool-program.lm2', d]
    result = cases.run(cmd, d, cases.env(a.root), 600)
    if record(a, row, 'self', result):
        return 'SELF'
    row['products'] = {k: cases.sha(d/k) for k in SEED}
    return 'PASS' if row['products'] == a.seed else 'BYTES'


def accepted_rejection(c, r):
    # Neither a missing header nor a compiler crash tests the stated requirement.
    if r.returncode != 1:
        return False
    if c.name == 'implicit_declaration':
        return b'lmx_undeclared_probe' in r.stderr and b'implicit declaration' in r.stderr
    if c.name == 'layout_scalar_wrong':
        return any(msg in r.stderr for msg in (b'negative', b'static assertion failed'))
    return False


def program(a, c, src, row, second=False):
    d = src.parent
    out = d/'product'
    label = 'second-' if second else ''
    e = cases.env(a.root)
    r = cases.run(cases.command(a.translator, src, out), d, e, 480)
    code = record(a, row, label+'translate', r)
    if not cases.correct(c, code, (r.stdout+r.stderr).decode(errors='replace')):
        if not (a.mode=='memory' and c.name.startswith('interpreter_') and
                code == 86 and 'translate' in row['diagnostics']):
            return 'TRANSLATE'
        # A report from the checked translator must not hide the interpreter.
        # Use a fresh folder and the reference tool. Keep the first diagnostic.
        out = d/'reference'
        r = cases.run(cases.command(a.tool, src, out), d, e, 480)
        code = record(a, row, 'reference-translate', r)
        if code or not cases.correct(c, code, (r.stdout+r.stderr).decode(errors='replace')):
            return 'REFERENCE'
    if code:
        return 'PASS'
    # In MemorySanitizer mode exercise the interpreter itself on all its rows.
    if a.mode == 'memory' and not c.name.startswith('interpreter_'):
        return 'PASS'
    r = cases.compile_c(a, d, out, FLAGS[a.mode], a.cc)
    code = record(a, row, label+'compile', r)
    if c.expected == 'cc:refused':
        return 'PASS' if accepted_rejection(c, r) else 'CC-REFUSAL'
    if code:
        return 'COMPILE'
    built = d/'built'
    built.mkdir()
    cwd = d/'run'
    cwd.mkdir()
    exe = out/'lmx'
    expected = c.expected
    if expected.startswith('path:'):
        e['PATH'] = str(out)+os.pathsep+e['PATH']
        expected = expected[5:]
        exe = 'lmx'
    else:
        e.update(LMX_KERNEL_TEST_ROOT=str(a.root), LMX_KERNEL_TEST_MODULES=a.modules,
                 LMX_KERNEL_TEST_CASE=c.name, LMX_KERNEL_TEST_OUT=str(built))
    r = cases.run([exe], cwd, e, 240)
    code = record(a, row, label+'run', r)
    if expected.startswith('two:'):
        if code:
            return 'GENERATOR'
        later, next_src = cases.second(a, c, built, d)
        return program(a, later, next_src, row, True)
    if expected == 'abort':
        return 'PASS' if code == -signal.SIGABRT else 'ABORT'
    if code < 0:
        return 'SIGNAL'
    return 'PASS' if code == int(expected) else 'EXIT'


def one(a, c):
    name = c.name if c else '@self'
    row = dict(case=name, expected=c.expected if c else 'equal', phases={}, diagnostics=[])
    start = time.monotonic()
    with tempfile.TemporaryDirectory(dir=a.out) as tmp:
        d = Path(tmp)
        try:
            verdict = program(a, c, cases.prepare(a, c, d), row) if c else translate_self(a, d, row)
        except (RuntimeError, OSError) as ex:
            if isinstance(ex, InterruptedError):
                raise
            verdict = 'ERROR'
            row['error'] = str(ex)
        row['result'] = verdict
        row['status'] = 'REPORT' if row['diagnostics'] else verdict
        if row['status'] != 'PASS':
            for p in [d/'lmx.c', d/'product/lmx.c', d/'second/product/lmx.c', d/'reference/lmx.c']:
                if p.exists():
                    row.setdefault('sources', {})[str(p.relative_to(d))] = cases.sha(p)
    row['seconds'] = round(time.monotonic()-start, 3)
    return row


def source_digest(root):
    # Snapshot the inputs that can change between two invocations on the same checkout.
    digest = hashlib.sha256()
    for base in ('src/kernel', 'src/tool', 'lmx-dev/kernel-3', 'lmx-dev/libraries', 'html'):
        folder = root/base
        files = folder.rglob('*') if base != 'html' else folder.glob('LMX_*.en.md')
        for file in sorted(files):
            if file.is_file() and (file.suffix in ('.lm2','.lm3','.sources','.defines','.md','.c','.h') or
                                   any(p.endswith('.inc') for p in file.parts)):
                digest.update(file.relative_to(root).as_posix().encode()+b'\0')
                digest.update(cases.sha(file).encode())
    for name in ('prepare_case.sh','case_closure.py','packages.sh','target_row.sh'):
        digest.update(cases.sha(root/'tools/lmx_dev'/name).encode())
    return digest.hexdigest()


def main():
    p = cases.parser(__doc__)
    p.add_argument('--mode', required=True, choices=FLAGS)
    p.add_argument('--origins', action='store_true',
                   help='also track memory origins in the translator (slow, use a separate output)')
    p.add_argument('--seconds', type=int, default=0, help='stop before a new row after this many seconds')
    p.add_argument('--limit', type=int, default=0)
    p.add_argument('--retry', action='store_true', help='repeat saved non-green cases only')
    p.add_argument('--self-only', action='store_true')
    a = p.parse_args()
    if a.jobs != 1 or min(a.limit, a.seconds) < 0 or (a.self_only and a.mode=='thread'):
        p.error('one job, nonnegative limits, self-translation for address or memory only')
    if a.origins and a.mode != 'memory':
        p.error('--origins requires --mode memory')
    a.tool_flags = MSAN_TOOL if a.mode == 'memory' and not a.origins else FLAGS[a.mode]
    if a.self_only and a.cases:
        p.error('choose --self-only or named cases')
    if a.mode != 'thread' and not (a.root/'src/tool/recipe.lm2').is_file():
        p.error('need src/ from the same seed refresh as the tool')
    resource.setrlimit(resource.RLIMIT_CORE, (0,0))
    os.environ.update(OPTIONS, LC_ALL='C')
    a.cc = shutil.which(os.getenv('WATCH_CLANG', 'clang') if a.mode=='memory' else 'gcc')
    if not a.cc:
        p.error('compiler unavailable')
    a.out.mkdir(parents=True, exist_ok=True)
    lock = (a.out/'run.lock').open('a')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return 75
    initial = quiet.kills()
    start = time.monotonic()
    a.modules = cases.modules(a.root)
    table = cases.load(a.root)
    plan = choose(a.mode, table, a.root)
    selected = [] if a.self_only else cases.select(a, plan)
    if a.mode != 'thread' and not a.cases and (a.self_only or int(a.shard.split('/')[0]) == 0):
        selected.insert(0, None)
    a.seed = {file: cases.sha(a.tool.parent/file) for file in SEED}
    meta = dict(mode=a.mode, seed=a.seed, sources=source_digest(a.root), tool=cases.sha(a.tool), cc=a.cc,
                version=subprocess.check_output([a.cc, '--version'],text=True).splitlines()[0],
                flags=FLAGS[a.mode], tool_flags=None if a.mode=='thread' else a.tool_flags,
                options=OPTIONS, cases=[c.name for c in plan],
                driver=cases.sha(Path(__file__)), adapter=cases.sha(Path(cases.__file__)),
                table=cases.sha(a.root/'tools/lmx_dev/acceptance_cases.tsv'))
    path = a.out/'plan.json'
    if path.exists() and read(path) != meta:
        p.error('input changed, choose a different output directory')
    if not path.exists():
        save(path, meta)
    for name in ['cases','logs','previous']:
        (a.out/name).mkdir(exist_ok=True)
    if (a.out/'PAUSE').exists():
        return 75
    with quiet.slot(a.out):
        a.translator = build_tool(a)
    if quiet.kills()!=initial:
        return 75
    ran = 0
    for c in selected:
        name = c.name if c else '@self'
        dest = a.out/'cases'/(name+'.json')
        if dest.exists():
            if not a.retry or read(dest)['status']=='PASS':
                continue
        elif a.retry:
            continue
        if (a.limit and ran>=a.limit) or (a.seconds and time.monotonic()-start>=a.seconds):
            break
        if (a.out/'PAUSE').exists() or quiet.kills()!=initial:
            return 75
        with quiet.slot(a.out):
            row = one(a, c)
            if quiet.kills()!=initial:
                return 75
            if dest.exists():
                shutil.copyfile(dest, a.out/'previous'/f'{name}-{time.time_ns()}.json')
            save(dest,row)
        ran+=1
        announce(a.mode, name, row['status'], row['result'], row['seconds'])
    counts = Counter()
    expected = set(meta['cases'])
    if a.mode != 'thread':
        expected.add('@self')
    for f in (a.out/'cases').glob('*.json'):
        row = read(f)
        if f.stem not in expected or row['case'] != f.stem:
            p.error('unexpected checkpoint: '+str(f))
        counts[row['status']] += 1
    progress=dict(planned=len(plan)+int(a.mode!='thread'), finished=sum(counts.values()), counts=dict(counts))
    save(a.out/'progress.json', progress)
    announce(progress)
    return int(any(k!='PASS' for k in counts))


if __name__=='__main__':
    try:
        sys.exit(main())
    except (quiet.Busy, InterruptedError) as ex:
        announce('retry this row alone', str(ex))
        sys.exit(75)

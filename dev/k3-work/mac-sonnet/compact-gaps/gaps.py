# gaps.py TREE TSV WORK OUT: each row translated by the released tool; a row whose product starts whole is translated again by the tool that starts every
# product compact, compiled and run; OUT: case, expected, class, what the forced one did. Two rows at once
import sys, os, re, subprocess as sp, shlex, shutil, threading
TREE, TSV, WORK, OUT = sys.argv[1:5]
R = '/Users/mtk0xf/nyahska_planet/git/LMX'
S = '/private/tmp/claude-501/s/055008127824/scratchpad'
TOOL = R + '/build/mac/g230/3/lmx'
FORCED = S + '/force-tool/g1/lmx'
flags, libs = sp.check_output(['sh', '-ec', '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\\n%s\\n" "$CFLAGS" "$LIBS"', 'sh', TOOL + '.build'], cwd=R, text=True).splitlines()
WHOLE = re.compile(r'\(arena->kernel_end\) = [1-9][0-9]*U')
lock = threading.Lock()


def said(p):
    return [l for l in (p.stdout + p.stderr).splitlines() if l.strip() and 'bytes taken' not in l and 'every method' not in l and 'C beside' not in l]


def translate(tool, f, out):
    os.makedirs(out, exist_ok=True)
    return sp.run([tool, f + '/src/recipe.lm2', f + '/src', f + '/src/program.lm2', out], capture_output=True, text=True, timeout=600)


def build(f, out):
    extra, after = [], []
    if os.path.isfile(f + '/src.packages'):
        for line in open(f + '/src.packages', encoding='utf-8').read().split('\n'):
            if '\t' not in line:
                continue
            kind, value = line.split('\t', 1)
            if kind == 'defines':
                extra += value.split()
            if kind == 'include':
                extra.append('-I' + value)
            if kind == 'folder':
                after.append('-L' + value)
            if kind == 'libraries':
                after.append('-l' + value)
            if kind == 'source':
                extra.append(value)
    return sp.run(['clang', *shlex.split(flags), *extra, out + '/lmx.c', '-o', out + '/lmx', *after, *shlex.split(libs)], capture_output=True, text=True, timeout=600)


def one(row):
    case, file, entry, expected = row[:4]
    f = WORK + '/' + case
    shutil.rmtree(f, ignore_errors=True)
    os.makedirs(f)
    env = dict(os.environ)
    note = row[4] if len(row) > 4 else ''
    for seg in note.split(';'):
        seg = seg.strip()
        if seg.startswith('packages:'):
            env['LMX_CASE_PACKAGES'] = seg[len('packages:'):].strip()
        if seg.startswith('library:'):
            folder = seg[len('library:'):].strip()
            env['LMX_CASE_LIBRARY'] = os.path.join(TREE, folder) if os.path.isdir(os.path.join(TREE, folder)) else os.path.join(R, folder)
    p = sp.run(['sh', TREE + '/tools/lmx_dev/prepare_case.sh', TREE + '/lmx-dev/kernel-3', f + '/src', TREE + '/lmx-dev/kernel-3/tests/' + file] + ([entry] if entry != '-' else []), cwd=TREE, env=env, capture_output=True, text=True, timeout=600)
    if p.returncode != 0:
        return case, expected, 'PREP', (said(p) or [''])[0]
    p = translate(TOOL, f, f + '/own')
    if p.returncode != 0:
        return case, expected, 'REFUSED-BY-230', (said(p) or [''])[0]
    text = open(f + '/own/lmx.c', encoding='utf-8', errors='replace').read()
    if not WHOLE.search(text):
        return case, expected, 'compact', ''
    p = translate(FORCED, f, f + '/forced')
    if p.returncode != 0:
        return case, expected, 'whole', 'forced refused %d: %s' % (p.returncode, ' | '.join(said(p)[:4]))
    c = build(f, f + '/forced')
    if c.returncode != 0:
        return case, expected, 'whole', 'forced C: ' + ' '.join(l for l in c.stderr.splitlines() if 'error' in l)[:200]
    try:
        r = sp.run([f + '/forced/lmx'], capture_output=True, text=True, timeout=60)
    except sp.TimeoutExpired:
        return case, expected, 'whole', 'forced: no exit in 60 s'
    got = 'forced exit %d' % r.returncode
    want = expected.split(' ')[0]
    if str(r.returncode) != want and not (want == 'abort' and r.returncode < 0):
        got += ' | ' + ' | '.join((r.stderr + r.stdout).strip().splitlines()[:3])
    return case, expected, 'whole', got


rows = [l.split('\t') for l in open(TSV, encoding='utf-8').read().split('\n') if l and not l.startswith('#')]
done = 0


def run(row):
    global done
    try:
        res = one(row)
    except Exception as e:
        res = (row[0], row[3], 'ERROR', repr(e)[:200])
    with lock:
        done += 1
        with open(OUT, 'a', encoding='utf-8') as o:
            o.write('\t'.join(res) + '\n')
    if res[2] == 'compact' or res[3] == 'forced exit ' + res[1].split(' ')[0]:
        shutil.rmtree(WORK + '/' + row[0], ignore_errors=True)


from concurrent.futures import ThreadPoolExecutor
os.makedirs(WORK, exist_ok=True)
open(OUT, 'w').close()
with ThreadPoolExecutor(2) as pool:
    list(pool.map(run, rows))
print('rows', len(rows), 'done', done)

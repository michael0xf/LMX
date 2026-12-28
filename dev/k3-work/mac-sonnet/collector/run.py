# run.py TOOL TREE WORK: translates collect_cost.lm2 (laid into TREE's tests/) by TOOL, compiles it and runs the twelve arenas, each once with and once
# without the collection; instructions and resident memory are /usr/bin/time -l's (macOS)
import os, re, shlex, shutil, subprocess as sp, sys
T, TREE, W = sys.argv[1], sys.argv[2], sys.argv[3]
R = os.getcwd()
shutil.rmtree(W, ignore_errors=True)
os.makedirs(W + '/bin')
flags, libs = sp.check_output(['sh', '-ec', '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\\n%s\\n" "$CFLAGS" "$LIBS"', 'sh', T + '.build'], cwd=R, text=True).splitlines()
p = sp.run(['sh', TREE + '/tools/lmx_dev/prepare_case.sh', TREE + '/lmx-dev/kernel-3', W + '/src', TREE + '/lmx-dev/kernel-3/tests/collect_cost.lm2', 'CollectCost\\run'], cwd=TREE, capture_output=True, text=True, timeout=600)
print('prepare', p.returncode, p.stderr[:300], flush=True)
p = sp.run([T, W + '/src/recipe.lm2', W + '/src', W + '/src/program.lm2', W + '/bin'], capture_output=True, text=True, timeout=900)
said = [l for l in (p.stdout + p.stderr).splitlines() if l and 'bytes taken' not in l and 'every method' not in l and 'C beside' not in l]
print('translate', p.returncode, said[:8] if p.returncode else '', flush=True)
if p.returncode:
    sys.exit(1)
c = sp.run(['clang', *shlex.split(flags), '-O2', W + '/bin/lmx.c', '-o', W + '/bin/lmx', *shlex.split(libs)], capture_output=True, text=True, timeout=900)
print('cc', c.returncode, flags, '-O2', c.stderr[:300], flush=True)
if c.returncode:
    sys.exit(1)
# the same C with one line of the walk's set changed, its hash: not the kernel, a measure of what the hash costs
os.makedirs(W + '/alt')
src = open(W + '/bin/lmx.c').read()
old = '(address >> 4U) ^ (address >> 12U)'
assert src.count(old) == 1
open(W + '/alt/lmx.c', 'w').write(src.replace(old, '(((unsigned long long)address >> 3U) * 0x9E3779B97F4A7C15ULL) >> 32U'))
shutil.copy(W + '/bin/lmx.lmx', W + '/alt/lmx.lmx')
c = sp.run(['clang', *shlex.split(flags), '-O2', W + '/alt/lmx.c', '-I', W + '/bin', '-o', W + '/alt/lmx', *shlex.split(libs)], cwd=W + '/bin', capture_output=True, text=True, timeout=900)
print('cc of the other hash', c.returncode, c.stderr[:300], flush=True)

def run(kind, n, live, spread):
    got = {}
    for walk in (0, 1, 2):
        env = dict(os.environ, COL_N=str(n), COL_LIVE=str(live), COL_SPREAD=str(spread), COL_WALK=str(walk))
        r = sp.run(['/usr/bin/time', '-l', W + '/' + kind + '/lmx'], cwd=W + '/' + kind, env=env, capture_output=True, text=True, timeout=900)
        got[walk] = (r.returncode, r.stdout.split('\n'), int(re.search(r'(\d+)\s+instructions retired', r.stderr).group(1)), int(re.search(r'(\d+)\s+maximum resident set size', r.stderr).group(1)))
    code, out, _, _ = got[2]
    _, _, instr, rss = got[1]
    print('%s n=%d live=%d spread=%d exit=%d instr=%d rss_base=%d rss_walk=%d | %s' % ('230' if kind == 'bin' else 'HASH', n, live, spread, code, instr - got[0][2], got[0][3], rss, ' | '.join(l for l in out if l)), flush=True)

sizes = (10000, 100000, 1000000)
for n in sizes:
    run('bin', n, 0, 0)          # nothing reachable
    run('bin', n, 0, 2)          # one reachable record a chunk
for n in sizes:
    for live, spread in ((1, 1), (1, 0), (9, 1), (9, 0)):
        # the released set takes seconds at ninety thousand live records and grows with their square: a million of nine tenths is not waited for
        if not (n == 1000000 and live == 9) and not (n == 100000 and live == 9):
            run('bin', n, live, spread)
        run('alt', n, live, spread)
    run('alt', n, 0, 0)
    run('alt', n, 0, 2)

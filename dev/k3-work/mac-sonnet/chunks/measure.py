# measure.py OUT: the judges of the chunk share, before (the joined base of 232) and after (with chunks/apply.py over it). macOS: /usr/bin/time -l for the peak
# resident size and the time. TREE_BEFORE, TREE_AFTER: the two trees; TOOL_BEFORE, TOOL_AFTER: the first tools of the two (the translation of the kernel by itself);
# TOOL_BEFORE and TOOL_AFTER are to be of the same generation. The programs of judges/ and many_letters are translated by the released tool over each tree, so the kernel in the product is that tree's
import os, re, shlex, shutil, subprocess as sp, sys, time
OUT = sys.argv[1]
R = os.getcwd()
TOOL = R + '/build/mac/g230/3/lmx'
TREES = {'before': os.environ['TREE_BEFORE'], 'after': os.environ['TREE_AFTER']}
TOOLS = {'before': os.environ['TOOL_BEFORE'], 'after': os.environ['TOOL_AFTER']}
PROGRAMS = (('burst', R + '/dev/k3-work/mac-sonnet/chunks/judges/burst.lm2', 'BurstMain'),
            ('threads', R + '/dev/k3-work/mac-sonnet/chunks/judges/threads.lm2', 'ThreadsMain'),
            ('queued', R + '/dev/k3-work/mac-sonnet/chunks/judges/queued.lm2', 'QueueMain'),
            ('many_letters', R + '/dev/k3-work/texts/post/cases/many_letters.lm2', 'PostManyLetters'))
flags, libs = sp.check_output(['sh', '-ec', '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\\n%s\\n" "$CFLAGS" "$LIBS"', 'sh', TOOL + '.build'], cwd=R, text=True).splitlines()
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
# the preparation of a case asks a program built once: built here by the released tool, as the rows' runner does
env = dict(os.environ, LMX_PREPARE_CACHE=OUT + '/prepare-cache')
made = sp.run(['sh', 'tools/lmx_dev/prepare_program.sh', TOOL], cwd=R, env=env, capture_output=True, text=True, timeout=900)
if made.returncode:
    sys.exit('no preparation program: ' + made.stderr[-400:])
os.environ['LMX_PREPARE'] = made.stdout.strip().splitlines()[-1]
os.environ['LMX_LIBRARIES'] = R + '/third_party/lmx_c99_compact/vendor'


LIMIT = int(os.environ.get('MEASURE_LIMIT', '300'))
ONLY = os.environ.get('MEASURE_ONLY', '').split()


def timed(args, cwd, **env):
    begun = time.time()
    try:
        r = sp.run(['/usr/bin/time', '-l', *args], cwd=cwd, env=dict(os.environ, **env), capture_output=True, text=True, timeout=LIMIT)
    except sp.TimeoutExpired:
        # one program that does not end must not take the others with it
        return sp.CompletedProcess(args, 'no end in %d s' % LIMIT, '', ''), time.time() - begun, 0
    rss = re.search(r'(\d+)\s+maximum resident set size', r.stderr)
    return r, time.time() - begun, int(rss.group(1)) // 1024 if rss else 0


# the translation of the kernel by itself
for side in (() if ONLY else ('before', 'after')):
    tree = TREES[side]
    w = OUT + '/self-' + side
    os.makedirs(w)
    a = TREES['before'] + '/lmx-dev/kernel-3'
    r, took, rss = timed([TOOLS[side], a + '/recipe.lm2', a, a + '/tool-program.lm2', w], w)
    print('%s: translation of the kernel: exit %s, %.1f s, peak %d KiB' % (side, r.returncode, took, rss), flush=True)

for name, source, root in [x for x in PROGRAMS if not ONLY or x[0] in ONLY]:
    for side in ('before', 'after'):
        tree = TREES[side]
        w = '%s/%s-%s' % (OUT, name, side)
        os.makedirs(w + '/bin')
        shutil.copy(source, tree + '/lmx-dev/kernel-3/tests/' + os.path.basename(source))
        p = sp.run(['sh', tree + '/tools/lmx_dev/prepare_case.sh', tree + '/lmx-dev/kernel-3', w + '/src', tree + '/lmx-dev/kernel-3/tests/' + os.path.basename(source), root + '\\turn'], cwd=tree, capture_output=True, text=True, timeout=600)
        if p.returncode:
            print(name, side, 'PREPARE', p.stderr[:200], flush=True)
            continue
        p = sp.run([TOOL, w + '/src/recipe.lm2', w + '/src', w + '/src/program.lm2', w + '/bin'], capture_output=True, text=True, timeout=900)
        if p.returncode:
            said = [l for l in (p.stdout + p.stderr).splitlines() if l and 'bytes taken' not in l and 'every method' not in l and 'C beside' not in l]
            print(name, side, 'TRANSLATE', p.returncode, said[:6], flush=True)
            continue
        c = sp.run(['clang', *shlex.split(flags), '-O2', w + '/bin/lmx.c', '-o', w + '/bin/lmx', *shlex.split(libs)], capture_output=True, text=True, timeout=900)
        if c.returncode:
            print(name, side, 'CC', c.stderr[:300], flush=True)
            continue
        r, took, rss = timed([w + '/bin/lmx'], w + '/bin')
        last = [l for l in r.stdout.splitlines() if l.strip()][-2:]
        print('%s %s: exit %s, %.2f s, peak %d KiB | %s' % (name, side, r.returncode, took, rss, ' / '.join(last)), flush=True)

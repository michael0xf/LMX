import io, os, re, glob
NL = chr(10)
ROOT = r'C:\Nyasha_Planet\LMX'
GDIR = os.path.join(ROOT, 'dev', 'test_migration', 'helper', 'batches', '05', 'selfbuild', 'tests', 'graph')
files = sorted(f[:-4] for f in os.listdir(GDIR) if f.endswith('.lm3'))
runs = sorted(glob.glob(os.path.join(ROOT, 'build2', 'test_migration', 'run-*')), key=os.path.getmtime)

def observed(text):
    out = {}
    m = re.search(r'Observed:' + NL + r'((?:[ \t]+[^\n]*' + NL + r'?)*)', text)
    if m:
        for l in m.group(1).split(NL):
            mm = re.match(r'[ \t]*int: ([a-z_]+)(?:\s+(-?\d+))?', l)
            if mm:
                out[mm.group(1)] = mm.group(2)
    return out

def find_run_log(name):
    for rd in reversed(runs):
        for lg in glob.glob(os.path.join(rd, '*.log')):
            try:
                t = io.open(lg, encoding='utf-8', errors='replace').read()
            except OSError:
                continue
            if name + '.lm3' in t and 'GRAPH-AFTER-BEGIN' in t:
                return t
    return None

table = []
mism = 0
for f in files:
    exp_t = io.open(os.path.join(ROOT, 'selfbuild', 'tests', 'graph', f + '.expected'), encoding='utf-8', errors='replace').read()
    exp = observed(exp_t)
    lt = find_run_log(f)
    run = observed(lt.split('GRAPH-AFTER-BEGIN')[-1]) if lt else {}
    ok = 'MATCH' if exp == run else ('n/a(refusal)' if not exp and not run else 'DIFF')
    if ok == 'DIFF':
        mism += 1
    table.append((f, exp, run, ok))
    print(ok, f, 'expected', exp, 'run', run)
print('files compared:', len(files), 'DIFF:', mism)

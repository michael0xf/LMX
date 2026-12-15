import io, os, re, subprocess
files = subprocess.run(['git', 'ls-files', '*.lm2', '*.lm3', '*.lmx'], capture_output=True, text=True,
                       cwd=r'C:\Nyasha_Planet\LMX').stdout.splitlines()
qual = re.compile(r'independent:')
lit = re.compile(r'"independent"')
rows = []
for f in files:
    if f.startswith('steps/'):
        continue
    p = os.path.join(r'C:\Nyasha_Planet\LMX', f)
    try:
        lines = io.open(p, encoding='utf-8', errors='replace').read().splitlines()
    except OSError:
        continue
    for i, l in enumerate(lines):
        if 'independent' not in l:
            continue
        s = l.strip()
        if qual.search(l):
            kind = 'QUAL'
        elif lit.search(l):
            kind = 'LIT'
        else:
            kind = 'prose'
        rows.append((f, i + 1, kind, s[:165]))
def area(f):
    if f.startswith('dev/'):
        return 'dev(l2src_sandbox copy)' if f.startswith('dev/l2src_sandbox/') else 'dev(other)'
    if f.startswith('selfbuild/'):
        return 'selfbuild'
    if f.startswith('l2src/'):
        return 'l2src(toplevel)'
    if f.startswith('tests/graph'):
        return 'tests/graph'
    if f.startswith('tests/dyn'):
        return 'tests/dyn'
    if f.startswith('tests/doc_examples'):
        return 'tests/doc_examples'
    if f.startswith('tests/'):
        return 'tests(other)'
    if f.startswith('docs/'):
        return 'docs'
    if f.startswith('tools/'):
        return 'tools'
    return 'other'
summary = {}
for f, ln, kind, s in rows:
    a = area(f)
    summary.setdefault(a, {'QUAL': 0, 'LIT': 0, 'prose': 0})
    summary[a][kind] += 1
print('SUMMARY (lines):')
for a in sorted(summary):
    d = summary[a]
    print('%-26s QUAL=%-4d LIT=%-4d prose=%d' % (a, d['QUAL'], d['LIT'], d['prose']))
print()
print('ALL QUAL + LIT rows:')
for f, ln, kind, s in rows:
    if kind != 'prose':
        print('%s:%d [%s] %s' % (f, ln, kind, s))

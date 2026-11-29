import io, os, subprocess
BS = chr(92)
files = subprocess.run(['git', 'ls-files', '*.lm2', '*.lm3', '*.lmx'], capture_output=True, text=True,
                       cwd=r'C:\Nyasha_Planet\LMX').stdout.splitlines()
rows = []
for f in files:
    if f.startswith('steps/') or BS in f:
        continue
    try:
        lines = io.open(os.path.join(r'C:\Nyasha_Planet\LMX', f), encoding='utf-8', errors='replace').read().splitlines()
    except OSError:
        continue
    for i, l in enumerate(lines):
        if 'independent' in l:
            rows.append((f, i + 1, l.strip()[:170]))
areas = {}
for f, ln, txt in rows:
    top = f.split('/')[0]
    if top == 'tests':
        sub = f.split('/')[1]
        key = 'tests/' + sub
    elif top == 'selfbuild':
        key = 'selfbuild'
    elif top == 'docs':
        key = 'docs'
    else:
        key = top
    areas.setdefault(key, []).append((f, ln, txt))
for k in sorted(areas):
    print('== %s (%d)' % (k, len(areas[k])))
    for f, ln, txt in areas[k][:60]:
        print('%s:%d %s' % (f, ln, txt))

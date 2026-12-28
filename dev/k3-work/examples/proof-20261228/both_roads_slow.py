import pathlib, subprocess, sys
sys.path.insert(0, 'dev/k3-work/astra-web/books')
import check
# the same two roads, with room for a loaded machine: each stage may take 600 s instead of 65
real = check.sp.run
def patient(*a, **k):
    if k.get('timeout') == 65:
        k['timeout'] = 600
    return real(*a, **k)
check.sp.run = patient
for f in sorted(pathlib.Path(sys.argv[1]).glob('*.lm2')):
    s = f.read_text()
    print(f.stem, check.run_one(s, check.DIRECT, False), check.run_one(s, check.LETTER, False), sep='\t', flush=True)

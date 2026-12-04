import hashlib, os
NL = chr(10)
ROOT = r'C:\Nyasha_Planet\LMX'
b = open(os.path.join(ROOT, r'dev\test_migration\helper\cards.tsv'),'rb').read().decode('utf-8')
mism = []
missing = []
ok = 0
for i, r in enumerate(b.split(NL)):
    p = r.split(chr(9))
    if len(p) != 10 or not p[0] or p[0].startswith('#') or p[0] == 'path':
        continue
    path, sha = p[0], p[1]
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        missing.append((i+1, path))
        continue
    real = hashlib.sha256(open(full,'rb').read()).hexdigest()
    if real != sha:
        mism.append((i+1, path, sha[:12], real[:12]))
    else:
        ok += 1
print('rows checked OK:', ok)
print('file missing in repo:', len(missing))
for m in missing: print('  ', m)
print('hash mismatches:', len(mism))
for m in mism: print('  ', m)

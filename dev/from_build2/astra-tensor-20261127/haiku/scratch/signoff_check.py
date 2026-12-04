# Read-only sign-off control (haiku): spec directory against docs/spec/ARCHIVE_MANIFEST.json, and coverage of the
# current working-tree deviations from the delivery by the post-merge manifests found under docs/.
import hashlib
import json
import os
import subprocess

ROOT = 'C:/Nyasha_Planet/LMX'
SEP = chr(92)


def rel(p, base):
    return os.path.relpath(p, base).replace(SEP, '/')


man = json.load(open(ROOT + '/docs/spec/ARCHIVE_MANIFEST.json', encoding='utf-8'))
files = man['files']
missing, bad = [], []
for e in files:
    p = os.path.join(ROOT, 'docs', 'spec', e['path'])
    if not os.path.isfile(p):
        missing.append(e['path'])
        continue
    b = open(p, 'rb').read()
    if hashlib.sha256(b).hexdigest() != e['sha256'] or len(b) != e['bytes']:
        bad.append(e['path'])
walk = []
for dp, _, fns in os.walk(ROOT + '/docs/spec'):
    for f in fns:
        walk.append(rel(os.path.join(dp, f), ROOT + '/docs/spec'))
listed = set(e['path'] for e in files)
extra = sorted(w for w in walk if w not in listed)
print('ARCHIVE_MANIFEST entries:', len(files), '| missing in WT:', len(missing), '| sha/bytes mismatches:', len(bad))
print('WT files under docs/spec:', len(walk), '| not listed:', extra)
print('mismatches:', bad[:10])

# The 26 working-tree deviations from the delivery (snapshot 13:17:49)
dev = []
for line in open(ROOT + '/build2/astra-tensor-20261127/haiku/scratch/snapshot_signoff.txt', encoding='utf-8'):
    if line.strip().startswith('other'):
        dev.append(line.split()[-1])
print('deviations listed in snapshot_signoff:', len(dev))

# Post-merge manifests under docs (not task archives)
cands = [
    'docs/spec/ARCHIVE_MANIFEST.json',
    'docs/c99_archive/PATCH_MANIFEST.json',
    'docs/spec/patterns/MANIFEST.sha256',
    'docs/spec/patterns/LMX_Fn_Receivers/MANIFEST.json',
    'docs/spec/patterns/comparison_sources/catalog_manifest.json',
    'docs/spec/patterns/examples/SBCL_comparison/MANIFEST.sha256',
    'docs/core_catalog/validation/baseline_archive_symbols.json',
    'docs/core_catalog/validation/expanded_archive_symbols.json',
]
texts = {}
for c in cands:
    p = ROOT + '/' + c
    if os.path.isfile(p):
        texts[c] = open(p, 'rb').read().decode('utf-8', 'replace')
print('== coverage of each deviating path by the candidate manifests (by full path or basename):')
uncovered = []
for d in dev:
    base = d.split('/')[-1]
    hits = [c for c, t in texts.items() if d in t or ('/' + base) in t or base in t]
    if not hits:
        uncovered.append(d)
    print('  ', d, '->', hits if hits else 'NONE')
print('uncovered by any candidate:', len(uncovered))

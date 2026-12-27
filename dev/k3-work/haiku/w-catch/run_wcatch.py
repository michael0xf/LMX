#!/usr/bin/env python3
# run_wcatch.py (haiku, 27 December 2026; Opus's order): the ten copies of the W rows, each the book's program unchanged with a root that wraps
# Probe\run() in a catch for its failure name (INDEX.tsv). Run through the books' run_one of check.py, unchanged, for the DIRECT root only (the
# root line that refused in the 224 and 226 books). Output per copy: id, expected, the answer, and whether the first token of the answer is the expected
# value. Environment as the books' runs: TOOL (the tool), CC and ATOMIC; run from the repository root.
import csv
import importlib.util
import os
ROOT = '/mnt/c/Nyasha_Planet/LMX'
W = os.path.join(ROOT, 'dev/k3-work/haiku/w-catch')
os.chdir(ROOT)
spec = importlib.util.spec_from_file_location('check', os.path.join(ROOT, 'dev/k3-work/astra-web/books/check.py'))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)
with open(os.path.join(W, 'INDEX.tsv'), encoding='utf-8') as fh:
    rows = list(csv.DictReader(fh, delimiter='\t'))
for r in rows:
    d = os.path.join(W, r['id'])
    with open(os.path.join(d, 'probe.lm2'), encoding='utf-8') as fh:
        source = fh.read()
    with open(os.path.join(d, 'root.lm2'), encoding='utf-8') as fh:
        root = fh.read()
    answer = check.run_one(source, root, False, '')
    ok = answer.split(' ')[0] == r['expected']
    print('\t'.join([r['id'], r['expected'], answer, 'yes' if ok else 'no']), flush=True)

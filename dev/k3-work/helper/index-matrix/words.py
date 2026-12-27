#!/usr/bin/env python3
"""words.py OUTDIR TSV (helper, 27 December 2026): one line per case of an acceptance folder: the case name and the words that its run.err says,
without the wrapper's `timeout:` text (a fall that printed words is a native stop by words; a fall with nothing said is not). Read by report2.py."""
import os
import re
import sys

OUTDIR, TSV = sys.argv[1:3]
rows = []
for name in sorted(os.listdir(OUTDIR)):
    err = os.path.join(OUTDIR, name, 'run.err')
    if not os.path.isfile(err):
        continue
    text = open(err, encoding='utf-8', errors='replace').read()
    text = re.sub(r'timeout: the monitored command dumped core', '', text)
    words = ' '.join(text.split())
    rows.append((name, words))
with open(TSV, 'w', encoding='utf-8', newline='\n') as f:
    for name, words in rows:
        f.write(f'{name}\t{words}\n')
print(f'{TSV}: {len(rows)} cases')

# build_table.py — haiku, 24 December 2026: the table of the TinyCC hunt from the programs in ./programs
# One row per program: case, file, entry (the group named TcHunt... and its run method), expected 0, note (the first comment line).
# Usage: python -I -B build_table.py <programs folder> <table out>
import os, re, sys

folder, out = sys.argv[1], sys.argv[2]
group_re = re.compile(r'^(TcHunt[A-Za-z0-9]+):\s*$', re.M)
rows, bad = [], []
for name in sorted(os.listdir(folder)):
    if not name.endswith('.lm2'):
        continue
    path = os.path.join(folder, name)
    text = open(path, encoding='utf-8').read()
    groups = group_re.findall(text)
    if len(groups) != 1 or not re.search(r'^\s+run:\s*$', text, re.M):
        bad.append((name, 'no single TcHunt group with run:'))
        continue
    note = ''
    for line in text.splitlines():
        if line.startswith('#'):
            note = line.lstrip('# ').strip()
            break
    case = name[:-4]
    rows.append((case, name, groups[0] + '\\run', '0', note))

with open(out, 'w', encoding='utf-8', newline='\n') as f:
    for r in rows:
        f.write('\t'.join(r) + '\n')
print('rows', len(rows))
for b in bad:
    print('skipped', b[0], '-', b[1])

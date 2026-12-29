#!/usr/bin/env python3
# made-ancestor: reads the run.out of each case of a run folder and writes RESULTS.tsv (mac-haiku, 30 December 2026).
# The program prints, per thread, the line of counts and the line of f0 (its name, its value and the arena's bytes).
#   python3 parse_results.py <run folder> [<RESULTS.tsv>]
import pathlib, re, sys
run = pathlib.Path(sys.argv[1])
dest = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else run / 'RESULTS.tsv'
head = ['case', 'N', 'thread', 'length', 'nonzero', 'zero', 'absent', 'named', 'f0_name', 'f0_value', 'arena_bytes', 'exit']
rows = ['\t'.join(head)]
for case_dir in sorted(p for p in run.iterdir() if p.is_dir()):
    out = case_dir / 'run.out'
    res = (case_dir / 'result.tsv').read_text(encoding='utf-8').strip() if (case_dir / 'result.tsv').exists() else ''
    n = re.search(r'made_ancestor_n(\d+)', case_dir.name)
    text = out.read_text(encoding='utf-8', errors='replace') if out.exists() else ''
    blocks, cur = {}, None
    for line in text.splitlines():
        if line in ('reader', 'quiet'):
            cur = line
            blocks[cur] = [''] * 8
            continue
        if cur is None:
            continue
        m = re.match(r'length (\d+), non-zero (\d+), zero (\d+), absent (\d+), named (\d+)$', line)
        if m:
            blocks[cur][0:5] = list(m.groups())
        m = re.match(r'f0 name (\S*) value (-?\d+), arena bytes (\d+)$', line)
        if m:
            blocks[cur][5:8] = [m.group(1), m.group(2), m.group(3)]
    for thread in ('reader', 'quiet'):
        vals = blocks.get(thread, [''] * 8)
        rows.append('\t'.join([case_dir.name, n.group(1) if n else '', thread] + vals[0:5] + vals[5:8] + [res.split('\t')[-1][:40] if res else 'no result']))
dest.write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('wrote', dest, '-', len(rows) - 1, 'rows')

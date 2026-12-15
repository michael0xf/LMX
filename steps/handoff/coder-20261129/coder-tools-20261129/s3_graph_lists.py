# coder: the graph-set lists of the S3 slice: the baseline list of 665 rows where every row the slice replaced takes its
# S3 pin and entry, plus the new rows of the slice -- dealt round-robin into four parts as the baseline was.
#   python -I s3_graph_lists.py BASE_LIST S3_ROWS OUT_DIR PREFIX
import io
import os
import sys

base_list, s3_list, out_dir, prefix = sys.argv[1:5]
os.makedirs(out_dir, exist_ok=True)
base = [l.split('\t') for l in io.open(base_list, encoding='utf-8').read().split('\n') if l.strip()][1:]
s3 = [l.split('\t') for l in io.open(s3_list, encoding='utf-8', newline='').read().split('\n') if l.strip()][1:]
pins = {r[0]: r for r in s3}
rows = []
replaced = 0
for r in base:
    name, kind = r[0], r[1]
    if name in pins:
        rows.append([name, 'graph k2-s3 (was: ' + kind + ')', 'graph', pins[name][3], pins[name][4]])
        replaced += 1
    else:
        rows.append(r)
base_names = set(r[0] for r in base)
added = []
for r in s3:
    if r[0] not in base_names:
        rows.append([r[0], 'graph ' + r[2], 'graph', r[3], r[4]])
        added.append(r[0])
rows.sort(key=lambda r: r[0])
text = '\t'.join(['name', 'kind', 'source', 'pin', 'entry']) + '\n' + ''.join('\t'.join(r) + '\n' for r in rows)
io.open('%s/%s.tsv' % (out_dir, prefix), 'w', encoding='utf-8', newline='').write(text)
parts = [[], [], [], []]
for i, r in enumerate(rows):
    parts[i % 4].append(r)
for p in range(4):
    body = '\t'.join(['name', 'kind', 'source', 'pin', 'entry']) + '\n' + ''.join('\t'.join(r) + '\n' for r in parts[p])
    io.open('%s/%s-%d.tsv' % (out_dir, prefix, p + 1), 'w', encoding='utf-8', newline='').write(body)
print('rows %d (baseline %d, of them replaced with the S3 pin %d, new %d); parts %s' % (
    len(rows), len(base), replaced, len(added), [len(p) for p in parts]))
print('new rows: ' + ' '.join(added))

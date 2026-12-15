# coder: every use of the receiver `call` in the graph fixture rows -- the head form `call(` and the tail form
# `call:` after a block -- outside comment lines; the inventory of helper (callforms.tsv) scanned the head form only.
#   python -I call_sites.py FIXTURES_DIR OUT_TSV [EXTRA_TSV ...]
import io
import os
import re
import sys

folder, out = sys.argv[1:3]
known = set()
for extra in sys.argv[3:]:
    for line in io.open(extra, encoding='utf-8').read().splitlines()[1:]:
        if line.strip():
            known.add(line.split('\t')[0])
rows = {}
for name in sorted(os.listdir(folder)):
    if not name.endswith(('.lm3', '.lm2')):
        continue
    stem = name.rsplit('.', 1)[0]
    for number, line in enumerate(io.open(os.path.join(folder, name), encoding='utf-8', errors='replace').read().split('\n'), 1):
        text = line.strip()
        if text.startswith('#'):
            continue
        for match in re.finditer(r'(?<![A-Za-z0-9_\\])call\b(\(|:)', line):
            head = match.group(1) == '('
            after = line[match.end():].strip()
            if head:
                depth = 0
                end = match.end()
                for index in range(match.end() - 1, len(line)):
                    if line[index] == '(':
                        depth += 1
                    elif line[index] == ')':
                        depth -= 1
                        if depth == 0:
                            end = index + 1
                            break
                statement = line[match.start():end]
            else:
                statement = line[match.start():].rstrip()
            rows.setdefault(stem, []).append((number, 'head' if head else 'tail', statement))
lines = ['name\tline\tform\tstatement\tin_helper_inventory']
for stem in sorted(rows):
    for number, form, statement in rows[stem]:
        lines.append('%s\t%d\t%s\t%s\t%s' % (stem, number, form, statement.replace('\t', ' '), 'yes' if stem in known else 'no'))
io.open(out, 'w', encoding='utf-8', newline='').write('\n'.join(lines) + '\n')
tails = sum(1 for stem in rows for site in rows[stem] if site[1] == 'tail')
print('rows using `call`: %d | sites: %d | head form: %d | tail form `call:`: %d | rows outside the inventory of helper: %d'
      % (len(rows), sum(len(v) for v in rows.values()), sum(len(v) for v in rows.values()) - tails, tails,
         sum(1 for stem in rows if stem not in known)))
print('rows outside the inventory:', ', '.join(stem for stem in sorted(rows) if stem not in known))

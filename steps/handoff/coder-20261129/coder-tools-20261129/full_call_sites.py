# coder: the rows of the full list whose source holds the receiver `call` (the word `call` followed by `:` or `(`),
# with the head form of every site: how many operands and whether one is named `data`.
#   python -I full_call_sites.py REPO_SELFBUILD OUT_TSV
import io
import os
import re
import sys

root, out = sys.argv[1:3]
rows = [l.rstrip('\n').split('\t') for l in io.open(root + '/tests/full-suite.tsv', encoding='utf-8')]
site = re.compile(r'(?<![A-Za-z0-9_])call\s*(:|\()')
named_data = re.compile(r'\bdata\s*:=')
rows_out = []
for row in rows:
    if len(row) < 2:
        continue
    kind, source = row[0], row[1]
    path = os.path.join(root, 'tests', source)
    if not os.path.isfile(path):
        continue
    text = io.open(path, encoding='utf-8', errors='replace').read()
    # only the executable text: drop comment lines
    code = '\n'.join(l for l in text.split('\n') if not l.lstrip().startswith('#'))
    sites = site.findall(code)
    if not sites:
        continue
    forms = []
    for m in site.finditer(code):
        rest = code[m.end():m.end() + 160]
        head = m.group(1)
        if head == '(':
            depth = 1
            end = 0
            for i, ch in enumerate(rest):
                if ch == '(':
                    depth += 1
                elif ch == ')':
                    depth -= 1
                    if depth == 0:
                        end = i
                        break
            inner = rest[:end]
            operands = [p for p in re.split(r';', inner) if p.strip()]
            forms.append('(%d%s)' % (len(operands), ' named-data' if named_data.search(inner) else ''))
        else:
            line = rest.split('\n')[0]
            words = len(re.findall(r'[A-Za-z_\\()\[\]]+', line.split('end:')[0]))
            forms.append(':%d%s' % (words, ' named-data' if named_data.search(line.split('end:')[0]) else ''))
    rows_out.append((kind, source, len(sites), ' '.join(forms)))
with io.open(out, 'w', encoding='utf-8', newline='\n') as handle:
    handle.write('kind\tsource\tsites\tforms\n')
    for item in rows_out:
        handle.write('\t'.join(str(x) for x in item) + '\n')
print('rows of the list: %d; rows with the receiver call: %d' % (len([r for r in rows if r]) - 1, len(rows_out)))
for kind in sorted(set(r[0] for r in rows_out)):
    print('  %-10s %d' % (kind, sum(1 for r in rows_out if r[0] == kind)))

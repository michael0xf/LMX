# extract_said.py (haiku, 24 December 2026): for each refusal row of a table (refused-635.tsv), the text the tool said as the driver joins it
# (tool.out and tool.err without the line `tool: exit N`, the lines joined by one space), beside the row's expected number and note.
# Usage: python3 -I -B extract_said.py <table tsv> <run folder> <out tsv>   (the table: case, file, entry, expected, note)
import os, sys
table, run, out = sys.argv[1], sys.argv[2], sys.argv[3]
rows = []
for line in open(table, encoding='utf-8'):
    f = line.rstrip('\n').split('\t')
    if len(f) < 5 or f[0].startswith('#') or not f[3].startswith('refused'):
        continue
    case, entry, expected, note = f[0], f[2], f[3], f[4]
    said_lines = []
    for name in ('tool.out', 'tool.err'):
        p = os.path.join(run, case, name)
        if os.path.exists(p):
            for l in open(p, encoding='utf-8', errors='replace'):
                if l.startswith('tool: exit') or not l.strip():
                    continue
                said_lines.append(l.rstrip('\n'))
    said = ' '.join(s.strip() for s in said_lines)
    rows.append((case, entry, expected, note, said))
with open(out, 'w', encoding='utf-8', newline='\n') as o:
    o.write('case\tentry\texpected\tnote\tsaid\n')
    for r in rows:
        o.write('\t'.join(x.replace('\t', ' ') for x in r) + '\n')
print('rows', len(rows))

# collect.py ROWS_DIR TABLE OUT: the answer of every case, from the row232 output (its `NAME exit N` line, the runner exit,
# and the first line that gives the refusal). Expectation from the table; match is yes, no or refused-as-expected. (mac-haiku)
import pathlib, re, sys
rows_dir = pathlib.Path(sys.argv[1]); table = pathlib.Path(sys.argv[2]); out = pathlib.Path(sys.argv[3])
lines = []
for raw in table.read_text(encoding='utf-8').splitlines():
    if not raw.strip() or raw.startswith('#'):
        continue
    cols = raw.split('\t')
    name, expected = cols[0], cols[3] if len(cols) > 3 else '-'
    f = rows_dir / (name + '.txt')
    if not f.exists():
        lines.append('%s\tnot run\t\t%s\tno' % (name, expected))
        continue
    text = f.read_text(encoding='utf-8', errors='replace').splitlines()
    exit_line = [l for l in text if re.search(r'\bexit \d+$', l) and not l.startswith('runner')]
    runner = [l for l in text if l.startswith('runner exit')]
    words = [l for l in text if l and not l.startswith('runner') and not re.search(r'\bexit \d+$', l)
             and ('refus' in l or 'not' in l or 'error' in l or 'a call' in l or 'declared' in l or 'branch' in l)]
    if exit_line:
        code = int(re.search(r'exit (\d+)$', exit_line[-1]).group(1))
        answer = 'exit %d' % code + (' | ' + words[0][:160] if words and code != 0 else '')
    else:
        code = None
        answer = 'tool: ' + (words[0][:160] if words else (text[0][:160] if text else '(no output)'))
    if expected == 'refused':
        match = 'refused-as-expected' if (code in (126, 11, 15, 4, 5, 9) or code is None) else 'no'
    elif expected.isdigit():
        match = 'yes' if code == int(expected) else 'no'
    else:
        match = '-'
    lines.append('%s\t%s\t%s\t%s' % (name, answer, expected, match))
out.write_text('# case\tanswer\texpected\tmatches\n' + '\n'.join(lines) + '\n', encoding='utf-8')
print('cases:', len(lines), '->', out)

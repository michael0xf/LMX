# split_why.py (haiku, 24 December 2026): from said-635.tsv, the reason words of each refusal (the text before its ` in Name\method`, without the
# trailer the tool prints after every refusal and the noise of its byte lines) and the place the tool names. Prints one line per row for review.
import re, sys
TRAIL = re.compile(r'\s*L1Unit prints the unit as the walk left it, without the methods the walk refused\s*')
NOISE = re.compile(r'tool: text: [^t]*?written\s*')
PLACE = re.compile(r' in ([A-Za-z_][A-Za-z0-9_]*(?:\\[A-Za-z_][A-Za-z0-9_]*)+)(?= |$)')
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8')][1:]
for case, entry, expected, note, said in rows:
    s = TRAIL.sub(' ', said)
    s = NOISE.sub(' ', s).replace('tool: ', ' ')
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'^/\S+\.lm2:\d+: ', '', s)
    m = None
    for m in PLACE.finditer(s):
        pass
    place = m.group(1) if m else ''
    why = s[:m.start()].strip() if m else s
    why = re.sub(r' (\+|:=|/|\*|n|0|-|\\)$', '', why).strip()
    print(f"{case} | {expected} | {note[:88]} | WHY: {why[:150]} | PLACE: {place}")

#!/usr/bin/env python3
# survey_climbs.py (helper, 29 December 2026): for each yes-row of finder's ROOT-CLIMBS-232 that is a PURE climb to the root (the loop condition is
# only `X != 0 && X\parent != 0` or `X\parent != 0`, the body `X := X\parent`, nothing else in the loop), print: the declaration line above the loop
# (`X :@KernelLmx EXPR`?), the loop and its body, and the method group's header (its first lines: the parameters that give the arena expression).
# It reads the base files of refs/opus/232r (passed as argv: the three *.lm2 copies) and the candidate list (climbs-yes.tsv). Writes to stdout only.
import re
import sys

CANDIDATES = sys.argv[1]
BASE = {'walk': sys.argv[2], 'unit': sys.argv[3], 'interpreter': sys.argv[4]}

LOOP_RE = re.compile(r'^(\s*)while: (.*)$')
PURE_COND = [
    re.compile(r'^(\w+) != 0 && \1\\parent != 0$'),
    re.compile(r'^(\w+)\\parent != 0$'),
]


def load(path):
    return open(path, encoding='utf-8', errors='replace').read().replace('\r\n', '\n').split('\n')


def header_of(lines, loop_index, group):
    # the nearest line above the loop that names the method group (`group:` at its indentation)
    pat = re.compile(r'^(\s*)' + re.escape(group) + r':\s*$')
    for k in range(loop_index, -1, -1):
        m = pat.match(lines[k])
        if m:
            return k
    return -1


rows = [r.rstrip('\n').split('\t') for r in open(CANDIDATES, encoding='utf-8')]
for row in rows:
    f, ln, meth, txt, asked = row[0], int(row[1]), row[2], row[3], row[4]
    lines = load(BASE[f])
    i = ln - 1
    loop = lines[i]
    m = LOOP_RE.match(loop)
    if not m:
        print(f'SKIP {f}:{ln} not a while line: {loop.strip()[:80]}')
        continue
    cond = m.group(2).strip()
    var = None
    pure = False
    for p in PURE_COND:
        mm = p.match(cond)
        if mm:
            var = mm.group(1)
            pure = True
            break
    body = lines[i + 1].strip() if i + 1 < len(lines) else ''
    if not pure or body != f'{var} := {var}\\parent':
        print(f'NOT-PURE {f}:{ln} [{meth.split(chr(92))[-2]}] cond={cond[:110]} body={body[:60]}')
        continue
    # the declaration of the climbing variable, the line above the loop (direct)
    decl = lines[i - 1].strip() if i >= 1 else ''
    gname = meth.split('\\')[-2]
    hk = header_of(lines, i, gname)
    print(f'PURE {f}:{ln} [{gname}] var={var}')
    print(f'   decl: {decl[:150]}')
    if hk >= 0:
        print(f'   header(line {hk + 1}): ' + ' | '.join(l.strip()[:60] for l in lines[hk:hk + 6]))
    else:
        print('   header: NOT FOUND')

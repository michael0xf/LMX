#!/usr/bin/env python3
"""hand-edit.py DUMP OUT (helper, 27 December 2026): the hand-written level-1 unit of the call-index check. DUMP is the level-1 text the tool
printed for callidx.lm2 (the C side). Its two temporaries `t := pick(...)` are taken out: read_temp takes the index of the call itself,
`(pick(...))[1]`, and write_temp writes `(pick(...))[0] := a + b`. Every other line is the tool's own text. Exactly two replacements are made."""
import sys

DUMP, OUT = sys.argv[1], sys.argv[2]
CALL = 'l_CallIndexC_pick_run_466bb8403939c510(@(((cast: (@int) buf\\storage))[0]))'
TEMP = '            t :@int 0'
ASSIGN = '            t := ' + CALL + ','
lines = open(DUMP, encoding='utf-8', newline='').read().split('\n')
out, i, done = [], 0, 0
while i < len(lines):
    if lines[i] == TEMP and i + 1 < len(lines) and lines[i + 1] == ASSIGN:
        nxt = lines[i + 2] if i + 2 < len(lines) else ''
        if nxt == '            r :int 0' and lines[i + 3] == '            r := t[1],':
            out += ['            r :int 0', '            r := (' + CALL + ')[1],']
            i += 4
            done += 1
            continue
        if nxt == '            t[0] := a + b,':
            out.append('            (' + CALL + ')[0] := a + b,')
            i += 3
            done += 1
            continue
        raise SystemExit(f'unexpected lines after the temporary at line {i + 1}: {nxt!r}')
    out.append(lines[i])
    i += 1
if done != 2:
    raise SystemExit(f'expected exactly two replacements, made {done}')
open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print(f'hand unit written: {OUT} ({len(out)} lines, {done} replacements)')

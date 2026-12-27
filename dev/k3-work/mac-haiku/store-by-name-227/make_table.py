#!/usr/bin/env python3
# make_table.py (mac-haiku, 27 December 2026): the store-by-name matrix in tables. It reads the rows that run_store.py printed (one
# TSV per run; a later file wins for the same program), checks them against EXPECTED.tsv and writes ROWS-<label>.tsv and
# TABLE-<label>.md here, with the verdicts by run_store.py's rules (the same function, copied).
#   python3 -B dev/k3-work/mac-haiku/store-by-name-227/make_table.py LABEL RUN1.tsv [RUN2.tsv ...]
# MT_FOLDER=<folder> selects another matrix folder (for example the step-by-name one, with its EXPECTED.tsv); the default is this one.
import collections
import os
import pathlib
import re
import sys

HERE = pathlib.Path(os.environ.get('MT_FOLDER', 'dev/k3-work/mac-haiku/store-by-name-227'))
EXP = {}
for line in (HERE / 'EXPECTED.tsv').read_text(encoding='utf-8').split('\n')[1:]:
    if line:
        name, value = line.split('\t')
        EXP[name] = int(value) if re.fullmatch(r'-?\d+', value) else value


def verdict(exp, kind, value, road):
    if exp == 'refusal/record':
        exp = 'refusal' if road == 'T' else 'record'
    if exp == 'record':
        return 'record'
    if kind == 'crash':
        return 'CRASH'
    if kind == 'error':
        return 'C не собрался' if road == 'T' else 'error'
    if isinstance(exp, int):
        if kind != 'answer':
            return 'no answer (words)'
        got = int(value)
        if got == exp:
            return 'ok'
        if road == 'T' and exp > 255 and got == exp % 256:
            return 'ok (exit code mod 256)'
        return 'WRONG'
    if kind == 'answer':
        return 'WRONG (silent)'
    return 'ok'


def load(path):
    out = {}
    for line in pathlib.Path(path).read_text(encoding='utf-8').split('\n')[1:]:
        if line:
            f = line.split('\t')
            out[f[0]] = f[2:6]
    return out


def cell(kind, value):
    text = value if kind == 'answer' else f'{kind}: {value}'
    return text.replace('|', '/')[:90]


label = sys.argv[1]
rows = {}
for path in sys.argv[2:]:
    rows.update(load(path))
missing = sorted(n for n in EXP if n not in rows)
if missing and not os.environ.get('MT_SKIP_MISSING'):
    sys.exit(f'missing rows: {missing}')
# MT_SKIP_MISSING=1 writes the programs that have rows and names the others in the note; MT_NOTE=<text> puts a note first in TABLE-<label>.md

tsv = ['program\texpected\ttranslator kind\ttranslator value\tinterpreter kind\tinterpreter value\tverdict translator\tverdict interpreter']
md = [os.environ['MT_NOTE'], ''] if os.environ.get('MT_NOTE') else []
if missing:
    md.append(f'Not run here ({len(missing)}): ' + ', '.join(missing))
    md.append('')
md += ['| program | expected | translator | verdict | interpreter | verdict |', '|---|---|---|---|---|---|']
counts = {'T': collections.Counter(), 'I': collections.Counter()}
for name in sorted(EXP):
    if name not in rows:
        continue
    ak, av, bk, bv = rows[name]
    vt = verdict(EXP[name], ak, av, 'T')
    vi = verdict(EXP[name], bk, bv, 'I')
    counts['T'][vt] += 1
    counts['I'][vi] += 1
    tsv.append('\t'.join([name, str(EXP[name]), ak, av.replace('\t', ' ')[:300], bk, bv.replace('\t', ' ')[:300], vt, vi]))
    md.append(f'| {name} | {EXP[name]} | {cell(ak, av)} | {vt} | {cell(bk, bv)} | {vi} |')

(HERE / f'ROWS-{label}.tsv').write_text('\n'.join(tsv) + '\n', encoding='utf-8', newline='\n')
(HERE / f'TABLE-{label}.md').write_text('\n'.join(md) + '\n', encoding='utf-8', newline='\n')
print(f'{label}: {len(EXP)} programs')
print('translator:', dict(counts['T']))
print('interpreter:', dict(counts['I']))

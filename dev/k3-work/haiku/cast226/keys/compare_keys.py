#!/usr/bin/env python3
# compare_keys.py OLD NEW (haiku, 26 Dec 2026): the case programs run by keys_run.py with the old tool and the new one: exit codes, C-door rows,
# and the number of C lines that differ (diff of bin/lmx.c). A row that is the same in both is the same key.
import difflib
import re
import sys
from pathlib import Path

OLD = Path(sys.argv[1])
NEW = Path(sys.argv[2])
ROW = re.compile(r'\{"([^"]+)", "([^"]*)", ')


def rows_of(c_file):
    if not c_file.exists():
        return None
    for line in c_file.read_text(encoding='utf-8', errors='replace').splitlines():
        if 'lm_program_c_rows[' in line:
            return ROW.findall(line)
    return []


def rc_of(folder):
    f = folder / 'rc'
    return f.read_text(encoding='utf-8', errors='replace').splitlines()[0] if f.exists() else '-'


names = sorted({p.name for p in OLD.iterdir() if p.is_dir()} | {p.name for p in NEW.iterdir() if p.is_dir()})
for name in names:
    o, n = OLD / name, NEW / name
    ro, rn = rows_of(o / 'bin' / 'lmx.c'), rows_of(n / 'bin' / 'lmx.c')
    co = (o / 'bin' / 'lmx.c').read_text(encoding='utf-8', errors='replace').splitlines() if (o / 'bin' / 'lmx.c').exists() else []
    cn = (n / 'bin' / 'lmx.c').read_text(encoding='utf-8', errors='replace').splitlines() if (n / 'bin' / 'lmx.c').exists() else []
    diff_lines = sum(1 for d in difflib.unified_diff(co, cn, lineterm='', n=0) if d[:1] in '+-' and d[:3] not in ('+++', '---'))
    print(f'{name}\trc old {rc_of(o)} new {rc_of(n)}\trows same: {ro == rn}\tC lines differing: {diff_lines}')
    print(f'   old rows: {ro}')
    print(f'   new rows: {rn}')

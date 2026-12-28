#!/bin/sh
# prep229.sh (finder, 28 December 2026): the table of the 84 programs of RUN-LIST-229 for the acceptance (opus's instruction, 28 Dec).
# Run in WSL. Without --run it only builds the copy and the table; with --run it starts the acceptance (one room place) once the tool is ready.
#   sh prep229.sh            build /tmp/k3-finder-t229 (or DST) and its table
#   sh prep229.sh --run      the same, then the acceptance through room_wsl.sh
# Environment: DST (default /tmp/k3-finder-t229), SRC (default /tmp/k3-tree-opus-t229d), TOOL, REPO (default /mnt/c/Nyasha_Planet/LMX).
# DIRECT row: book229_<prog> | book229_<prog>.lm2 | Probe\run | expected | rank ...
# LETTER row: book229_<prog>_letter | book229_<prog>_letter.lm2 | - | expected | rank ... LETTER (the driver of canonical_lazy_branch_letter.lm2 from its BookDriver: line to the end, appended).
# Expected: a whole number is written as it is; a word expectation is written as 0 (the words come out all the same).
set -eu
REPO="${REPO:-/mnt/c/Nyasha_Planet/LMX}"
SRC="${SRC:-/tmp/k3-tree-opus-t229d}"
DST="${DST:-/tmp/k3-finder-t229}"
TOOL="${TOOL:-/tmp/k3-coder-fast-t229d/generations/tool-gcc/lmx}"
LIST="$REPO/dev/k3-work/finder/RUN-LIST-229.tsv"
BOOKS="$REPO/dev/k3-work/astra-web/books"
RUN=0
[ "${1:-}" = "--run" ] && RUN=1
if [ "$RUN" = 1 ] && [ ! -x "$TOOL" ]; then
  echo "prep229: the tool is not ready: $TOOL. Nothing was run." >&2
  exit 2
fi
if [ ! -d "$DST" ]; then
  cp -r "$SRC" "$DST"
fi
TESTS="$DST/lmx-dev/kernel-3/tests"
DRIVER="$DST/lmx-dev/kernel-3/programs/canonical_lazy_branch_letter.lm2"
TABLE="$DST/finder-229.tsv"
mkdir -p "$TESTS"
python3 - "$LIST" "$BOOKS" "$TESTS" "$DRIVER" "$TABLE" <<'PY'
import csv, sys, os
lst, books, tests, driver, table = sys.argv[1:6]
rows = list(csv.reader(open(lst, encoding='utf-8'), delimiter='\t'))
head, body = rows[0], rows[1:]
progs = {}
for r in body:
    if len(r) < 6:
        continue
    rank, road, prog, role, verdict, exp = r[0], r[1], r[2], r[3], r[4], r[5]
    progs.setdefault(prog, {'ranks': [], 'exp': exp})
    progs[prog]['ranks'].append(rank)
drv = open(driver, encoding='utf-8').read().split('\n')
start = next(i for i, l in enumerate(drv) if l.startswith('BookDriver:'))
driver_text = '\n'.join(drv[start:])
out = []
for prog, info in sorted(progs.items()):
    name = 'book229_' + prog.replace('/', '_').replace('.lm2', '')
    text = open(os.path.join(books, prog), encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
    with open(os.path.join(tests, name + '.lm2'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    with open(os.path.join(tests, name + '_letter.lm2'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text.rstrip('\n') + '\n\n' + driver_text.rstrip('\n') + '\n')
    e = info['exp'].strip()
    val = e if e.lstrip('-').isdigit() else '0'
    note = 'ranks ' + ','.join(info['ranks'])
    out.append([name, name + '.lm2', 'Probe\\run', val, 'DIRECT ' + note])
    out.append([name + '_letter', name + '_letter.lm2', '-', val, 'LETTER ' + note])
with open(table, 'w', encoding='utf-8', newline='\n') as f:
    f.write('name\tfile\tentry\texpected\tnote\n')
    for o in out:
        f.write('\t'.join(o) + '\n')
print('programs', len(progs), 'rows', len(out), 'table', table)
PY
if [ "$RUN" = 1 ]; then
  export LMX_KEEP=0 LMX_CASE_WAY=short
  bash "$REPO/tools/lmx_dev/room_wsl.sh" bash "$DST/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$DST" "$TOOL" /tmp/k3-coder-finder229 --jobs 3 --table "$TABLE"
fi

#!/bin/sh
# made-ancestor run (mac-haiku, 29 December 2026; opus's request). NOT RUN YET: it starts after mac's table 232, through the window,
# with mac's acceptance runner (dev/k3-work/mac/mac_acceptance.sh), one short translation per variant. The six programs of programs/
# go into the tests folder of the generation tree GEN (its sources/tests), the table has six cases (expected exit 0). A passed case keeps
# product/lmx.c; it is compiled with the Mac's TinyCC and run, and its stdout is read into RESULTS.tsv in this folder.
#   sh dev/k3-work/mac-haiku/made-ancestor/run-made-ancestor.sh [GEN] [OUT]
#   GEN: a generation folder with 3/lmx and sources/tests (default: build/mac-haiku/axcount/gen; the copy of f33 also works)
#   OUT: the out folder of the run, not there yet (default: build/mac-haiku/made-ancestor/run)
# Untested: the stdout capture and the letter road; check the first case by hand before the table is read.
ROOT=$(git rev-parse --show-toplevel) || exit 2
cd "$ROOT" || exit 2
HERE=dev/k3-work/mac-haiku/made-ancestor
GEN=${1:-build/mac-haiku/axcount/gen}
OUT=${2:-build/mac-haiku/made-ancestor/run}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
[ -x "$GEN/3/lmx" ] && [ -d "$GEN/sources/tests" ] || { echo "no generation with 3/lmx and sources/tests in $GEN"; exit 2; }
[ ! -e "$OUT" ] || { echo "the out folder is there already: $OUT"; exit 2; }
[ -x "$TCC" ] || { echo "no TinyCC at $TCC (set TCC=...)"; exit 2; }
# 1. the programs go into the tests of the tree
cp "$HERE"/programs/made_ancestor_n*.lm2 "$GEN/sources/tests/" || exit 2
# 2. the table of the six cases: the translator road (entry Probe\run) and the letter road (entry -)
TABLE=$OUT.cases.tsv
mkdir -p "$(dirname "$OUT")" || exit 2
printf '# case\ttest file\tentry\texpected exit\tnote\n' > "$TABLE"
for n in 1 75 750; do
  printf 'made_ancestor_n%s\tmade_ancestor_n%s.lm2\tProbe\\run\t0\tmade-ancestor, translator road (compiled Worker)\n' "$n" "$n" >> "$TABLE"
  printf 'made_ancestor_n%s_letter\tmade_ancestor_n%s_letter.lm2\t-\t0\tmade-ancestor, letter road (the same graph run by the interpreter)\n' "$n" "$n" >> "$TABLE"
done
# 3. one short translation per variant, through the window
python3 -I dev/k3-work/texts/window/window.py run --jobs 1 --minutes 30 --mib 900 "mac-haiku: made-ancestor, six cases" -- \
  sh dev/k3-work/mac/mac_acceptance.sh "$GEN" "$OUT" --table "$TABLE"
echo "acceptance exit: $?"
# 4. the passed cases: compile product/lmx.c with the Mac's TinyCC, run it, keep its stdout
for c in made_ancestor_n1 made_ancestor_n1_letter made_ancestor_n75 made_ancestor_n75_letter made_ancestor_n750 made_ancestor_n750_letter; do
  if [ ! -f "$OUT/$c/product/lmx.c" ]; then echo "no C for $c: not passed"; continue; fi
  "$TCC" -o "$OUT/$c/product/run" "$OUT/$c/product/lmx.c" -lm 2> "$OUT/$c/compile.err" || { echo "compile failed: $c"; continue; }
  "$OUT/$c/product/run" > "$OUT/$c/stdout.txt" 2> "$OUT/$c/stderr.txt"
  echo "$c: exit $? stdout $(wc -l < "$OUT/$c/stdout.txt" | tr -d ' ') lines"
done
# 5. RESULTS.tsv: N, road, thread, length, non-zero, zero, absent, named, f7 name, f7 value, arena bytes
python3 -B - "$OUT" "$HERE/RESULTS.tsv" <<'PY'
import pathlib, re, sys
out, dest = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
head = ['N', 'road', 'thread', 'length', 'nonzero', 'zero', 'absent', 'named', 'f_name', 'f_value', 'arena_bytes']
rows = ['\t'.join(head)]
for n in (1, 75, 750):
    for road, suffix in (('translator', ''), ('letter', '_letter')):
        case = 'made_ancestor_n%d%s' % (n, suffix)
        p = out / case / 'stdout.txt'
        text = p.read_text(encoding='utf-8', errors='replace') if p.exists() else ''
        blocks, cur = {}, None
        for line in text.splitlines():
            if line in ('reader', 'quiet'):
                cur = 'Worker' if line == 'reader' else 'Quiet'
                blocks[cur] = [''] * 8
                continue
            if cur is None:
                continue
            m = re.match(r'length (\d+), non-zero (\d+), zero (\d+), absent (\d+), named (\d+)', line)
            if m:
                blocks[cur][0:5] = list(m.groups())
            m = re.match(r'f(\d+) name (\S*) value (-?\d+), arena bytes (\d+)', line)
            if m:
                blocks[cur][5:8] = [m.group(2), m.group(3), m.group(4)]
        for thread in ('Worker', 'Quiet'):
            vals = blocks.get(thread, [''] * 8)
            rows.append('\t'.join([str(n), road, thread] + vals[0:5] + vals[5:8]))
dest.write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('RESULTS.tsv rows:', len(rows) - 1, '->', dest)
PY

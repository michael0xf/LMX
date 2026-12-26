#!/bin/sh
# steps.sh TOOL PROGRAM OUT [RUNS]: where one translation of a small program spends its instructions, its time and its memory.
#   TOOL     the binary of the tool, with lmx.c and lmx.lmx beside it (the short way: the recipe names no components)
#   PROGRAM  a program file (programs/fib.lm2)
#   OUT      a folder to make, under /tmp
#   RUNS     how many timed runs (9)
# What it runs:
#   1. the plain translation RUNS times under /usr/bin/time (wall, user, system, greatest resident set);
#   2. the same under valgrind --tool=callgrind with a dump at the return of every function of phases.txt: instructions between two returns;
#   3. the same under gdb RUNS times (phase_gdb.py): CPU time of the tool and its resident set at the same returns.
# Every product is compared with the first one: a measured run that writes another C is no measure.
# It writes OUT/joined.tsv: one row for each return, in the order of the run:
#   row, function, instructions since the row before, instructions from the start, least CPU ms, median CPU ms, VmRSS MiB, VmHWM MiB.
# A measurement only: nothing of the kernel is changed, and no time is to be trusted from a busy machine (the instructions are).
set -u
TOOL=${1:?}; PROGRAM=${2:?}; OUT=${3:?}; RUNS=${4:-9}
HERE=$(cd "$(dirname "$0")" && pwd)
[ -x "$TOOL" ] && [ -f "$PROGRAM" ] || { echo "no tool or no program"; exit 2; }
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/case" || exit 2
cp "$PROGRAM" "$OUT/case/program.lm2" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$OUT/case/recipe.lm2"
cd "$OUT/case" || exit 2
run() { rm -rf "$OUT/product" && mkdir "$OUT/product" && "$@" "$TOOL" recipe.lm2 "$OUT/case" program.lm2 "$OUT/product" > "$OUT/said" 2>&1; }
same() { cmp -s "$OUT/plain/lmx.c" "$OUT/product/lmx.c" && cmp -s "$OUT/plain/lmx.lmx" "$OUT/product/lmx.lmx" || { echo "DIFFERENT PRODUCT under: $1"; exit 1; }; }
run env || { cat "$OUT/said"; echo "the tool refused the program"; exit 2; }
cp -R "$OUT/product" "$OUT/plain"
i=0; : > "$OUT/time.txt"
while [ $i -lt "$RUNS" ]; do
    run /usr/bin/time -f "%e %U %S %M" -o "$OUT/time.one"; same time; cat "$OUT/time.one" >> "$OUT/time.txt"; i=$((i+1))
done
dumps=$(sed 's/.*/--dump-after=&/' "$HERE/phases.txt" | tr '\n' ' ')
mkdir "$OUT/cg"
run valgrind --tool=callgrind --callgrind-out-file="$OUT/cg/out" $dumps; same callgrind
i=1
while [ $i -le "$RUNS" ]; do
    CF4_PHASES="$HERE/phases.txt" CF4_LOG="$OUT/gdb$i.tsv" run gdb -q -batch -x "$HERE/phase_gdb.py" --args; same gdb; i=$((i+1))
done
# the dumps in their order: out.1 … out.N, then out; each says its trigger and the instructions since the dump before
for f in $(ls "$OUT/cg" | grep '^out\.[0-9]*$' | sort -t. -k2,2n) out; do
    awk -v OFS='\t' '/^desc: Trigger:/ { t = $3; sub(/^--dump-after=/, "", t) } /^totals:/ || /^summary:/ { n = $2 } END { if (t !~ /^l_/) t = "END"; print t, n }' "$OUT/cg/$f"
done > "$OUT/cg.tsv"
# the returns of the gdb runs, in their order (a method that calls itself returns twice in a row and is dumped once: the second return stands)
for g in "$OUT"/gdb*.tsv; do
    awk -F'\t' -v OFS='\t' '$1 == "leave" { if (n && name[n] == $2 && $2 ~ /methods_declarations/) n--; n++; name[n] = $2; cpu[n] = $4; rss[n] = $5; hwm[n] = $6 }
        $1 == "enter" && $2 == "main" { start = $4 }
        END { for (i = 1; i <= n; i++) print name[i], cpu[i] - (i > 1 ? cpu[i-1] : start), rss[i], hwm[i]; print "END", 0, rss[n], hwm[n] }' "$g" > "$g.rows"
done
awk -F'\t' -v OFS='\t' '
    FILENAME ~ /cg\.tsv$/ { rows++; fn[rows] = $1; ir[rows] = $2; next }
    FNR == 1 { runs++ }
    { if ($1 != fn[FNR]) { print "the order of the returns differs at row " FNR ": " $1 " and " fn[FNR] > "/dev/stderr"; bad = 1 }
      ms[FNR, runs] = $2 / 1000000; if (runs == 1) { rss[FNR] = $3; hwm[FNR] = $4 } }
    END { if (bad) exit 1
      print "row", "function", "instructions", "from the start", "CPU ms, least", "CPU ms, median", "VmRSS MiB", "VmHWM MiB"
      for (r = 1; r <= rows; r++) {
        for (i = 1; i <= runs; i++) v[i] = ms[r, i]
        for (i = 2; i <= runs; i++) { x = v[i]; for (j = i - 1; j >= 1 && v[j] > x; j--) v[j+1] = v[j]; v[j+1] = x }
        sum += ir[r]; name = fn[r]; sub(/^l_/, "", name); sub(/_[0-9a-f]+$/, "", name)
        printf "%d\t%s\t%d\t%d\t%.1f\t%.1f\t%.1f\t%.1f\n", r, name, ir[r], sum, v[1], v[int((runs + 1) / 2)], rss[r] / 1024, hwm[r] / 1024 } }' "$OUT/cg.tsv" "$OUT"/gdb*.tsv.rows > "$OUT/joined.tsv" || exit 1
sort -n "$OUT/time.txt" | awk '{ printf "plain run %d: %s s wall, %s user, %s system, greatest resident set %.1f MiB\n", NR, $1, $2, $3, $4 / 1024 }'
echo "written: $OUT/joined.tsv ($(($(wc -l < "$OUT/joined.tsv") - 1)) rows)"

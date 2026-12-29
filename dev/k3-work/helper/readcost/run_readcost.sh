#!/bin/sh
# run_readcost.sh (helper, 29 December 2026; speed's READ-COST-72). readcost.c is built with gcc -O1 and with the project's TinyCC of the WSL build
# ($HOME/.local/opt/lmx-tcc-jammy, the one the acceptance harness uses), both with -pthread, for the variants 0 (baseline), 1 (a: today's climb), 2 (b: file-scope
# base), 3 (c: __thread base; gcc only, TinyCC 0.9.27 rejects __thread), 4 (d: Thread\ref_lmx\current() through pthread_getspecific, as the 232 kernel has it).
# Callgrind instructions for N = 200000 and N = 400000 iterations; per iteration = (Ir(400000) - Ir(200000)) / 200000; read cost = the variant's
# per-iteration minus the baseline's, for the same compiler. A build that fails is written as n/a. Output: a table on stdout and in $W/results.tsv;
# the raw counts in $W/raw.tsv. Nothing outside $W is written.
set -u
SRC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/readcost/readcost.c
W=/tmp/k3-helper-readcost
TCC="$HOME/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc"
TCCLIB="$HOME/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc"
rm -rf "$W"
mkdir -p "$W" || exit 2
RAW="$W/raw.tsv"
: > "$RAW"
for cc in gcc tcc; do
  for v in 0 1 2 3 4; do
    B="$W/$cc-v$v"
    if [ "$cc" = gcc ]; then
      gcc -O1 -pthread -DVARIANT=$v -o "$B" "$SRC" 2> "$W/$cc-v$v.build.err" || { echo "build failed: $cc $v (see $W/$cc-v$v.build.err)"; continue; }
    else
      "$TCC" -pthread -B"$TCCLIB" -DVARIANT=$v -o "$B" "$SRC" 2> "$W/$cc-v$v.build.err" || { echo "build failed: $cc $v (see $W/$cc-v$v.build.err)"; continue; }
    fi
    for n in 200000 400000; do
      valgrind --tool=callgrind --callgrind-out-file="$B.$n.cg" "$B" $n > "$B.$n.out" 2> "$B.$n.err"
      ir=$(awk '/^summary:/ {print $2}' "$B.$n.cg")
      printf '%s\t%s\t%s\t%s\n' "$cc" "$v" "$n" "$ir" >> "$RAW"
    done
  done
done
RES="$W/results.tsv"
printf 'compiler\tvariant\tIr_200000\tIr_400000\tper_iteration\tread_only\n' > "$RES"
awk -F'\t' '
{ key = $1 SUBSEP $2; if ($3 == 200000) a[key] = $4; else b[key] = $4 }
END {
  ccs[1] = "gcc"; ccs[2] = "tcc";
  for (c = 1; c <= 2; c++) for (v = 0; v <= 4; v++) {
    k = ccs[c] SUBSEP v;
    if ((k in a) && (k in b)) per[k] = (b[k] - a[k]) / 200000;
  }
  for (c = 1; c <= 2; c++) for (v = 0; v <= 4; v++) {
    k = ccs[c] SUBSEP v; base = ccs[c] SUBSEP 0;
    if ((k in per) && (base in per)) {
      printf "%s\t%d\t%d\t%d\t%.2f\t%.2f\n", ccs[c], v, a[k], b[k], per[k], per[k] - per[base];
    } else {
      printf "%s\t%d\tn/a\tn/a\tn/a\tn/a\n", ccs[c], v;
    }
  }
}' "$RAW" >> "$RES"
cat "$RES"
echo "== readcost done $(date +%H:%M:%S)"

#!/bin/sh
# job_233g.sh (helper, 29 December 2026; fifth's probe «один ли порядок построения», the 233D tool): one room job, alone in its place. It copies fifth's build
# (/tmp/k3-fifth-v233g/b/3: lmx.c, lmx.lmx, lmx — fifth's files are only read), builds a copy with -g -O0 (no lmx.build in that folder: the flags are speed's
# gcc flags), checks that the stop symbol exists, and runs run_probe.sh twice (ASLR on) on the kernel's own text (lmx.lmx as the program). Outputs go to
# dev/k3-work/helper/graph-positions/run-233g/ (run1.tsv, run2.tsv, diff.txt, summary.txt; the raw gdb output in run1.raw and run2.raw).
set -u
SRC=/tmp/k3-fifth-v233g/b/3
W=/tmp/k3-helper-233g
GP=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-positions
OUT=$GP/run-233g
test -e "$OUT" && { echo "out exists: $OUT" >&2; exit 2; }
rm -rf "$W"; mkdir -p "$W/tool" "$W/src" || exit 2
cp "$SRC/lmx.c" "$SRC/lmx.lmx" "$W/tool/" || { echo "cannot copy fifth's build" >&2; exit 2; }
( cd "$W/tool" && gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm ) || { echo "gcc -g -O0 failed" >&2; exit 1; }
echo "stop symbol in the build: $(nm "$W/tool/lmx" | grep -c l_Splice_arena_root_text_size_table_count_to_int_held)"
echo "build: lmx.c $(sha256sum "$W/tool/lmx.c" | cut -c1-12), binary $(sha256sum "$W/tool/lmx" | cut -c1-12)"
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$W/src/recipe.lm2"
cp "$W/tool/lmx.lmx" "$W/src/program.lm2"
MODE=tool TOOL="$W/tool/lmx" OUT="$OUT" ARGS="$W/src/recipe.lm2 $W/src $W/src/program.lm2 ." sh "$GP/run_probe.sh"
echo "== job_233g done"

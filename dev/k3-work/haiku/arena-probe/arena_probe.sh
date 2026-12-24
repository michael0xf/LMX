#!/bin/bash
# arena_probe.sh (haiku, 24 December 2026): speed's question for f9373e0f9: in which arena the graph of a program lies when
# l_Printer_arena_place_field_3beeca4ea3bc28f8 runs, and in which thread. Copies of the product C of the join192 acceptance (j192b: data_rows,
# two_threads, post_named) and of the count's wrapper (running_answer, interpreted, run through the count's case_one.sh) get the probe of helper.c.
# Kernel untouched; each copy is compiled by TinyCC with the acceptance driver's flags (the wrapper with build_wrapper_wsl.sh's) and run with the
# case's environment.
set -u
TREE=/tmp/k3-haiku-tree-f9373e0f9
TOOLDIR=/tmp/k3-haiku-tool-f9373e0f9
ACC=/tmp/k3-coder-fast-j192b/generations/acceptance
WRAPC=/tmp/k3-haiku-count-j192/wrapper/product/lmx.c
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/arena-probe
COUNT=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run
O=/tmp/k3-haiku-arena
P=/tmp/k3-haiku-arena-probe
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
SJ=$TREE/third_party/sljit/sljit_src
DN=$TREE/third_party/lmx_c99_compact/vendor/decnumber
mkdir -p "$O" || exit 2
MODS=$(cd "$TREE" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
for n in data_rows two_threads post_named; do
  mkdir -p "$O/$n" && python3 -I -B "$HERE/instrument.py" "$ACC/$n/product/lmx.c" "$O/$n/lmx.c" "$HERE/helper.c" || echo "instrument $n failed"
done
mkdir -p "$O/wrapper" && python3 -I -B "$HERE/instrument.py" "$WRAPC" "$O/wrapper/lmx.c" "$HERE/helper.c" || echo "instrument wrapper failed"
. "$TREE/tools/lmx_dev/target_row.sh"
export LMX_LIBRARIES="$TREE/third_party/lmx_c99_compact/vendor"
for n in data_rows two_threads post_named; do
  lmx_target "$TOOLDIR/lmx.build" "$ATOMIC"
  [ -d "$LMX_LIBRARIES/decnumber" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/decnumber"
  [ -d "$LMX_LIBRARIES/sqlite3" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/sqlite3"
  ( cd "$O/$n" && ulimit -v 1241088 && timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o lmx lmx.c $LMX_CSOURCES $LIBS > compile.out 2>&1 ); echo "compile $n: exit $? $(grep -m1 -v '^[[:space:]]*$' "$O/$n/compile.out" | cut -c1-140)"
done
( cd "$O/wrapper" && ulimit -v 1241088 && timeout 300 "$TCC" -B"$TCC_LIBDIR" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -I"$SJ" -I"$DN" -o acceptance-run lmx.c "$ATOMIC" -lm > compile.out 2>&1 ); echo "compile wrapper: exit $? $(grep -m1 -v '^[[:space:]]*$' "$O/wrapper/compile.out" | cut -c1-140)"
for n in data_rows two_threads post_named; do
  mkdir -p "$O/run-$n"
  ( cd "$TREE" && ulimit -v 1241088 && env LMX_KERNEL_TEST_ROOT="$TREE" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE="$n" LMX_KERNEL_TEST_OUT="$O/run-$n" timeout 120 "$O/$n/lmx" > "$O/$n.out" 2> "$O/$n.err" ); echo "run $n: exit $?"
done
mkdir -p "$P/wrapper/product" "$P/full" || exit 2
ln -sfn /tmp/k3-haiku-count-j192/gen "$P/gen"
cp /tmp/k3-haiku-count-j192/population.tsv "$P/population.tsv"
cp /tmp/k3-haiku-count-j192/kernel-id "$P/kernel-id"
cp "$O/wrapper/acceptance-run" "$P/wrapper/product/acceptance-run" || echo "wrapper copy failed"
bash "$COUNT/case_one.sh" "$P" "$TREE" 277
echo "ARENA-PROBE-END $(date +%H:%M:%S)"

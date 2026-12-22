#!/bin/bash
# Run inside WSL: a bounds check of native cases by TinyCC -b (a read or write outside a live block of malloc, and in freed memory, stops the run).
# usage: bash bounds_check_wsl.sh TREE ACC OUT case...   TREE the checkout, ACC the out folder of acceptance_by_tool_wsl.sh on it (its <case>/product/lmx.c), OUT new
T=$1; ACC=$2; OUT=$3; shift 3
TC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
. "$(cd "$(dirname "$0")" && pwd)/target_row.sh"
M=$(cd $T && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
mkdir -p $OUT || exit 2
for c in "$@"; do
    d=$OUT/$c; mkdir -p $d; cp $ACC/$c/product/lmx.c $ACC/$c/product/lmx.lmx $d/
    lmx_target $ACC/$c/product/lmx.build /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
    $TC/bin/tcc -B$TC/lib/x86_64-linux-gnu/tcc -g -b $CFLAGS -o $d/lmx $d/lmx.c $LIBS > $d/compile.out 2>&1 || { echo "$c: not compiled"; head -3 $d/compile.out; continue; }
    ( cd $T && LMX_KERNEL_TEST_ROOT=$T LMX_KERNEL_TEST_MODULES="$M" LMX_KERNEL_TEST_CASE=$c timeout 600 $d/lmx > $d/run.out 2>&1 ); code=$?
    echo "$c: exit $code, BCHECK $(grep -ac 'BCHECK:' $d/run.out)"
    grep -a -A6 'BCHECK:' $d/run.out | head -8 | cut -c1-200 | grep -av ZZZZ
done

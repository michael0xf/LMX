#!/bin/bash
# run_probe.sh (haiku, 23 December 2026): the six programs of this folder, one at a time, through the shared translator on a root
# of the shared commit. For each: the case prepared as prepare_case.sh does, the translation (exit and first words), the build with
# the pinned TinyCC for Linux, the run (exit), and the lmx.c compared with the control's (p_Plain) outside the program's own
# functions (lines that do not name l_Case_). Usage: run_probe.sh <root> <shared translator> <out folder>
set -u
ROOT=$1
TOOL=$2
OUT=$3
PD=$(cd "$(dirname "$0")" && pwd)
K3=$ROOT/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
mkdir -p "$OUT"
for f in ${NAMES:-p_Plain p_LowerText p_KernelLmx p_NeedTable p_WriterForm p_declared_only}; do
    D=$OUT/$f
    rm -rf "$D"
    mkdir -p "$D/src/product"
    if ! sh "$ROOT/tools/lmx_dev/prepare_case.sh" "$K3" "$D/src" "$PD/$f.lm2" 'Case\run' > "$D/prep.out" 2>&1; then
        echo "$f PREPARE refused: $(head -n 1 "$D/prep.out" | cut -c1-200)"
        continue
    fi
    ( cd "$D/src" && ulimit -v $((1212 * 1024)) && timeout 900 "$TOOL" "$D/src/recipe.lm2" "$D/src" "$D/src/program.lm2" "$D/src/product" ) > "$D/tool.out" 2> "$D/tool.err"
    TE=$?
    if [ "$TE" -ne 0 ]; then
        echo "$f TRANSLATE exit $TE: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^[[:space:]]*$' | head -n 3 | tr '\n' ' ' | cut -c1-300)"
        continue
    fi
    ( cd "$D/src/product" && ulimit -v $((1212 * 1024)) && "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o probe lmx.c "$AT" ) > "$D/build.out" 2>&1
    BE=$?
    if [ "$BE" -ne 0 ]; then
        echo "$f TRANSLATE 0, BUILD exit $BE: $(head -n 2 "$D/build.out" | tr '\n' ' ' | cut -c1-200)"
        continue
    fi
    cp "$D/src/product/lmx.lmx" "$D/src/product/probe.lmx"
    ( cd "$D/src/product" && ulimit -v $((1212 * 1024)) && timeout 120 ./probe ) > "$D/run.out" 2> "$D/run.err"
    RE=$?
    echo "$f TRANSLATE 0, BUILD 0, RUN exit $RE $(head -n 1 "$D/run.err" | cut -c1-160)"
done
# the C of the kernel's own methods against the control's, outside the program's functions
CTRL=$OUT/p_Plain/src/product/lmx.c
for f in p_LowerText p_KernelLmx p_NeedTable p_WriterForm p_declared_only; do
    C=$OUT/$f/src/product/lmx.c
    if [ -f "$C" ] && [ -f "$CTRL" ]; then
        n=$(diff "$CTRL" "$C" | grep -c '^[<>]')
        m=$(diff "$CTRL" "$C" | grep '^[<>]' | grep -v 'l_Case_' | grep -c .)
        echo "$f C vs control: differing lines $n, outside the program's functions $m"
        diff "$CTRL" "$C" | grep '^[<>]' | grep -v 'l_Case_' | head -n 3 | cut -c1-200
    else
        echo "$f C vs control: no C to compare"
    fi
done

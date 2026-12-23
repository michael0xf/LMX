#!/bin/bash
# run_jump.sh (haiku, 23 December 2026): setjmp_door.lm2 through the shared translator of a root, prepared as prepare_case.sh does
# (entry Case\run), translated (exit and words), built with the pinned TinyCC for Linux, and run. The run's exit is the value of
# Case\run: 42 is the expected one (the landing ran, the statement after the deep call did not run).
# Usage: run_jump.sh <root (lmx-dev/kernel-3 and tools/lmx_dev of one tree)> <translator binary (with its .lmx beside it)> <out folder>
set -u
ROOT=$1
TOOL=$2
OUT=$3
PD=$(cd "$(dirname "$0")" && pwd)
K3=$ROOT/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
D=$OUT/setjmp_door
rm -rf "$D"
mkdir -p "$D/src/product"
if ! sh "$ROOT/tools/lmx_dev/prepare_case.sh" "$K3" "$D/src" "$PD/setjmp_door.lm2" 'Case\run' > "$D/prep.out" 2>&1; then
    echo "PREPARE refused: $(head -n 1 "$D/prep.out" | cut -c1-240)"
    exit 0
fi
( cd "$D/src" && ulimit -v $((1212 * 1024)) && timeout 900 "$TOOL" "$D/src/recipe.lm2" "$D/src" "$D/src/program.lm2" "$D/src/product" ) > "$D/tool.out" 2> "$D/tool.err"
TE=$?
if [ "$TE" -ne 0 ]; then
    echo "TRANSLATE exit $TE: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^[[:space:]]*$' | head -n 3 | tr '\n' ' ' | cut -c1-400)"
    exit 0
fi
( cd "$D/src/product" && ulimit -v $((1212 * 1024)) && "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o setjmp_door lmx.c "$AT" ) > "$D/build.out" 2>&1
BE=$?
if [ "$BE" -ne 0 ]; then
    echo "TRANSLATE 0, BUILD exit $BE: $(head -n 3 "$D/build.out" | tr '\n' ' ' | cut -c1-300)"
    exit 0
fi
cp "$D/src/product/lmx.lmx" "$D/src/product/setjmp_door.lmx"
( cd "$D/src/product" && timeout 60 ./setjmp_door > "$D/run.out" 2>&1 )
RE=$?
echo "TRANSLATE 0, BUILD 0, RUN exit $RE  [$D/src/product]"

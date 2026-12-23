#!/bin/bash
# run_routes.sh (haiku, 23 December 2026): every program under routes/ (g1..g4), one at a time, through the shared translator on a
# root of the shared commit: the case prepared as prepare_case.sh does (entry Case\run), the translation (exit and first words),
# the build with the pinned TinyCC for Linux, and the run (exit). One line per program; the full outputs stay in <out>/<name>/.
# Usage: run_routes.sh <root> <shared translator> <out folder>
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
cd "$PD" || exit 2
find g1 g2 g3 g4 -name '*.lm2' 2>/dev/null | sort | while read -r rel; do
    name=$(echo "$rel" | tr '/' '_' | sed 's/\.lm2$//')
    D=$OUT/$name
    rm -rf "$D"
    mkdir -p "$D/src/product"
    if ! sh "$ROOT/tools/lmx_dev/prepare_case.sh" "$K3" "$D/src" "$PD/$rel" 'Case\run' > "$D/prep.out" 2>&1; then
        echo "$name | PREPARE refused: $(head -n 1 "$D/prep.out" | cut -c1-160)"
        continue
    fi
    ( cd "$D/src" && ulimit -v $((1212 * 1024)) && timeout 900 "$TOOL" "$D/src/recipe.lm2" "$D/src" "$D/src/program.lm2" "$D/src/product" ) > "$D/tool.out" 2> "$D/tool.err"
    TE=$?
    if [ "$TE" -ne 0 ]; then
        echo "$name | TRANSLATE exit $TE | $(cat "$D/tool.out" "$D/tool.err" | grep -v '^[[:space:]]*$' | head -n 2 | tr '\n' ' ' | cut -c1-200)"
        continue
    fi
    ( cd "$D/src/product" && ulimit -v $((1212 * 1024)) && "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o probe lmx.c "$AT" ) > "$D/build.out" 2>&1
    BE=$?
    if [ "$BE" -ne 0 ]; then
        echo "$name | TRANSLATE 0 | BUILD exit $BE | $(head -n 2 "$D/build.out" | tr '\n' ' ' | cut -c1-160)"
        continue
    fi
    cp "$D/src/product/lmx.lmx" "$D/src/product/probe.lmx"
    ( cd "$D/src/product" && ulimit -v $((1212 * 1024)) && timeout 120 ./probe ) > "$D/run.out" 2> "$D/run.err"
    RE=$?
    echo "$name | TRANSLATE 0 | BUILD 0 | RUN exit $RE | $(head -n 1 "$D/run.err" | cut -c1-120)"
done
echo ROUTES-DONE

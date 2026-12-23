#!/bin/bash
# build_measure.sh (haiku, 23 December 2026): the ten measurement programs of this folder, one at a time: prepared as prepare_case.sh
# does (entry Case\run), translated by the shared translator, built with the pinned TinyCC for Linux, and the program text copied beside
# the binary (name.lmx). No timing here: timing is only in the quiet window. Usage: build_measure.sh <root> <translator> <out folder>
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
for f in m_001_check m_001_nocheck m_002_check m_002_nocheck m_004_check m_004_nocheck m_016_check m_016_nocheck m_256_check m_256_nocheck; do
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
        echo "$f TRANSLATE exit $TE: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^[[:space:]]*$' | head -n 2 | tr '\n' ' ' | cut -c1-240)"
        continue
    fi
    ( cd "$D/src/product" && ulimit -v $((1212 * 1024)) && "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$f" lmx.c "$AT" ) > "$D/build.out" 2>&1
    BE=$?
    if [ "$BE" -ne 0 ]; then
        echo "$f TRANSLATE 0, BUILD exit $BE: $(head -n 2 "$D/build.out" | tr '\n' ' ' | cut -c1-200)"
        continue
    fi
    cp "$D/src/product/lmx.lmx" "$D/src/product/$f.lmx"
    echo "$f TRANSLATE 0, BUILD 0, binary $D/src/product/$f"
done
echo BUILD-DONE

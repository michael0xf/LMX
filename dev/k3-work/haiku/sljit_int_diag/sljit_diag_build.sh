#!/bin/bash
# sljit_diag_build.sh (haiku, 23 December 2026, for sonnet's question on sljit_int 102): a test of the sljit_int kind with the L1 text of its probe
# printed before the checks, translated by the be50 tree's generation-3 tool; built for Linux (pinned TinyCC, the sljit flags of the Linux run) and
# for win32 (pinned TinyCC, cross). Usage: sljit_diag_build.sh <test file inside the tree's tests folder, a WSL path> <out folder, not there yet> [<Windows folder>]
set -u
TEST=$1
OUT=$2
WINDIR=${3:-}
TREE=/tmp/k3-haiku-be50/tree
SLJIT=/tmp/k3-haiku-be50-third/third_party/sljit/sljit_src
TOOL=/tmp/k3-coder-fast-haiku-be50/generations/b/3/lmx
WTCC=/home/mtk/.local/opt/lmx-tcc-win32
LTCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 2; }
mkdir -p "$OUT/src" "$OUT/product" || exit 2
LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$OUT/src" "$TEST" 'SljitInt\run' > "$OUT/prepare.out" 2>&1 || { echo "prepare failed"; head -n 2 "$OUT/prepare.out"; exit 2; }
( cd "$OUT/product" && timeout 1200 "$TOOL" "$OUT/src/recipe.lm2" "$OUT/src" "$OUT/src/program.lm2" "$OUT/product" > run.out 2> run.err ); c=$?
echo "translate exit $c"
[ "$c" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { echo "no C"; exit 2; }
( cd "$OUT/product" && $LTCC -B"$LIBDIR" -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -I"$SLJIT" -pthread -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o lmx lmx.c "$ATOMIC" ) > "$OUT/linux.build.out" 2>&1; echo "linux build exit $?"
( cd "$WTCC" && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib -I "$SLJIT" -o "$OUT/product/lmx.exe" "$OUT/product/lmx.c" ) > "$OUT/wbuild.out" 2>&1; echo "win32 build exit $?"
if [ -n "$WINDIR" ]; then mkdir -p "$WINDIR" && cp "$OUT/product/lmx.exe" "$OUT/product/lmx.lmx" "$WINDIR/" && echo "copied to $WINDIR"; fi
echo "SLJIT-DIAG-BUILD-END"

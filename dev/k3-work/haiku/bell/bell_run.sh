#!/bin/bash
# bell_run.sh (haiku, 23 December 2026, for speed's bell on Windows): tests/bell.lm2 of the bell tree (/tmp/k3-bell/tree, from main fd82aa407 with
# speed's platform.lm2) prepared with the tree's prepare_case.sh, translated by the tree's generation-3 tool, built for Linux (the product's
# flags) and for Windows (the pinned win32 TinyCC, cross from WSL), and the Linux program run once. The Windows program and its text are copied
# to the given Windows folder for the run on Windows (run_win.ps1). Use it through the room: bash tools/lmx_dev/room_wsl.sh bash <this>.
# Usage: bell_run.sh <out folder, not there yet> <Windows folder for lmx.exe and lmx.lmx (a /mnt/c path)>
set -u
TREE=/tmp/k3-bell/tree
TOOL=/tmp/k3-coder-fast-bell/generations/b/3/lmx
OUT=$1
WINDIR=$2
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
WTCC=/home/mtk/.local/opt/lmx-tcc-win32/x86_64-win32-tcc
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/src" "$OUT/product" "$WINDIR" || exit 2
LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$OUT/src" "$TREE/lmx-dev/kernel-3/tests/bell.lm2" "BellCheck\run" > "$OUT/prepare.out" 2>&1 || { echo "not prepared: $(head -n 3 "$OUT/prepare.out" | cut -c1-200)"; exit 2; }
( cd "$OUT/product" && timeout 1200 "$TOOL" "$OUT/src/recipe.lm2" "$OUT/src" "$OUT/src/program.lm2" "$OUT/product" > run.out 2> run.err ); c=$?
echo "translate exit $c, lmx.c $(test -f "$OUT/product/lmx.c" && echo yes || echo no)"
grep -v '^[[:space:]]*$' "$OUT/product/run.out" "$OUT/product/run.err" 2>/dev/null | head -n 3 | cut -c1-200
[ "$c" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { echo "no program"; exit 2; }
( cd "$OUT/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o prog lmx.c "$AT" ) || { echo "not built for Linux"; exit 2; }
cp "$OUT/product/lmx.lmx" "$OUT/product/prog.lmx"
( cd "$OUT/product" && timeout 300 ./prog > out.txt 2> err.txt ); p=$?
echo "Linux program exit $p; output: $(grep -v '^[[:space:]]*$' "$OUT/product/out.txt" | head -n 2 | tr '\n' '|' | cut -c1-200)"
( cd /home/mtk/.local/opt/lmx-tcc-win32 && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib -o "$OUT/product/lmx.exe" "$OUT/product/lmx.c" ) > "$OUT/wbuild.out" 2>&1; w=$?
echo "win32 build exit $w"
[ "$w" = 0 ] && cp "$OUT/product/lmx.exe" "$OUT/product/lmx.lmx" "$WINDIR/" && echo "copied to $WINDIR: $(ls "$WINDIR" | tr '\n' ' ')"
echo "BELL-RUN-END $p $w"

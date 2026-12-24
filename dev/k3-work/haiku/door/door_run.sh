#!/bin/bash
# door_run.sh (haiku, 23 December 2026, for mac-opus's text door): counts.lm2 (a program with its root line count_up\run() at column 0, so no
# entry) prepared with the tree's prepare_case.sh, translated by the tree's generation-3 tool (haiku-door), built for Linux and for Windows (the
# pinned win32 TinyCC, cross from WSL), then edges.py run with the Linux program (six rows, each PASS). The Windows program and its text are
# copied to the given Windows folder, for edges.py on Windows. Use it through the room: bash tools/lmx_dev/room_wsl.sh bash <this>.
# Usage: door_run.sh <out folder, not there yet> <Windows folder (a /mnt/c path)>
set -u
TREE=/tmp/k3-haiku-door/tree
TOOL=/tmp/k3-coder-fast-haiku-door/generations/b/3/lmx
EDGES=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/texts/door/programs/edges.py
PROG=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/texts/door/programs/counts.lm2
OUT=$1
WINDIR=$2
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
WTCC=/home/mtk/.local/opt/lmx-tcc-win32/x86_64-win32-tcc
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/src" "$OUT/product" "$WINDIR" || exit 2
LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$OUT/src" "$PROG" > "$OUT/prepare.out" 2>&1; pc=$?
echo "prepare exit $pc: $(head -n 2 "$OUT/prepare.out" | cut -c1-160)"
[ "$pc" = 0 ] || exit 2
( cd "$OUT/product" && timeout 1200 "$TOOL" "$OUT/src/recipe.lm2" "$OUT/src" "$OUT/src/program.lm2" "$OUT/product" > run.out 2> run.err ); c=$?
echo "translate exit $c, lmx.c $(test -f "$OUT/product/lmx.c" && echo yes || echo no)"
grep -v '^[[:space:]]*$' "$OUT/product/run.out" "$OUT/product/run.err" 2>/dev/null | head -n 4 | cut -c1-200
[ "$c" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { echo "no program"; exit 2; }
( cd "$OUT/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o prog lmx.c "$AT" ) || { echo "not built for Linux"; exit 2; }
cp "$OUT/product/lmx.lmx" "$OUT/product/prog.lmx"
echo "--- edges.py on Linux:"
( cd "$OUT" && timeout 900 python3 -I -B "$EDGES" "$OUT/product/prog" ) 2>&1 | cut -c1-240
echo "edges exit (Linux): ${PIPESTATUS[0]}"
( cd /home/mtk/.local/opt/lmx-tcc-win32 && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib -o "$OUT/product/lmx.exe" "$OUT/product/lmx.c" ) > "$OUT/wbuild.out" 2>&1; w=$?
echo "win32 build exit $w"
[ "$w" = 0 ] && cp "$OUT/product/lmx.exe" "$OUT/product/lmx.lmx" "$WINDIR/" && echo "copied to $WINDIR: $(ls "$WINDIR" | tr '\n' ' ')"
echo "DOOR-RUN-END $w"

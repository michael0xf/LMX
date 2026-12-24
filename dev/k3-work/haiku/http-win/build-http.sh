#!/bin/bash
# build-http.sh (haiku, 24 December 2026): the http check application of docs/com.mtk.map/http/app, translated by the shared tool (COMMIT 5fed73496),
# cross-compiled to win32 with the pinned win32 TinyCC (as build_win.sh does), with llhttp and dyad of third_party. Nothing under docs/ is written:
# the sources are copied into a new folder under /tmp. Prints what the compiler and the linker say; a build that does not finish names what is missing.
# Usage (WSL, from the root of the checkout as /mnt/c/Nyasha_Planet/LMX):  bash build-http.sh <new folder under /tmp>
set -u
ROOT=/mnt/c/Nyasha_Planet/LMX
APP=$ROOT/docs/com.mtk.map/http/app
OUT=${1:?new folder under /tmp}
[ -e "$OUT" ] && { echo "the folder exists: $OUT"; exit 2; }
VENDOR=$ROOT/third_party/lmx_c99_compact/vendor
TREE=/tmp/k3-haiku-tree-5fed73496
W32=/home/mtk/.local/opt/lmx-tcc-win32
mkdir -p "$OUT/src/modules" "$OUT/out" || exit 2
cp "$APP/http.lm2" "$APP/check/site.lm2" "$OUT/src/modules/" || exit 2
echo "== translate with the shared tool"
( cd "$OUT" && /home/mtk/k3-tool/lmx "$APP/check/recipe.lm2" "$OUT/src" "$APP/check/program.lm2" "$OUT/out" > "$OUT/tool.out" 2> "$OUT/tool.err" )
echo "tool exit $?"
[ -f "$OUT/out/lmx.c" ] || { echo "no lmx.c"; tail -n 5 "$OUT/tool.err"; exit 3; }
echo "lmx.c: $(wc -l < "$OUT/out/lmx.c") lines"
RECIPE_WIN=$(sed -n '/^ *win:[[:space:]]*$/,/^ *mac:[[:space:]]*$/ s/^ *switches: *"\(.*\)"[[:space:]]*$/\1/p' "$TREE/lmx-dev/kernel-3/recipe.lm2" | tr -d '\r' | head -n 1)
echo "win switches of the kernel recipe: $RECIPE_WIN"
INC="-I$VENDOR/llhttp/include -I$VENDOR/dyad/src"
echo "== compile and link for win32"
"$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" $INC $RECIPE_WIN \
  -o "$OUT/lmx.exe" "$OUT/out/lmx.c" "$VENDOR"/llhttp/src/*.c "$VENDOR/dyad/src/dyad.c" -lws2_32 > "$OUT/win.build.log" 2>&1
echo "win32 build exit $?"
echo "build log: $(wc -c < "$OUT/win.build.log") bytes"
head -n 20 "$OUT/win.build.log" | cut -c1-200
echo "BUILD-END $(date +%H:%M:%S)"

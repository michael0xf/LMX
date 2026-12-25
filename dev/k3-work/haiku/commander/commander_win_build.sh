#!/bin/sh
# commander_win_build.sh (haiku, 24 December 2026; mac-sonnet's check of the LMX Commander example, the Windows build from WSL): the same modules
# and program as commander_linux.sh, TARGET=win with the pinned win32 TinyCC (as the http app's win32 build), into build/haiku/commander-win of the
# checkout: generated output only, a new folder. The run on Windows is a separate step, under the Windows lock.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 2
OUT=build/haiku/commander-win
test ! -e "$OUT" || { echo "exists: $OUT"; exit 2; }
mkdir -p build/haiku || exit 2
W32="$HOME/.local/opt/lmx-tcc-win32"
TARGET=win CC="$W32/x86_64-win32-tcc -B$W32/rt -I$W32/include-tcc -I$W32/rt/include -I$W32/rt/include/winapi -L$W32/rt -L$W32/rt/lib" \
MODULES="docs/com.mtk.map/lmx_commander/document.lm2 docs/com.mtk.map/lmx_commander/list.lm2 docs/com.mtk.map/lmx_commander/examples/article.lm2 docs/com.mtk.map/lmx_commander/examples/service.lm2 docs/com.mtk.map/lmx_commander/examples/demo.lm2" \
PROGRAM=docs/com.mtk.map/lmx_commander/examples/program.lm2 \
sh docs/com.mtk.map/http/app/check/build.sh /home/mtk/k3-tool/lmx "$OUT" > build/haiku/commander-win.build.log 2>&1
BUILD=$?
echo "win build exit $BUILD"
tail -n 6 build/haiku/commander-win.build.log | cut -c1-240
ls -la "$OUT/product" 2>/dev/null | cut -c1-160
exit "$BUILD"

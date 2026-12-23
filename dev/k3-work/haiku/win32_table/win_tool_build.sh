#!/bin/bash
# win_tool_build.sh (haiku, 23 December 2026, for opus): the translator of the j156 run (generation 3: its own C, generations/b/3/lmx.c, and its
# text lmx.lmx) built for Windows by the pinned win32 TinyCC, so that the translation of a case can run on Windows itself.
# Usage: win_tool_build.sh <generation folder of the run (WSL path, with lmx.c and lmx.lmx)> <out folder (WSL path under the scratch, not there yet)>
# Output: <out>/lmx.exe and <out>/lmx.lmx (the text beside the executable, as the tool looks for it), build.out.
set -u
GEN=$1
OUT=$2
W32=/home/mtk/.local/opt/lmx-tcc-win32
[ -f "$GEN/lmx.c" ] && [ -f "$GEN/lmx.lmx" ] || { echo "no lmx.c or lmx.lmx in $GEN"; exit 2; }
[ -e "$OUT" ] && { echo "out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT" || exit 2
( cd "$GEN" && timeout 600 "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" -o "$OUT/lmx.exe" lmx.c ) > "$OUT/build.out" 2>&1
b=$?
cp "$GEN/lmx.lmx" "$OUT/lmx.lmx" || exit 2
echo "tool for Windows: build exit $b, lmx.exe $(stat -c %s "$OUT/lmx.exe" 2>/dev/null) bytes, last line: $(grep -v '^[[:space:]]*$' "$OUT/build.out" | tail -n 1 | cut -c1-160)"

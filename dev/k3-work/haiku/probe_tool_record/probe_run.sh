#!/bin/bash
# probe_run.sh (haiku, 23 December 2026, for fifth, slice 3 probe 1): one probe file, prepared and translated as the Linux acceptance does (the
# preparation of the checkout, the tool of the j156 run), built by the pinned TinyCC with the acceptance's flags, and run. Prints one line for the
# translation (translated, or refused with the tool's first line and its exit), the build, and the exit of the run.
# Usage: probe_run.sh <probe .lm2 (WSL path)> <entry, e.g. ProbeRecordModule\run> <out folder (WSL path, not there yet)>
set -u
FILE=$1
ENTRY=$2
OUT=$3
SRC=/tmp/k3-tree-opus-j156/lmx-dev/kernel-3
TOOL=/tmp/k3-coder-fast-j156/generations/b/3/lmx
PREP=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/sources" "$OUT/product" || exit 2
sh "$PREP" "$SRC" "$OUT/sources" "$FILE" "$ENTRY" > "$OUT/prepare.out" 2>&1 || { echo "PREPARE refused: $(head -n 1 "$OUT/prepare.out" | cut -c1-200)"; exit 2; }
( cd "$OUT/product" && timeout 900 "$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" ) > "$OUT/tool.out" 2> "$OUT/tool.err"
t=$?
if [ "$t" != 0 ] || [ ! -f "$OUT/product/lmx.c" ]; then
    echo "REFUSED by the tool, exit $t: $(cat "$OUT/tool.out" "$OUT/tool.err" | grep -v '^[[:space:]]*$' | head -n 1 | cut -c1-240)"
    exit 0
fi
echo "TRANSLATED, exit $t"
( cd "$OUT/product" && timeout 300 "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o lmx lmx.c "$AT" ) > "$OUT/compile.out" 2>&1 || { echo "TCC refused: $(grep -m1 -v '^[[:space:]]*$' "$OUT/compile.out" | cut -c1-200)"; exit 0; }
cp "$OUT/product/lmx.lmx" "$OUT/product/lmx.lmx.keep" 2>/dev/null
( cd "$OUT/product" && timeout 60 ./lmx > run.out 2> run.err ); r=$?
echo "BUILT; run exit $r (the value of the probe is the exit; expected 1)"
echo "run stdout last: $(tail -n 1 "$OUT/product/run.out" 2>/dev/null | cut -c1-160)"
echo "PROBE-RUN-END"

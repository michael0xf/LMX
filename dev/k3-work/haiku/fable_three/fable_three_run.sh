#!/bin/bash
# fable_three_run.sh (haiku, 23 December 2026, for fable_pc): one of the three programs, translated by the tool of the j156 run as it is (generation 3),
# on the kernel of the current main (git archive HEAD of lmx-dev/kernel-3, made once in /tmp/k3-fable3), prepared as the acceptance prepares a case
# (the entry is the root call), built by the pinned TinyCC for Linux with the acceptance's flags, and run. Prints: the translation outcome (translated, or
# refused with the tool's exit code and its first three lines), then the build outcome and the exit of the run.
# Usage: fable_three_run.sh <program .lm2 (WSL path)> <entry, e.g. Turns\run> <out folder (WSL path, not there yet)>
set -u
FILE=$1
ENTRY=$2
OUT=$3
KERNEL=/tmp/k3-fable3/kernel
TOOL=/tmp/k3-coder-fast-j156/generations/b/3/lmx
PREP=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
if [ ! -f "$KERNEL/kernel/tool.lm2" ]; then
    mkdir -p "$KERNEL" || exit 2
    git -C /mnt/c/Nyasha_Planet/LMX archive HEAD lmx-dev/kernel-3 | tar -x -C "$KERNEL" --strip-components=2 || exit 2
fi
[ -e "$OUT" ] && { echo "out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/sources" "$OUT/product" || exit 2
sh "$PREP" "$KERNEL" "$OUT/sources" "$FILE" "$ENTRY" > "$OUT/prepare.out" 2>&1 || { echo "PREPARE refused: $(grep -v '^[[:space:]]*$' "$OUT/prepare.out" | head -n 2 | tr '\n' ' ' | cut -c1-200)"; exit 2; }
( cd "$OUT/product" && timeout 900 "$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" ) > "$OUT/tool.out" 2> "$OUT/tool.err"
t=$?
if [ "$t" != 0 ] || [ ! -f "$OUT/product/lmx.c" ]; then
    echo "REFUSED by the tool, exit $t:"
    cat "$OUT/tool.out" "$OUT/tool.err" | grep -v '^[[:space:]]*$' | head -n 3 | cut -c1-240
    echo "FABLE-RUN-END"
    exit 0
fi
echo "TRANSLATED, exit $t"
( cd "$OUT/product" && timeout 300 "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o lmx lmx.c "$AT" ) > "$OUT/compile.out" 2>&1 || { echo "TCC refused: $(grep -m1 -v '^[[:space:]]*$' "$OUT/compile.out" | cut -c1-200)"; echo "FABLE-RUN-END"; exit 0; }
( cd "$OUT/product" && timeout 60 ./lmx > run.out 2> run.err ); r=$?
echo "BUILT; run exit $r"
echo "run stdout (last 3): $(tail -n 3 "$OUT/product/run.out" 2>/dev/null | tr '\n' '|' | cut -c1-200)"
echo "run stderr (last 3): $(tail -n 3 "$OUT/product/run.err" 2>/dev/null | tr '\n' '|' | cut -c1-200)"
echo "FABLE-RUN-END"

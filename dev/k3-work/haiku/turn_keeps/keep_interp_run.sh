#!/bin/bash
# keep_interp_run.sh (haiku, 23 December 2026, for fifth): the interpreter test of the two root cases (keep_interp.lm2, made by
# make_keep_interp.py), prepared with the tree's prepare_case.sh with the tree's own interpreter_check.lm2 beside it, translated by the tree's
# generation-3 tool, built with the Linux flags and run once. The check prints each program's value ("another value: N") or its refusal.
# Usage: keep_interp_run.sh <tree> <tool> <out folder, not there yet> <keep_interp.lm2>
set -u
TREE=$1
TOOL=$2
OUT=$3
FILE=$4
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/test" "$OUT/src" "$OUT/product" || exit 2
cp "$FILE" "$OUT/test/keep_interp.lm2" && cp "$TREE/lmx-dev/kernel-3/tests/interpreter_check.lm2" "$OUT/test/" || exit 2
LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$OUT/src" "$OUT/test/keep_interp.lm2" "KeepInterp\run" > "$OUT/prepare.out" 2>&1 || { echo "not prepared: $(head -n 3 "$OUT/prepare.out" | cut -c1-200)"; exit 2; }
( cd "$OUT/product" && timeout 1200 "$TOOL" "$OUT/src/recipe.lm2" "$OUT/src" "$OUT/src/program.lm2" "$OUT/product" > run.out 2> run.err ); c=$?
echo "translate exit $c, lmx.c $(test -f "$OUT/product/lmx.c" && echo yes || echo no)"
grep -v '^[[:space:]]*$' "$OUT/product/run.out" "$OUT/product/run.err" 2>/dev/null | head -n 4 | cut -c1-200
[ "$c" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { echo "no program"; exit 2; }
( cd "$OUT/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o prog lmx.c "$AT" ) || { echo "not built"; exit 2; }
cp "$OUT/product/lmx.lmx" "$OUT/product/prog.lmx"
( cd "$OUT/product" && timeout 120 ./prog > out.txt 2> err.txt ); p=$?
echo "interpreter test exit $p"
grep -v '^[[:space:]]*$' "$OUT/product/out.txt" | cut -c1-200
grep -v '^[[:space:]]*$' "$OUT/product/err.txt" 2>/dev/null | head -n 3 | cut -c1-200
echo "KEEP-INTERP-END $p"

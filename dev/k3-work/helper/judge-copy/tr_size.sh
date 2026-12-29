#!/bin/sh
# tr_size.sh TOOLFOLDER LABEL TREE PROGRAM (helper, 29 December 2026; opus's question on the size of the text): as tr.sh, but the program is the file PROGRAM
# (its last line is the root line Main\run()), and LM_GAPS=1 so that the GAPS lines (the unreached records by kind) are printed. Everything under /tmp/k3-helper-size-LABEL.
S=$(cd "$(dirname "$0")" && pwd)
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
G=$1; P=/tmp/k3-helper-size-$2; rm -rf "${P:?}"; mkdir -p "$P/src" "$P/out" || exit 2
cp "$G/lmx.c" "$G/lmx.lmx" "$G/lmx.build" "$P/" || exit 2
python3 -I "$S/patch_arena.py" "$P/lmx.c" || exit 1
cd "$3" || exit 2; . tools/lmx_dev/target_row.sh; lmx_target "$P/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
$TCC -B"$TCC_LIBDIR" $CFLAGS $XFLAGS -o "$P/lmx" "$P/lmx.c" $LIBS 2>&1 | head -5
cp "$4" "$P/src/program.lm2" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$P/src/recipe.lm2"
cd "$P/out" && ulimit -s 524288 && LM_GAPS=1 ../lmx ../src/recipe.lm2 ../src ../src/program.lm2 . > run.txt 2>&1; echo "translation exit $?"
echo "APPEND lines: $(grep -ac '^APPEND' run.txt)"

# tr.sh TOOLFOLDER LABEL TREE: the arena after the appends of a small translation by the tool (the last report), and after the start
S=$(cd "$(dirname "$0")" && pwd)
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
G=$1; P=/tmp/k3-coder-sonnet-tr-$2; rm -rf "${P:?}"; mkdir -p $P/src $P/out; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $P/
python3 -I $S/patch_arena.py $P/lmx.c || exit 1
cd $3; . tools/lmx_dev/target_row.sh; lmx_target "$P/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
$TCC -B"$TCC_LIBDIR" $CFLAGS $XFLAGS -o $P/lmx $P/lmx.c $LIBS 2>&1 | head -5
printf 'Main:\n    return: int\n    run:\n        # the answer\n        n :int 40\n        text :@char "two"\n        return: n + 2\nMain\\run()\n' > $P/src/program.lm2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $P/src/recipe.lm2
cd $P/out && ulimit -s 524288 && ../lmx ../src/recipe.lm2 ../src ../src/program.lm2 . > run.txt 2>&1; echo "translation exit $?"
grep -ac "^APPEND" run.txt; grep -a "^APPEND" run.txt | head -8 | tr '\n' ';'; echo
awk '/^APPEND/ {buf=""} {buf=buf $0 "\n"} END {printf "%s", buf}' run.txt | grep -a "^APPEND\|^OWNER\|^REACH\|^NAMES\|^LITERALS\|^STRUCTURES\|^REST\|^BESIDE\|^TABLES"

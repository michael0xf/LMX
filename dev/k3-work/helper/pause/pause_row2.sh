#!/bin/sh
# pause_row2.sh NAME FILE ENTRY (helper, 2 January 2027; opus's way, through tools/lmx_dev/prepare_case.sh): the case folder of FILE with its ENTRY (`-` when the
# file is the program itself) is made by the preparation of the tree; the tool of the rebuilt 234 tree (b/3) translates it into a product folder; the product
# is built by gcc -g -O0 with the tree's flags; gdb breaks at the collection's pause and takes the backtrace at each stop; pause_count.py counts the stops and those
# with a frame of the program's own method (the groups of FILE). Scratch only in /tmp/k3-helper-pause2/NAME. Done line: == pause row NAME done.
set -u
TREE=/tmp/k3-tree-opus-gn234
B3=/tmp/k3-coder-fast-gn234/generations/b/3
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pause
NAME=$1; FILE=$2; ENTRY=${3:--}
W=/tmp/k3-helper-pause2/$NAME
ulimit -s 524288
rm -rf "$W"; mkdir -p "$W/tool" "$W/case" "$W/out" || exit 2
cp "$B3/lmx" "$B3/lmx.c" "$B3/lmx.lmx" "$B3/lmx.build" "$W/tool/" || exit 2
LMX_CASE_KERNEL=no sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$W/case" "$FILE" "$ENTRY" > "$W/prepare.txt" 2>&1
echo "prepare exit $?"
[ -f "$W/case/recipe.lm2" ] && [ -f "$W/case/program.lm2" ] || { echo "ROW $NAME: not prepared: $(tail -n 2 "$W/prepare.txt" | cut -c1-200)"; echo "== pause row $NAME done"; exit 0; }
cd "$W/out" && timeout 900 ../tool/lmx "$W/case/recipe.lm2" "$W/case" "$W/case/program.lm2" "$W/out" > translate.txt 2>&1
echo "translate exit $?"
[ -f "$W/out/lmx.c" ] || { echo "ROW $NAME: no product: $(tail -n 2 "$W/out/translate.txt" | cut -c1-200)"; echo "== pause row $NAME done"; exit 0; }
cd "$TREE" && . tools/lmx_dev/target_row.sh && lmx_target "$W/out/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
cd "$W/out" && gcc -g -O0 ${CFLAGS:-} ${XFLAGS:-} -o lmx lmx.c ${LIBS:-} > cc.out 2>&1 || { echo "ROW $NAME: gcc failed"; head -n 3 cc.out; echo "== pause row $NAME done"; exit 0; }
printf '%s\n' 'set pagination off' 'set confirm off' 'break l_Collection_arena_thread_collect_5a2922feb0c79a99' 'commands 1' 'silent' 'bt' 'continue' 'end' 'run' 'quit' > "$W/gdb.cmd"
cd "$W/out" && timeout 1800 gdb -batch -x "$W/gdb.cmd" --args ./lmx > "$W/gdb.out" 2>&1
echo "gdb exit $?"
python3 -B "$J/pause_count2.py" "$W/gdb.out" "$W/case/program.lm2" "$NAME" > "$W/summary.txt" 2>&1
cat "$W/summary.txt"
echo "== pause row $NAME done"

#!/bin/sh
# pause_row.sh NAME PROGRAM (helper, 2 January 2027; opus's check: where a collection can start while a method of the program is on the stack). The program is
# translated by the tool of the rebuilt 234 tree (b/3, with lmx.c, lmx.lmx and lmx.build beside it), with the kernel's recipe and sources; the product is built
# by gcc -g -O0 with the tree's flags (tools/lmx_dev/target_row.sh); gdb breaks at the pause of the collection (l_Collection_arena_thread_span_pause_) and takes
# the backtrace at each stop; pause_count.py counts the stops and those with a frame of the program's own method. Scratch only in /tmp/k3-helper-pause/NAME.
# Done line: == pause row NAME done.
set -u
TREE=/tmp/k3-tree-opus-gn234
B3=/tmp/k3-coder-fast-gn234/generations/b/3
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pause
NAME=$1; PROG=$2
W=/tmp/k3-helper-pause/$NAME
ulimit -s 524288
rm -rf "$W"; mkdir -p "$W/tool" "$W/out" || exit 2
cp "$B3/lmx" "$B3/lmx.c" "$B3/lmx.lmx" "$B3/lmx.build" "$W/tool/" || exit 2
cp "$PROG" "$W/prog.lm2" || exit 2
cd "$W/out" && timeout 900 ../tool/lmx "$TREE/lmx-dev/kernel-3/recipe.lm2" "$TREE/lmx-dev/kernel-3" "$W/prog.lm2" "$W/out" > translate.txt 2>&1
echo "translate exit $?"
[ -f "$W/out/lmx.c" ] || { echo "ROW $NAME: no product"; echo "== pause row $NAME done"; exit 0; }
cd "$TREE" && . tools/lmx_dev/target_row.sh && lmx_target "$W/out/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
cd "$W/out" && gcc -g -O0 ${CFLAGS:-} ${XFLAGS:-} -o lmx lmx.c ${LIBS:-} > cc.out 2>&1 || { echo "ROW $NAME: gcc failed"; head -n 3 cc.out; echo "== pause row $NAME done"; exit 0; }
printf '%s\n' 'set pagination off' 'set confirm off' 'break l_Collection_arena_thread_span_pause_833fddc0a0b183a2' 'commands 1' 'silent' 'bt' 'continue' 'end' 'run' 'quit' > "$W/gdb.cmd"
cd "$W/out" && timeout 1800 gdb -batch -x "$W/gdb.cmd" --args ./lmx > "$W/gdb.out" 2>&1
echo "gdb exit $?"
python3 -B "$J/pause_count.py" "$W/gdb.out" "$PROG" "$NAME" > "$W/summary.txt" 2>&1
cat "$W/summary.txt"
echo "== pause row $NAME done"

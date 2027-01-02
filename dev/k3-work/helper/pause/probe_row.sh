#!/bin/sh
# probe_row.sh NAME FILE ENTRY (helper, 2 January 2027; opus's control first): the case of FILE with ENTRY, prepared from the kernel copy /tmp/k3-helper-ctl/kernel-3
# (a copy of the gn234 kernel; FILE is the copy the caller made, not a link), translated by the gn234 tool (b/3), built by gcc -g -O0 with the tree's flags, and run
# under gdb with two breakpoints: the collector and Turn\item_now_body_status_finish. Nothing is silent: each hit prints its backtrace, and `info breakpoints`
# shows the hit counts after the run. Done line: == probe row NAME done.
set -u
TREE=/tmp/k3-tree-opus-gn234
K=/tmp/k3-helper-ctl/kernel-3
B3=/tmp/k3-coder-fast-gn234/generations/b/3
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pause
COL=l_Collection_arena_thread_collect_5a2922feb0c79a99
FIN=l_Turn_item_now_body_status_finish_24a7e15852097ed5
NAME=$1; FILE=$2; ENTRY=${3:--}
W=/tmp/k3-helper-probe/$NAME
ulimit -s 524288
rm -rf "$W"; mkdir -p "$W/tool" "$W/case" "$W/out" || exit 2
cp "$B3/lmx" "$B3/lmx.c" "$B3/lmx.lmx" "$B3/lmx.build" "$W/tool/" || exit 2
LMX_CASE_KERNEL=no sh "$TREE/tools/lmx_dev/prepare_case.sh" "$K" "$W/case" "$FILE" "$ENTRY" > "$W/prepare.txt" 2>&1
[ -f "$W/case/recipe.lm2" ] && [ -f "$W/case/program.lm2" ] || { echo "ROW $NAME: not prepared: $(tail -n 2 "$W/prepare.txt" | cut -c1-200)"; echo "== probe row $NAME done"; exit 0; }
cd "$W/out" && timeout 900 ../tool/lmx "$W/case/recipe.lm2" "$W/case" "$W/case/program.lm2" "$W/out" > translate.txt 2>&1
[ -f "$W/out/lmx.c" ] || { echo "ROW $NAME: no product"; echo "== probe row $NAME done"; exit 0; }
cd "$TREE" && . tools/lmx_dev/target_row.sh && lmx_target "$W/out/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
cd "$W/out" && gcc -g -O0 ${CFLAGS:-} ${XFLAGS:-} -o lmx lmx.c ${LIBS:-} > cc.out 2>&1 || { echo "ROW $NAME: gcc failed"; head -n 3 cc.out; echo "== probe row $NAME done"; exit 0; }
printf '%s\n' 'set pagination off' 'set confirm off' "break $COL" 'commands 1' 'bt' 'continue' 'end' "break $FIN" 'commands 2' 'continue' 'end' 'run' 'info breakpoints' 'quit' > "$W/gdb.cmd"
timeout 1800 gdb -batch -x "$W/gdb.cmd" --args ./lmx > "$W/gdb.out" 2>&1
echo "gdb exit $?"
python3 -B "$J/pause_count3.py" "$W/gdb.out" "$FILE" "$NAME" | cut -c1-260
grep -a "already hit\|^[12]  " "$W/gdb.out" | cut -c1-160
grep -a -o "exited[^]]*" "$W/gdb.out" | head -n 1
echo "== probe row $NAME done"

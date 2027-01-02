#!/bin/sh
# turn_count.sh NAME (helper, 2 January 2027; opus's question why a row has no collector stop): runs the product that pause_row2.sh made for NAME under gdb with two
# breakpoints: the collector, and its one caller in the product, Turn\item_now_body_status_finish. Prints the hits of each. Scratch only in /tmp/k3-helper-pause2/NAME.
# Done line: == turn count NAME done.
set -u
W=/tmp/k3-helper-pause2/$1
FIN=l_Turn_item_now_body_status_finish_24a7e15852097ed5
COL=l_Collection_arena_thread_collect_5a2922feb0c79a99
cd "$W/out" || exit 2
printf '%s\n' 'set pagination off' 'set confirm off' "break $COL" 'commands 1' 'silent' 'continue' 'end' "break $FIN" 'commands 2' 'silent' 'continue' 'end' 'run' 'quit' > "$W/turn.cmd"
timeout 900 gdb -batch -x "$W/turn.cmd" --args ./lmx > "$W/turn.out" 2>&1
echo "gdb exit $?"
echo "collector hits: $(grep -c '^Breakpoint 1, ' "$W/turn.out")"
echo "finish hits: $(grep -c '^Breakpoint 2, ' "$W/turn.out")"
grep -a 'exited' "$W/turn.out" | cut -c1-120
echo "== turn count $1 done"

#!/bin/sh
# g1138-samples.sh CASE (helper, 28 December 2026): three stacks of the tool of 227 on one of the two programs at 10, 20 and 30 seconds, under gdb (the tool
# is gdb's child; SIGINT goes to gdb and is not passed to the program: `handle SIGINT stop print nopass`). Shows whether the time stays in one place or moves.
set -u
C=$1
TOOL=/home/mtk/k3-tool/lmx
F=/tmp/k3-g1138/$C
cd "$F" || exit 2
rm -rf "$F/bin" && mkdir -p "$F/bin"
gdb -batch -ex "set pagination off" -ex "handle SIGINT stop print nopass" -ex "run" -ex "bt 12" -ex "continue" -ex "bt 12" -ex "continue" -ex "bt 12" -ex "kill" --args "$TOOL" "$F/recipe.lm2" "$F" "$F/program.lm2" "$F/bin" > "$F/samples.out" 2>&1 &
GP=$!
sleep 10; kill -INT $GP 2>/dev/null
sleep 10; kill -INT $GP 2>/dev/null
sleep 10; kill -INT $GP 2>/dev/null
wait $GP 2>/dev/null
grep "^#[0-9]" "$F/samples.out" | sed 's/ in / /' | cut -c1-150

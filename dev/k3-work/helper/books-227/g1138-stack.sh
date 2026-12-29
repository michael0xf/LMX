#!/bin/sh
# g1138-stack.sh CASE (helper, 28 December 2026): the tool of 227 runs on one of the two programs (01a or 01b, made by g1138-repro.sh) as the child of gdb
# (the ptrace scope of this machine allows a debugger to attach to its own children only), 20 seconds later gdb gets SIGINT, and the stack of the program is
# printed by gdb (bt 40). The program is stopped with gdb at the end.
set -u
C=$1
TOOL=/home/mtk/k3-tool/lmx
F=/tmp/k3-g1138/$C
cd "$F" || exit 2
rm -rf "$F/bin" && mkdir -p "$F/bin"
gdb -batch -ex "set pagination off" -ex "run" -ex "bt 40" --args "$TOOL" "$F/recipe.lm2" "$F" "$F/program.lm2" "$F/bin" > "$F/gdb.out" 2>&1 &
GP=$!
sleep 20
kill -INT $GP 2>/dev/null
wait $GP 2>/dev/null
grep -v "^\[New\|^\[Thread\|^Reading\|^warning" "$F/gdb.out" | tail -n 70

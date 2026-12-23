#!/bin/bash
# endturn_tool.sh (haiku, 23 December 2026, for opus): the tool of the sys.endturn slice (texts/kernel-3 over 88cadc805), built as two
# generations in WSL beside the others' runs: generation 1 is the tool of 88cadc805 (its seed compiled, its text beside it) translating the
# slice's tree; its product is compiled (TinyCC, Linux flags) and translates the tree again: product 2 is the tool for the three endturn
# programs. Usage: endturn_tool.sh <tree (lmx-dev/kernel-3 of the slice)> <generation 1 tool (with its .lmx beside it)> <out folder>
set -u
TREE=$1
G1=$2
O=$3
K=$TREE/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
mkdir -p "$O/p1" "$O/p2"
echo "# endturn tool: tree $TREE; generation 1 $G1; started $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)"
( cd "$O/p1" && /usr/bin/time -f "%U %e %M" -o "$O/p1/time.txt" timeout 1200 "$G1" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$O/p1" > "$O/p1/tool.out" 2> "$O/p1/tool.err" )
echo "product 1 translated by generation 1: rc $? $(tail -n 1 "$O/p1/time.txt" 2>/dev/null) lmx.c $(test -f "$O/p1/lmx.c" && echo yes || echo no) text $(test -f "$O/p1/lmx.lmx" && echo yes || echo no)"
( cd "$O/p1" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o lmx lmx.c "$AT" ) > "$O/p1/compile.out" 2>&1
echo "product 1 compiled: rc $?"
( cd "$O/p2" && /usr/bin/time -f "%U %e %M" -o "$O/p2/time.txt" timeout 1200 "$O/p1/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$O/p2" > "$O/p2/tool.out" 2> "$O/p2/tool.err" )
echo "product 2 translated by product 1: rc $? $(tail -n 1 "$O/p2/time.txt" 2>/dev/null) lmx.c $(test -f "$O/p2/lmx.c" && echo yes || echo no) text $(test -f "$O/p2/lmx.lmx" && echo yes || echo no)"
( cd "$O/p2" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o lmx lmx.c "$AT" ) > "$O/p2/compile.out" 2>&1
echo "product 2 compiled: rc $?"
echo "ENDTURN-TOOL-DONE $(date '+%H:%M:%S')"

#!/bin/sh
# named0-probe.sh (helper, 22 December 2026): one translation of one case by the tool compiled from generation 2 of the
# named0 tree (gen-c.sh named0-f70 over the f70 base archive), without the check variable, to see whether the one-line change
# alone keeps the refusal of a returned local (walk_v3_refused_p4_local must answer 15). The tool is compiled here, the case is
# translated in a copy; it waits for free memory >= 1500 MiB before its translation.
# usage: sh named0-probe.sh WORK CASE_SOURCES
#   WORK           the folder of gen-c.sh (WORK/gen2/lmx.c is the generation 2 C of named0)
#   CASE_SOURCES   the sources folder of the case (recipe.lm2, program.lm2, tests)
W=$1
SRC=$2
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
LOG=$W/probe-log.txt
mkdir -p "$W/bin" "$W/case/product"
: > "$LOG"
"$TCC" -B"$TCC_LIBDIR" -pthread -o "$W/bin/tool" "$W/gen2/lmx.c" "$ATOMIC" > "$W/bin/tool.out" 2>&1
echo "compile exit $? warnings $(grep -c warning "$W/bin/tool.out")" >> "$LOG"
[ -x "$W/bin/tool" ] || { echo "STOP: the tool does not compile" >> "$LOG"; exit 1; }
rm -rf "$W/case/sources" && cp -r "$SRC" "$W/case/sources" || { echo "STOP: copy failed" >> "$LOG"; exit 1; }
while [ "$(free -m | awk '/Mem:/{print $7}')" -lt 1500 ]; do echo "wait: below 1500 MiB" >> "$LOG"; sleep 10; done
echo "start available $(free -m | awk '/Mem:/{print $7}') MiB" >> "$LOG"
( cd "$W/case" && ulimit -v 1241088 && exec env -u LMX_PLACES_CHECK timeout 900 "$W/bin/tool" "$W/case/sources/recipe.lm2" "$W/case/sources" "$W/case/sources/program.lm2" "$W/case/product" > "$W/case/tool.out" 2> "$W/case/tool.err" )
echo "exit $?" >> "$LOG"
echo "product bytes $(wc -c < "$W/case/product/lmx.c" 2>/dev/null)" >> "$LOG"
echo "tool.out: $(head -c 300 "$W/case/tool.out" 2>/dev/null)" >> "$LOG"
echo "tool.err: $(head -c 300 "$W/case/tool.err" 2>/dev/null)" >> "$LOG"
echo PROBE-DONE >> "$LOG"

#!/bin/bash
# dev/k3-work/haiku/family/run_family.sh (haiku, 22 December 2026): one program of an acceptance family, or its control, through
# the shared tool, run exactly as run_cells.sh runs a cell: prepare_case.sh makes the folder of the case, the shared tool
# translates it, the pinned TinyCC builds it, the program runs. The exit code of the program is its return value: 0 when every
# cell agrees with its expected value, 1 when a cell differs (the program prints the name of each differing cell).
#   bash run_family.sh <tree root> <program file> <group name> <out folder under /tmp/k3-family/>
set -u
CK=${1:?tree root}
FILE=${2:?program file}
GROUP=${3:?group name}
W=${4:?out folder}
ENTRY="$GROUP\\run"
PREP=$CK/tools/lmx_dev/prepare_case.sh
TOOL=${LMX_TOOL_PATH:-/home/mtk/k3-tool/lmx}
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
[ -x "$TOOL" ] || { echo "no tool $TOOL" >&2; exit 2; }
rm -rf "$W"
mkdir -p "$W/product" || exit 2
t0=$(date +%s)
if ! sh "$PREP" "$CK/lmx-dev/kernel-3" "$W/sources" "$FILE" "$ENTRY" > "$W/prep.out" 2>&1; then
    echo "PREP: $(head -n 1 "$W/prep.out")"
    exit 3
fi
( cd "$W" && ulimit -v $((1212 * 1024)) && exec nice -n 19 timeout 1500 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err"
told=$?
t1=$(date +%s)
echo "translation exit $told in $((t1 - t0)) s"
if [ "$told" != 0 ]; then
    echo "REFUSED-$told: $(cat "$W/tool.out" "$W/tool.err" | grep -v '^[[:space:]]*$' | head -n 2 | tr '\n' ' ')"
    exit 4
fi
if ! ( ulimit -v $((1212 * 1024)) && exec nice -n 19 timeout 300 "$TCC" -B"$TL" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$W/product/lmx" "$W/product/lmx.c" "$AT" -pthread ) > "$W/compile.out" 2>&1; then
    echo "TCC: $(grep -m1 'error:' "$W/compile.out" || grep -m1 -v '^[[:space:]]*$' "$W/compile.out")"
    exit 5
fi
t2=$(date +%s)
( cd "$W" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 300 "$W/product/lmx" ) > "$W/run.out" 2> "$W/run.err"
ran=$?
t3=$(date +%s)
echo "build in $((t2 - t1)) s; run exit $ran in $((t3 - t2)) s"
echo "--- program output (the differing cells):"
head -n 40 "$W/run.out"
echo "--- program errors:"
head -n 3 "$W/run.err"
exit "$ran"

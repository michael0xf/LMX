#!/bin/bash
# dev/k3-work/haiku/translator-matrix/run_cells.sh (haiku, 22 December 2026): runs the cells of the translator matrix one
# after another, at low priority, each through the shared tool exactly as the acceptance runner runs a case: the folder
# of the case (prepare_case.sh), the translation by the tool, the build by the pinned TinyCC, the run; the value the cell
# prints (`matrix value N`) is compared with the manifest. Runs in WSL, never beside an acceptance run.
#   bash run_cells.sh <folder of the cells> <manifest cells.psv> <out folder under /tmp/k3-matrix/> [resume]
# Output: <out>/results.psv, one line per cell: row|column|verdict|detail; the folder of each cell is kept under <out>
# (its tool.out, compile.out, run.out) until the matrix is read, then deleted by its owner.
set -u
CELLS=${1:?}
MAN=${2:?}
OUT=${3:?}
# the tree of main (kernel and tool paths of the checkout, laid from git archive of main): the shared tool is built from it
CK=${LMX_MATRIX_TREE:-/tmp/k3-root-haiku-main}
PREP=$CK/tools/lmx_dev/prepare_case.sh
TOOL=/home/mtk/k3-tool/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
[ -x "$TOOL" ] || { echo "no tool $TOOL" >&2; exit 2; }
mkdir -p "$OUT" || exit 2
RES="$OUT/results.psv"
# a fourth argument `resume` keeps the results already written and runs only the cells that have none (after a stop)
RESUME=${4:-}
if [ -z "$RESUME" ]; then : > "$RES"; fi
touch "$RES"
result() { # row col verdict detail
    printf '%s|%s|%s|%s\n' "$1" "$2" "$3" "$(printf '%s' "$4" | tr '|\t\r\n' '    ' | cut -c1-220)" >> "$RES"
}
memwait() { # a translation waits while free memory is below 1500 MiB (the rule of the machine); at most 40 polls of 20 s
    local n=0 f
    while :; do
        # stdin is the manifest of the loop: the child must not read it (it would take the rest of the rows)
        f=$(powershell.exe -NoProfile -Command '[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)' < /dev/null 2>/dev/null | tr -d '\r' | tail -n 1)
        case "$f" in ''|*[!0-9]*) return 0 ;; esac
        [ "$f" -ge 1500 ] && return 0
        n=$((n+1)); [ $n -gt 40 ] && return 1
        sleep 20
    done
}
tail -n +2 "$MAN" | while IFS='|' read -r row col exp file state; do
    if [ -n "$RESUME" ] && grep -q "^${row}|${col}|" "$RES"; then continue; fi
    if [ "$state" != RUN ]; then result "$row" "$col" NA "not allowed by the books in this column"; continue; fi
    memwait || continue
    W="$OUT/${row}_${col}"
    rm -rf "$W"; mkdir -p "$W/product"
    if ! sh "$PREP" "$CK/lmx-dev/kernel-3" "$W/sources" "$CELLS/$file" 'Cell\run' > "$W/prep.out" 2>&1; then
        result "$row" "$col" PREP "$(head -n 1 "$W/prep.out")"; continue
    fi
    ( cd "$W" && ulimit -v $((1212 * 1024)) && exec nice -n 19 timeout 900 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err"
    told=$?
    if [ "$told" != 0 ]; then
        said=$(cat "$W/tool.out" "$W/tool.err" 2> /dev/null | grep -v '^[[:space:]]*$' | head -n 1)
        [ -n "$said" ] || said="the tool said nothing"
        result "$row" "$col" "REFUSED-$told" "$said"; continue
    fi
    if ! ( ulimit -v $((1212 * 1024)) && exec nice -n 19 timeout 300 "$TCC" -B"$TL" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$W/product/lmx" "$W/product/lmx.c" "$AT" -pthread ) > "$W/compile.out" 2>&1; then
        result "$row" "$col" TCC "$(grep -m1 -v '^[[:space:]]*$' "$W/compile.out")"; continue
    fi
    ( cd "$W" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 120 "$W/product/lmx" ) > "$W/run.out" 2> "$W/run.err"
    ran=$?
    val=$(grep -m1 '^matrix value ' "$W/run.out" | sed 's/^matrix value //')
    if [ -z "$val" ]; then
        result "$row" "$col" NOVALUE "exit $ran: $(head -n 1 "$W/run.err")"
    elif [ "$val" = "$exp" ]; then
        result "$row" "$col" OK "$val"
    else
        result "$row" "$col" WRONG "value $val, expected $exp"
    fi
done
echo "matrix run done: $(wc -l < "$RES") cells"

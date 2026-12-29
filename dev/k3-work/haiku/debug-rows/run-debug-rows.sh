#!/bin/sh
# run-debug-rows.sh (haiku, 28 Dec 2026; fifth: the tool /tmp/k3-coder-fifth-int/b/3/lmx and the tree /tmp/k3-fifth-int are ready). Rows 6 and 8 of
# DEBUG-STAND-AND-STEP section 6: the two programs are copied into the tree's kernel-3/programs (the table reads them as ../programs/rowN.lm2), the two
# rows of rows.tsv are appended to the tree's acceptance table (only if no row6 or row8 is there yet), and one acceptance run goes with LMX_KEEP=0.
# Runs through the WSL room (room_wsl.sh) only.
TOOL=/tmp/k3-coder-fifth-int/b/3/lmx
T=/tmp/k3-fifth-int
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/debug-rows
O=/tmp/k3-coder-haiku-debug-rows/out
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text beside it: $TOOL"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
test -f "$S/row6.lm2" && test -f "$S/row8.lm2" && test -f "$S/rows.tsv" || { echo "no programs or rows in $S"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
test -f "$C" || { echo "no table $C"; exit 2; }
mkdir -p "$T/lmx-dev/kernel-3/programs" || { echo "no programs folder"; exit 2; }
cp "$S/row6.lm2" "$S/row8.lm2" "$T/lmx-dev/kernel-3/programs/" || { echo "copy of the programs failed"; exit 2; }
if grep -q "^row6[[:space:]]" "$C" || grep -q "^row8[[:space:]]" "$C"; then
    echo "rows row6 and row8 are already in the table: the programs are copied again, nothing appended"
else
    [ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
    cat "$S/rows.tsv" >> "$C" || { echo "append to the table failed"; exit 2; }
fi
rm -rf "$O" "$O.log"
mkdir -p "$(dirname "$O")" || { echo "mkdir failed"; exit 2; }
cd "$T" || { echo "no cd"; exit 2; }
LMX_KEEP=0 LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$O" --jobs 1 --list row6 row8 > "$O.log" 2>&1
echo "debug rows exit $?"
cut -c1-240 "$O/results.tsv" 2>/dev/null
echo "debug rows done $(date '+%H:%M:%S')"

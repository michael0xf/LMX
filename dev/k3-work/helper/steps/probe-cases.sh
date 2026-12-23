#!/bin/sh
# probe-cases.sh (helper, 22 December 2026): the exit codes and the summary of two acceptance cases translated by one tool,
# once without the check variable and once with it (LMX_PLACES_CHECK=1). The case folders are copies of the acceptance
# output of the check run (their sources are the prepared program); the products go to the copies. Two translations per case.
# usage: sh probe-cases.sh TOOL SOURCE_FOLDER WORK CASE...
#   TOOL           the tool binary (the readers tool of the check run: .../generations/b/3/lmx)
#   SOURCE_FOLDER  the acceptance folder of the check run (.../generations/acceptance)
#   WORK           a WSL folder for the copies and the log (deleted by hand after reading)
TOOL=$1
SRC=$2
W=$3
shift 3
LOG=$W/log.txt
mkdir -p "$W"
: > "$LOG"
for case in "$@"; do
    d="$W/$case"
    rm -rf "$d" && mkdir -p "$d" && cp -r "$SRC/$case/sources" "$d/sources" || { echo "$case: copy failed" >> "$LOG"; continue; }
    for mode in plain check; do
        out="$d/product-$mode"
        rm -rf "$out" && mkdir -p "$out"
        while [ "$(free -m | awk '/Mem:/{print $7}')" -lt 1500 ]; do echo "wait: available below 1500 MiB before $case $mode" >> "$LOG"; sleep 10; done
        echo "start $case $mode available $(free -m | awk '/Mem:/{print $7}') MiB" >> "$LOG"
        if [ "$mode" = check ]; then
            ( cd "$d" && ulimit -v 1241088 && exec env LMX_PLACES_CHECK=1 timeout 900 "$TOOL" "$d/sources/recipe.lm2" "$d/sources" "$d/sources/program.lm2" "$out" > "$d/tool-$mode.out" 2> "$d/tool-$mode.err" )
        else
            ( cd "$d" && ulimit -v 1241088 && exec env -u LMX_PLACES_CHECK timeout 900 "$TOOL" "$d/sources/recipe.lm2" "$d/sources" "$d/sources/program.lm2" "$out" > "$d/tool-$mode.out" 2> "$d/tool-$mode.err" )
        fi
        code=$?
        echo "$case $mode exit $code  product $(wc -c < "$out/lmx.c" 2>/dev/null)  summary: $(grep -h 'places summary' "$d/tool-$mode.err" 2>/dev/null | cut -c1-150)" >> "$LOG"
    done
done
echo PROBE-DONE >> "$LOG"

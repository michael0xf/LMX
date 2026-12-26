#!/bin/sh
# run_prep.sh (helper, 26 December 2026): the acceptance's own preparation and translation of the 23 measured cases (cases23.txt), with
# LMX_CASE_WAY=short and the fixed-point tool of the check of main + the list-road patch (generation 3 = generation 4), two cases at a time.
# It runs in WSL, through the room (room_wsl_q.sh). It refuses unless the list holds exactly 23 names: the whole table is never run here.
set -u
NAMES=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/single_start/cases23.txt
TOOL=/tmp/k3-coder-fast-listM/generations/b/3/lmx
CHECKOUT=/tmp/listmain
OUT=/tmp/k3-coder-lm3list-prep
CASES=$(grep -v '^#' "$NAMES" | tr -s ' \t\r\n' ' ')
count=$(echo "$CASES" | wc -w)
if [ "$count" -ne 23 ]; then
    echo "run_prep: the list holds $count names, not 23: refused" >&2
    exit 2
fi
case "$OUT" in /tmp/k3-coder-*) ;; *) echo "run_prep: the out folder must be under /tmp/k3-coder-*" >&2; exit 2 ;; esac
[ -x "$TOOL" ] || { echo "run_prep: no tool $TOOL" >&2; exit 2; }
export LMX_CASE_WAY=short
exec bash "$CHECKOUT/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$CHECKOUT" "$TOOL" "$OUT" --jobs 2 $CASES

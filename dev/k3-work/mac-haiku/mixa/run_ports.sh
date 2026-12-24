#!/bin/sh
# dev/k3-work/mac-haiku/mixa/run_ports.sh (mac-haiku, 24 December 2026): the ports of docs/com.mtk.map/lmx_commander/ports (november.lm2, relative.lm2)
# translated by the Tool, with one call of each of their four methods (ports_reach.lm2). Translation only: no check reaches the ports, and the header
# <november.h> is not in the repository, so nothing is compiled or run from them.
#   sh dev/k3-work/mac-haiku/mixa/run_ports.sh <Tool folder> <work folder, outside the repository, not there yet>
# Run from the root of the checkout. Changes nothing under docs/.
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
M=docs/com.mtk.map/lmx_commander/ports
D=dev/k3-work/mac-haiku/mixa
mkdir -p "$P/src/modules" "$P/out" || exit 2
cp "$M/november.lm2" "$M/relative.lm2" "$D/ports_reach.lm2" "$P/src/modules/" || exit 2
( cd "$P/out" && "$T/lmx" "$ROOT/docs/com.mtk.map/validation/native/recipe.lm2" "$P/src" "$ROOT/$D/ports_reach_program.lm2" "$P/out" ) > "$P/translate.out" 2> "$P/translate.err"
t=$?
echo "ports translate: exit $t"
[ "$t" = 0 ] || { head -n 3 "$P/translate.err"; exit "$t"; }
python3 -B "$D/coverage.py" "$P/out/lmx.c" "$M/november.lm2" "$M/relative.lm2"
exit 0

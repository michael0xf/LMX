#!/bin/sh
# g1138-perf.sh CASE (helper, 28 December 2026): perf records the tool of 227 on one of the two programs (01a or 01b, made by g1138-repro.sh) for 20 seconds,
# the tool being killed then (perf writes its data when the child ends), and the report lists the functions that take the time. The program is read,
# never written; the data goes into the program's folder under /tmp.
set -u
C=$1
TOOL=/home/mtk/k3-tool/lmx
F=/tmp/k3-g1138/$C
cd "$F" || exit 2
rm -rf "$F/bin" && mkdir -p "$F/bin"
perf record -g -o "$F/perf.data" -- timeout -s KILL 20 "$TOOL" "$F/recipe.lm2" "$F" "$F/program.lm2" "$F/bin" > "$F/perf-run.out" 2>&1
perf report -i "$F/perf.data" --stdio --no-children --percent-limit 2 2>/dev/null | grep -v "^#" | grep "%" | head -n 25 | cut -c1-170

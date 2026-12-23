#!/bin/bash
# win_table_build.sh (haiku, 23 December 2026, for opus): the cases of the acceptance table that are not refusals, built for Windows, four at a
# time (win_table_build_one.sh). A refusal (expected refused:N) is NOT built or run here: the translator writes its product C before it refuses,
# so the presence of a product says nothing about a refusal; refusals are counted apart by the runner.
# Usage: win_table_build.sh <table file (WSL path)> <j156 acceptance folder> <out folder (WSL path under scratch), not there yet>
# Output: OUT/list.tsv (the cases built), OUT/build.tsv (one line each, see win_table_build_one.sh), OUT/<case>/ (lmx.exe, lmx.lmx, build.out).
set -u
TABLE=$1
ACC=$2
OUT=$3
HERE=$(cd "$(dirname "$0")" && pwd)
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT" >&2; exit 2; }
mkdir -p "$OUT" || exit 2
export ACC OUT
awk -F'\t' '!/^#/ && NF>=4 { e=$4; gsub(/\r/,"",e); if (e !~ /^refused:/) print $1 "\t" e }' "$TABLE" > "$OUT/list.tsv"
echo "cases to build (not refusals): $(wc -l < "$OUT/list.tsv")"
tr '\t' ' ' < "$OUT/list.tsv" | xargs -P 4 -L 1 bash "$HERE/win_table_build_one.sh" > "$OUT/build.tsv"
echo "BUILD-DONE $(date '+%H:%M:%S') lines $(wc -l < "$OUT/build.tsv")"

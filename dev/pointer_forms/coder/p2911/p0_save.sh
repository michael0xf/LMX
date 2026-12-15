#!/bin/bash
# coder, 4 December 2026. Save the P0 trees of fixtures with one Graph tool on WSL into a directory of the Windows
# checkout, named <stem>.p0.txt -- the input of expectation_diff.py.
#   bash p0_save.sh GRAPH OUT_DIR FILE [FILE ...]
# A file on purpose: no `$var` or `$(...)` inline in wsl.exe.
set -u
G=$1
OUT=$2
shift 2
mkdir -p "$OUT"
for f in "$@"; do
  name=$(basename "$f")
  "$G" 0 entry 0 -- p0 "$f" > "$OUT/${name%.*}.p0.txt" 2>&1
  echo "$name exit $?"
done

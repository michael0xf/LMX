#!/bin/bash
# coder, 4 December 2026. l2_check_fe.sh over every module of one directory, with one frontend:
#   bash l2_check_fe_dir.sh STAGE_SRC SCRATCH FRONTEND DIR
# One line per module: "ok NAME" or the translator's first lines. A file on purpose (no `$var` inline in wsl.exe).
set -u
SRC=$1
SC=$2
FE=$3
DIR=$4
here=$(dirname "$0")
for f in "$DIR"/*.lm2; do
  [ -f "$f" ] || continue
  bash "$here/l2_check_fe.sh" "$SRC" "$f" "$SC" "$FE" | head -n 2
done

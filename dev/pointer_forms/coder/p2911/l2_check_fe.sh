#!/bin/bash
# coder, 4 December 2026. The single-module translation check of l2_check.sh with an explicit frontend:
#   bash l2_check_fe.sh STAGE_SRC FILE.lm2 SCRATCH FRONTEND
# STAGE_SRC is the src directory of a built stage (its headers exist); FRONTEND is the l2trans.exe to ask -- the new
# frontend of a candidate, where l2_check.sh always takes the accepted one. The command line is that of l2_check.sh
# (`--library --machine <the first function of the module> FILE convert.lm2 primitive.lm2 OUT.lm1`, run from
# STAGE_SRC). Prints "ok NAME" or the first l2trans lines; exits as the translator. A file on purpose: `$var` and
# `$(...)` do not survive the wsl.exe quoting of an inline command.
set -u
SRC=$1
FILE=$2
SC=$3
FE=$4
[ -d "$SRC" ] && [ -f "$FILE" ] && [ -x "$FE" ] || { echo "usage: l2_check_fe.sh STAGE_SRC FILE.lm2 SCRATCH FRONTEND"; exit 2; }
mkdir -p "$SC"
stem=$(basename "$FILE" .lm2)
cp "$FILE" "$SC/$stem.lm2"
first=$(grep -m1 -o "^fn: [A-Za-z_0-9]*" "$SC/$stem.lm2" | cut -c5-)
cd "$SRC" || exit 2
timeout 1200 "$FE" 0 entry 0 -- --library --machine "$first" "$SC/$stem.lm2" l2src/convert.lm2 l2src/primitive.lm2 \
  "$SC/$stem.lm1" > "$SC/$stem.log" 2>&1
rc=$?
if [ $rc = 0 ]
then
  echo "ok $stem"
else
  grep -a "l2trans" "$SC/$stem.log" | head -n 4 | cut -c1-240
fi
exit $rc

#!/bin/bash
# opus, 2026-11-30: translate one changed L2 module alone with the accepted frontend, inside a built stage that holds
# the generated headers, to find L2 errors (unknown types, parse error 13, unit names) in seconds instead of a build.
# The output goes to a scratch directory; the stage is not changed. No machine lock is needed: one frontend process,
# a few hundred MB, under a minute for a kernel module.
#   bash l2_check.sh STAGE_SRC FILE.lm2 [SCRATCH]
# STAGE_SRC: build2/opus-lw/stage-LABEL/src of a stage whose runtime build reached the module (its headers exist).
# Prints "ok" or the first l2trans error; exit as the translator's.
set -u
SRC=$1; FILE=$2; SC=${3:-${TMPDIR:-/tmp}/l2_check}
FE=C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-feh01/l2trans.exe
mkdir -p "$SC"
stem=$(basename "$FILE" .lm2)
cp "$FILE" "$SC/$stem.lm2"
first=$(grep -m1 -o "^fn: [A-Za-z_0-9]*" "$SC/$stem.lm2" | cut -c5-)
cd "$SRC" || exit 2
timeout 1200 "$FE" 0 entry 0 -- --library --machine "$first" "$SC/$stem.lm2" l2src/convert.lm2 l2src/primitive.lm2 \
  "$SC/$stem.lm1" > "$SC/$stem.log" 2>&1
rc=$?
if [ $rc = 0 ]; then echo "ok $stem"; else grep -a "l2trans" "$SC/$stem.log" | head -3; fi
exit $rc

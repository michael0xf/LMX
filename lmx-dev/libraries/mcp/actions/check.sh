#!/bin/sh
# From the checkout root. OUT must not exist.
set -eu
[ "$#" = 2 ] || { echo 'sh lmx-dev/libraries/mcp/actions/check.sh TOOL OUT' >&2; exit 2; }
pkg=lmx-dev/libraries/mcp
sample=$pkg/actions/check
LMX_ACTIONS=1 PROGRAM="$sample/program.lm2" MODULES="$sample/counter.lm2" \
    sh "$pkg/build.sh" "$1" "$2"
python3 -B "$sample/test.py" "$2"

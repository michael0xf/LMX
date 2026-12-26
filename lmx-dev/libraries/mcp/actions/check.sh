#!/bin/sh
# From the checkout root. OUT must not exist.
set -eu
[ "$#" = 2 ] || { echo 'sh lmx-dev/libraries/mcp/actions/check.sh TOOL OUT' >&2; exit 2; }
pkg=lmx-dev/libraries/mcp
sample=$pkg/actions/check
LMX_ACTIONS=1 PROGRAM="$sample/program.lm2" MODULES="$sample/counter.lm2" \
    sh "$pkg/build.sh" "$1" "$2"
tests=lmx-dev/libraries/check
out=$(cd "$2" && pwd)
sh "$tests/build.sh" "$1" "$out/check" 'CounterCheck.suite\run()' \
    "$tests/mcp/mcp_probe.lm2" "$sample/test.lm2"
(cd "$out" && ./check/product/lmx) < "$sample/cases.jsonl"

#!/bin/bash
# run_parser_product.sh CHECKOUT PRODUCT OUT (haiku, 24 December 2026): the parser-set product already built by the acceptance driver, run on
# CHECKOUT's reference (the twenty head-line records); its stdout and stderr and its exit are kept in OUT (a new folder).
set -u
CK=$1; P=$2; OUT=$3
mkdir -p "$OUT" || exit 2
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
( cd "$CK" && ulimit -v 1241088 && env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=parser_set LMX_KERNEL_TEST_OUT="$OUT" timeout 300 "$P" > "$OUT/harness.out" 2> "$OUT/harness.err" ); echo "product exit $?"
echo "PRODUCT-RUN-END $(date +%H:%M:%S)"

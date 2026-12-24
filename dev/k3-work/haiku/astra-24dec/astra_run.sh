#!/bin/bash
# astra_run.sh (haiku, 24 December 2026): the runs of Astra's review items 1 to 5 with the tool of today's main (product 2 of befda36a8, TinyCC),
# the two sum programs of the each-read check, and the parser-set reading of the head lines (each-read/run/run_harness.sh). Output: /tmp/k3-haiku-astra-24dec/.
set -u
CK=/tmp/k3-haiku-tree-befda36a8
TOOL=/tmp/k3-haiku-gen-befda36a8/b/3/lmx
A=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/astra-24dec
E=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/each-read/run
W=/tmp/k3-haiku-astra-24dec
mkdir -p "$W" || exit 2
test -x "$TOOL" || { echo "no tool at $TOOL"; exit 2; }
echo "tool sha256 $(sha256sum "$TOOL" | cut -c1-16) tree $CK"
echo "== item 1: length(sys.operators)"; bash "$A/run_case.sh" "$CK" "$TOOL" "$W/item1" plain "$A/item1_length_operators.lm2"
echo "== item 2: length(sys.noSuchTable)"; bash "$A/run_case.sh" "$CK" "$TOOL" "$W/item2" plain "$A/item2_length_nosuch.lm2"
echo "== item 3: db_ext_fixed"; bash "$A/run_case.sh" "$CK" "$TOOL" "$W/item3" package "$A/item3_db_ext_fixed.lm2" docs/core_catalog/bindings/extensions/sqlite3.lm2 'include: "sqlite3.h"' 'include: "<sqlite3.h>"'
echo "== item 4: axis (probe)"; bash "$A/run_case.sh" "$CK" "$TOOL" "$W/item4" probe "$A/probe_axis.lm2" 'Probe\run'
echo "== item 5: power_no"; bash "$A/run_case.sh" "$CK" "$TOOL" "$W/item5" plain "$A/item5_power_no.lm2"
echo "== sum short: for: (i :int 0) (i < 6) i++"; bash "$A/run_case.sh" "$CK" "$TOOL" "$W/sum_short" plain "$E/sum_short.lm2"
echo "== sum block: for: with its head lines on lines of their own"; bash "$A/run_case.sh" "$CK" "$TOOL" "$W/sum_block" plain "$E/sum_block.lm2"
echo "== parser set: the head lines of each: and for:"; bash "$E/run_harness.sh" /tmp/k3-haiku-read-befda36a8 "$TOOL" /tmp/k3-coder-haiku-read-befda36a8
echo "ASTRA-RUN-END $(date +%H:%M:%S)"

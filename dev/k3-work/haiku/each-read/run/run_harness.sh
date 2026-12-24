#!/bin/bash
# run_harness.sh CHECKOUT TOOL OUT (haiku, 24 December 2026): the parser set's product built by the tool through the acceptance driver (TinyCC),
# then run on CHECKOUT's reference of the parser set; its output (one graph or refusal per record) is in OUT/harness.out.
set -u
CK=$1; TOOL=$2; OUT=$3
bash "$CK/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$CK" "$TOOL" "$OUT" parser_set > "${OUT}.acceptance.out" 2>&1
echo "acceptance: $(tail -n 1 "${OUT}.acceptance.out" | cut -c1-200)"
P=$(ls "$OUT"/*/product/lmx "$OUT"/parser_set/product/lmx 2>/dev/null | head -n 1)
[ -n "$P" ] || { echo "no product of parser_set in $OUT"; exit 2; }
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
mkdir -p "$OUT/harness-run"
( cd "$CK" && ulimit -v 1241088 && env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=parser_set LMX_KERNEL_TEST_OUT="$OUT/harness-run" timeout 300 "$P" > "$OUT/harness.out" 2> "$OUT/harness.err" ); echo "harness exit $?"

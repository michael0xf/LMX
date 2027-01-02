#!/bin/sh
# run_bc78.sh (haiku, 2 January 2027): sonnet's builder variant (builder_continue.lm2 beside this script) on a NEW copy of sonnet's one-road tree /tmp/k3-sonnet-78,
# run with THAT tree's own generation tool (/tmp/k3-coder-fast-sonnet78a/generations/b/3/lmx, FAST-DONE), LMX_CASE_WAY=short. The copy's own builder_continue.lm2 stays;
# the variant is tests/builder_continue_waits.lm2. Output: /tmp/k3-coder-haiku-bc-78-gen (new); a line in results.tsv beside this script.
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/builder-continue
TOOL=/tmp/k3-coder-fast-sonnet78a/generations/b/3/lmx
D=/tmp/k3-haiku-bc-78-gen
OUT=/tmp/k3-coder-haiku-bc-78-gen
ROWS=/tmp/k3-haiku-bc-rows-gen.tsv
[ -x "$TOOL" ] || { echo "no generation tool of sonnet 78: stop"; exit 3; }
[ -e "$(dirname "$TOOL")/lmx.lmx" ] || { echo "no lmx.lmx beside the generation tool: stop"; exit 3; }
[ -e "$D" ] && { echo "exists $D: stop"; exit 4; }
[ -e "$OUT" ] && { echo "exists $OUT: stop"; exit 4; }
cp -a /tmp/k3-sonnet-78 "$D" || { echo "copy failed"; exit 5; }
cp "$HERE/builder_continue.lm2" "$D/lmx-dev/kernel-3/tests/builder_continue_waits.lm2" || exit 6
printf 'builder_continue_waits\tbuilder_continue_waits.lm2\tBuilderContinueCheck\\run\t0\tsonnet 78 variant, with the tool of the 78 generations\n' > "$ROWS" || exit 6
LMX_CASE_WAY=short timeout 3000 bash "$D/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$D" "$TOOL" "$OUT" --table "$ROWS" --jobs 1 > "$OUT.log" 2>&1
code=$?
res=$(cat "$OUT/builder_continue_waits/result.tsv" 2>/dev/null | tr '\n' ' ' | cut -c1-240)
printf '78\tgen\t%s\n' "$res" >> "$HERE/results.tsv"
echo "78 gen acceptance exit $code: $res"
echo "run_bc78 end"

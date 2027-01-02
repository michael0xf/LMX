#!/bin/sh
# run_bc.sh TOOL TAG (haiku, 2 January 2027): sonnet's builder variant (builder_continue.lm2 beside this script) on NEW copies of sonnet's two trees, /tmp/k3-sonnet-78-base
# (the old road, direct) and /tmp/k3-sonnet-78 (one road, his fix). Each copy gets the variant as tests/builder_continue_waits.lm2 (the copies' own
# builder_continue.lm2 stays as it is), and the row BuilderContinueCheck\run is run with TOOL, LMX_CASE_WAY=short (so the copy's kernel takes part).
# Output: /tmp/k3-coder-haiku-bc-<base|78>-TAG (new); results.tsv beside this script gets one line per copy.
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/builder-continue
TOOL=${1:?usage: run_bc.sh TOOL TAG}
TAG=${2:?usage: run_bc.sh TOOL TAG}
ROWS=/tmp/k3-haiku-bc-rows-$TAG.tsv
printf 'builder_continue_waits\tbuilder_continue_waits.lm2\tBuilderContinueCheck\\run\t0\tsonnet 78 variant: the waiting-list steps between built and continued\n' > "$ROWS" || exit 5
for c in base 78; do
    SRC=/tmp/k3-sonnet-78-base
    [ "$c" = 78 ] && SRC=/tmp/k3-sonnet-78
    D=/tmp/k3-haiku-bc-$c-$TAG
    OUT=/tmp/k3-coder-haiku-bc-$c-$TAG
    [ -e "$D" ] && { echo "exists $D: stop"; exit 3; }
    [ -e "$OUT" ] && { echo "exists $OUT: stop"; exit 3; }
    cp -a "$SRC" "$D" || { echo "copy of $SRC failed"; exit 4; }
    cp "$HERE/builder_continue.lm2" "$D/lmx-dev/kernel-3/tests/builder_continue_waits.lm2" || exit 5
    LMX_CASE_WAY=short timeout 3000 bash "$D/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$D" "$TOOL" "$OUT" --table "$ROWS" --jobs 1 > "$OUT.log" 2>&1
    code=$?
    res=$(cat "$OUT/builder_continue_waits/result.tsv" 2>/dev/null | tr '\n' ' ' | cut -c1-240)
    printf '%s\t%s\t%s\n' "$c" "$TAG" "$res" >> "$HERE/results.tsv"
    echo "$c $TAG acceptance exit $code: $res"
done
echo "run_bc end"

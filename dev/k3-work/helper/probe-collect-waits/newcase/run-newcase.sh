#!/bin/sh
# helper, 24 December 2026: mac-opus's new collect_waits case (commit 8359d088f) on join193 by the acceptance driver, one case; then the
# program-only copy of its product (p1-one.sh, the copy's root is this checkout). The words that the queue prints are kept in results/.
# The case's old file is removed from the checkout's copy of tests/ (both define the module CollectWaits).
set -u
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
RUN=/tmp/k3-helper-newcase
T=/tmp/k3-tree-opus-j193
TOOL=/tmp/k3-coder-fast-j193/generations/b/3/lmx
OUT=/tmp/k3-coder-helper-newcase/out
RES=$H/run/newcase/results
rm -rf "$RUN" "$OUT" "$RES"
mkdir -p "$RUN/checkout/lmx-dev" "$(dirname "$OUT")" "$RES"
cp -r "$T/lmx-dev/kernel-3" "$RUN/checkout/lmx-dev/kernel-3" || exit 2
rm -f "$RUN/checkout/lmx-dev/kernel-3/tests/collect_waits.lm2"
cp "$H/run/newcase/collect_waits_new.lm2" "$RUN/checkout/lmx-dev/kernel-3/tests/collect_waits_new.lm2" || exit 2
ln -s "$T/third_party" "$RUN/checkout/third_party"
ln -s "$T/tools" "$RUN/checkout/tools"
printf '%s\t%s\t%s\t%s\t%s\n' collect_waits_new collect_waits_new.lm2 'CollectWaits\run' 0 'mac-opus 8359d088f' > "$RUN/rows.tsv"
bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/acceptance_by_tool_wsl.sh "$RUN/checkout" "$TOOL" "$OUT" --table "$RUN/rows.tsv" collect_waits_new > "$RES/driver.txt" 2>&1 || true
cp "$OUT/results.tsv" "$RES/results.tsv" 2>/dev/null || true
cp "$OUT/collect_waits_new/run.out" "$RES/full.out" 2>/dev/null || true
cp "$OUT/collect_waits_new/run.err" "$RES/full.err" 2>/dev/null || true
TREE="$RUN/checkout" sh "$H/p1list/p1-one.sh" "$OUT/collect_waits_new" "$RUN/copy" || true
cp "$RUN/copy/run.out" "$RES/copy.out" 2>/dev/null || true
cp "$RUN/copy/run.err" "$RES/copy.err" 2>/dev/null || true
cp "$RUN/copy/exit.txt" "$RES/copy-exit.txt" 2>/dev/null || true
cp "$RUN/copy/status" "$RES/copy-status.txt" 2>/dev/null || true
rm -rf "$RUN" "$OUT"
echo "newcase done"

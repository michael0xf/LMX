#!/bin/sh
# helper, 24 December 2026: the probe of collect_waits on join188 (its tree and its generation 2 tool): the probe variant (prints `said` and
# whether the arena holds a wait) is run in full by the acceptance driver, then its product is copied the way p1-one.sh copies a case
# (program-only text, kernel_end 0). Both outputs are kept in run/probe/results for comparison.
set -u
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
RUN=/tmp/k3-helper-probe
T=/tmp/k3-tree-opus-j188
TOOL=/tmp/k3-coder-fast-j188/generations/b/3/lmx
OUT=/tmp/k3-coder-helper-probe/out
RES=$H/run/probe/results
python3 "$H/run/probe/probe.py" || exit 2
rm -rf "$RUN" "$OUT" "$RES"
mkdir -p "$RUN/checkout/lmx-dev" "$(dirname "$OUT")" "$RES"
cp -r "$T/lmx-dev/kernel-3" "$RUN/checkout/lmx-dev/kernel-3" || exit 2
cp "$H/run/probe/collect_waits_probe.lm2" "$RUN/checkout/lmx-dev/kernel-3/tests/collect_waits_probe.lm2"
ln -s "$T/third_party" "$RUN/checkout/third_party"
ln -s "$T/tools" "$RUN/checkout/tools"
printf '%s\t%s\t%s\t%s\t%s\n' collect_waits_probe collect_waits_probe.lm2 'CollectWaits\run' 0 'probe' > "$RUN/rows.tsv"
bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/acceptance_by_tool_wsl.sh "$RUN/checkout" "$TOOL" "$OUT" --table "$RUN/rows.tsv" collect_waits_probe > "$RES/driver.txt" 2>&1 || true
cp "$OUT/results.tsv" "$RES/results.tsv" 2>/dev/null || true
cp "$OUT/collect_waits_probe/run.out" "$RES/full.out" 2>/dev/null || true
cp "$OUT/collect_waits_probe/run.err" "$RES/full.err" 2>/dev/null || true
sh "$H/p1list/p1-one.sh" "$OUT/collect_waits_probe" "$RUN/copy" || true
cp "$RUN/copy/run.out" "$RES/copy.out" 2>/dev/null || true
cp "$RUN/copy/run.err" "$RES/copy.err" 2>/dev/null || true
cp "$RUN/copy/exit.txt" "$RES/copy-exit.txt" 2>/dev/null || true
cp "$RUN/copy/status" "$RES/copy-status.txt" 2>/dev/null || true
rm -rf "$RUN" "$OUT"
echo "probe done"

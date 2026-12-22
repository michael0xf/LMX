#!/bin/sh
# run-probes.sh (helper, 22 December 2026): the three probes of the record form, one translation of the kernel each, one
# after another (--jobs 1), by the acceptance driver of tools/lmx_dev; run only after Haiku's GO (the record-probes window).
#   sh run-probes.sh RUN
# RUN is the WSL folder dev/k3-work/helper/run/steps (it holds base.tar: git archive of BASE 81b224b20, lmx-dev/kernel-3).
# The probe tree is RUN/probes-tree: the base kernel plus the three test files of dev/k3-work/helper/kernel-3/tests/.
# The driver's out folder must stand under /tmp/k3-coder-* (its rule); this one is /tmp/k3-coder-helper-probes, helper's own.
REPO=/mnt/c/Nyasha_Planet/LMX
R=$1
TREE=$R/probes-tree
OUT=/tmp/k3-coder-helper-probes
rm -rf "$TREE"
mkdir -p "$TREE"
tar -xf "$R/base.tar" -C "$TREE" || { echo "STOP: base.tar does not extract"; exit 1; }
cp "$REPO/dev/k3-work/helper/kernel-3/tests/record_probe_array.lm2" \
   "$REPO/dev/k3-work/helper/kernel-3/tests/record_probe_zero_c.lm2" \
   "$REPO/dev/k3-work/helper/kernel-3/tests/record_probe_zero_plain.lm2" \
   "$TREE/lmx-dev/kernel-3/tests/" || { echo "STOP: probe files missing"; exit 1; }
rm -rf "$OUT"
mkdir -p "$OUT"
bash "$REPO/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE/lmx-dev/kernel-3" /home/mtk/k3-tool/lmx "$OUT" --jobs 1 \
  --table "$REPO/dev/k3-work/helper/probes/record-probes.tsv" record_probe_array record_probe_zero_c record_probe_zero_plain
code=$?
echo "driver exit $code"
echo "--- results:"
cat "$OUT/results.tsv" 2>/dev/null
echo "--- the generated C of the array probe, the lines that declare facts or seen:"
for f in "$OUT"/record_probe_array/*.c; do
  [ -f "$f" ] && grep -n -E "facts|seen" "$f" | head -n 12
done
echo "(end of probes)"

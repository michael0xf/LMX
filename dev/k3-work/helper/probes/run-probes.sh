#!/bin/sh
# run-probes.sh (helper, 22 December 2026): ONE probe of the record form per call, one translation of the kernel by the
# acceptance driver of tools/lmx_dev, jobs 1; run only in a slot Haiku gives (one translation at a time beside coder's cycle).
#   sh run-probes.sh RUN CASE
#   RUN   the WSL folder dev/k3-work/helper/run/steps (it holds base.tar: git archive of BASE 81b224b20, lmx-dev/kernel-3)
#   CASE  record_probe_array, record_probe_zero_c, record_probe_zero_plain or record_probe_layout
# The probe tree is rebuilt on every call: RUN/probes-tree = the base kernel, the layout overlay of
# dev/k3-work/helper/kernel-3/kernel/layout.lm2 (the record CellAsked), and the probe files of dev/k3-work/helper/kernel-3/tests/.
# The driver's out folder must stand under /tmp/k3-coder-* (its rule): /tmp/k3-coder-helper-probes-CASE, helper's own; the driver
# makes it, so it must not exist when the driver starts.
# The GNU time fields are those of the whole driver call for the case: the translation, the TinyCC build and the run.
# A translation starts only with free memory >= 1500 MiB (Haiku's rule).
REPO=/mnt/c/Nyasha_Planet/LMX
R=$1
CASE=$2
TREE=$R/probes-tree
OUT=/tmp/k3-coder-helper-probes-$CASE
LOG=$R/probes-$CASE.log
avail() { free -m | awk '/Mem:/{print $7}'; }
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
: > "$LOG"
case "$CASE" in
  record_probe_array|record_probe_zero_c|record_probe_zero_plain|record_probe_layout) ;;
  *) echo "STOP: not a probe case: $CASE"; exit 2 ;;
esac
rm -rf "$TREE"
mkdir -p "$TREE"
tar -xf "$R/base.tar" -C "$TREE" || { say "STOP: base.tar does not extract"; exit 1; }
cp "$REPO"/dev/k3-work/helper/kernel-3/tests/record_probe_*.lm2 "$TREE/lmx-dev/kernel-3/tests/" || { say "STOP: probe files missing"; exit 1; }
cp "$REPO/dev/k3-work/helper/kernel-3/kernel/layout.lm2" "$TREE/lmx-dev/kernel-3/kernel/layout.lm2" || { say "STOP: layout overlay missing"; exit 1; }
say "probe tree made from base.tar, the layout overlay and the probe files"
while [ "$(avail)" -lt 1500 ]; do
  say "wait: available $(avail) MiB, below 1500"
  sleep 10
done
rm -rf "$OUT"
say "start $CASE load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
/usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$R/probes-$CASE.time" \
  bash "$REPO/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" /home/mtk/k3-tool/lmx "$OUT" --jobs 1 \
  --table "$REPO/dev/k3-work/helper/probes/record-probes.tsv" "$CASE" > "$R/probes-$CASE.out" 2>&1
code=$?
say "end $CASE driver exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$R/probes-$CASE.time" 2>/dev/null)] load=$(cut -d' ' -f1-3 /proc/loadavg)"
say "results: $(tr '\n' ' ' < "$OUT/results.tsv" 2>/dev/null | cut -c1-500)"
echo "--- driver output (tail):"
tail -n 12 "$R/probes-$CASE.out"
echo "--- generated C of $CASE, the lines that declare the record or its uses:"
for f in $(find "$OUT" -name '*.c' 2>/dev/null | head -n 4); do
  echo "== $f"
  grep -n -E "facts|seen|asked|CellFacts|CellAsked|KernelAssociationFields facts" "$f" | head -n 16
done
echo "(end of $CASE)"

#!/bin/sh
# probe-name-length.sh (helper, 29 December 2026; opus after step 1): the fx test fxk_raise, import: NAME.*, and the package fx.lm2 byte for byte under the folder
# and the file NAME, for seven names (name-probe.tsv). The programs nprobe_01..07 are the same test with its first line changed (made by sed from
# lmx-dev/kernel-3/tests/fxk_raise.lm2). Tool 232 (tool-gcc, short way). Expected exit 8 for each. Words of a refusal are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
TOOL=/tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx
export LMX_CASE_WAY=short
OUT=/tmp/k3-coder-helper-name-probe
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
mkdir -p "$T/lmx-dev/kernel-3/programs" || exit 2
PAIRS="01:fxa 02:abcdefgh 03:abcdefghij 04:abcdefghijk 05:fxprint 06:helpprint 07:helperprint"
for p in $PAIRS; do
  c=${p%%:*}
  N=${p#*:}
  mkdir -p "$T/lmx-dev/libraries/$N" || exit 2
  cp "$REPO/lmx-dev/libraries/fx/fx.lm2" "$T/lmx-dev/libraries/$N/$N.lm2" || exit 2
  cp "$D/programs/nprobe_$c.lm2" "$T/lmx-dev/kernel-3/programs/" || exit 2
done
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --jobs 2 --table "$D/name-probe.tsv" nprobe_01 nprobe_02 nprobe_03 nprobe_04 nprobe_05 nprobe_06 nprobe_07
echo "== name probe harness exit $?"
for p in $PAIRS; do
  c=${p%%:*}
  N=${p#*:}
  echo "-- nprobe_$c ($N): $(head -c 160 "$OUT/nprobe_$c/tool.out" 2>/dev/null | tr '\n' ' ')"
done
echo "== name probe done $(date +%H:%M:%S)"

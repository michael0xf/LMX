#!/bin/sh
# probe-tests-location.sh (helper, 29 December 2026): the package probes with their programs in tests/. The location control showed that the same fx test passes
# from tests/ and refuses from programs/. E: fx.lm2 with the group block after its last line (print/front/fx_end.lm2); F: the block before the include (print/front/fx_front.lm2);
# H: the repo's two-level helperprint. Each case puts its package into the probe tree and its program into the tree's tests/, then one harness call on tool 232
# (tool-gcc, short way). The repo's fx and helperprint are put back at the end. Words of a refusal are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
TOOL=/tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx
TABLE=$D/tests-probe.tsv
export LMX_CASE_WAY=short
mkdir -p "$T/lmx-dev/libraries/fx" "$T/lmx-dev/libraries/helperprint" "$T/lmx-dev/kernel-3/tests" || exit 2

run_case() {
  name=$1
  OUT=/tmp/k3-coder-helper-tests-$name
  [ -e "$OUT" ] && { echo "out exists: $OUT"; return 2; }
  cp "$D/tests-probe/$name.lm2" "$T/lmx-dev/kernel-3/tests/" || return 2
  bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --jobs 1 --table "$TABLE" "$name"
  echo "== $name harness exit $?"
  echo "-- $name tool.out: $(head -c 200 "$OUT/$name/tool.out" 2>/dev/null | tr '\n' ' ')"
  echo "-- $name run.out bytes: $(wc -c < "$OUT/$name/run.out" 2>/dev/null)"
}

cp "$D/front/fx_end.lm2" "$T/lmx-dev/libraries/fx/fx.lm2" || exit 2
run_case tp_end
cp "$D/front/fx_front.lm2" "$T/lmx-dev/libraries/fx/fx.lm2" || exit 2
run_case tp_front
cp "$REPO/lmx-dev/libraries/fx/fx.lm2" "$T/lmx-dev/libraries/fx/fx.lm2" || exit 2
cp "$REPO/lmx-dev/libraries/helperprint/helperprint.lm2" "$T/lmx-dev/libraries/helperprint/helperprint.lm2" || exit 2
run_case tp_helper
cp "$REPO/lmx-dev/libraries/fx/fx.lm2" "$T/lmx-dev/libraries/fx/fx.lm2" || exit 2
echo "== tests location probe done $(date +%H:%M:%S)"

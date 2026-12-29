#!/bin/sh
# probe-fx-control.sh (helper, 29 December 2026; a control for the package experiment): fx's own rows fxk_raise (expected 8) and fx_array (expected 0) of the repo's
# acceptance table, with their tests and fx.lm2 copied into the probe tree, through the same harness on tool 232 (tool-gcc of jm232). If they pass here, the import of a
# package works in this tree and the problem is in helperprint or its program; if they refuse with the same words, the import of these forms is not written yet.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
cp "$REPO/tools/lmx_dev/acceptance_cases.tsv" "$T/tools/lmx_dev/" || exit 2
mkdir -p "$T/lmx-dev/kernel-3/tests" "$T/lmx-dev/libraries/fx" || exit 2
cp "$REPO/lmx-dev/kernel-3/tests/fxk_raise.lm2" "$REPO/lmx-dev/kernel-3/tests/fx_array.lm2" "$T/lmx-dev/kernel-3/tests/" || exit 2
cp "$REPO/lmx-dev/libraries/fx/fx.lm2" "$T/lmx-dev/libraries/fx/" || exit 2
OUT=/tmp/k3-coder-helper-fx-control-r1
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 2 fxk_raise fx_array
echo "== harness exit $?"
for c in fxk_raise fx_array; do echo "-- $c tool.out: $(head -c 300 "$OUT/$c/tool.out" 2>/dev/null | tr '\n' ' ')"; done
echo "== fx control done $(date +%H:%M:%S)"

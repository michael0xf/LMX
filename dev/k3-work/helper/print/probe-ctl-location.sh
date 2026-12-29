#!/bin/sh
# probe-ctl-location.sh (helper, 29 December 2026; the location control after the name probe): T1 ctl/ctl_tests_fx.lm2 into the tree's tests (with package fx, from the repo);
# T2 ctl/ctl_tests_fxa.lm2 into the tree's tests (import fxa.*, package fxa, which the name probe put into the tree); T3 programs/ctl_programs_fx.lm2 into the tree's programs
# (import fx.*, package fx). Tool 232 (tool-gcc, short way). Expected exit 8 for each row. Words of a refusal are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
TOOL=/tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx
export LMX_CASE_WAY=short
OUT=/tmp/k3-coder-helper-ctl-location
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
[ -f "$T/lmx-dev/libraries/fxa/fxa.lm2" ] || { echo "no fxa package in the tree"; exit 2; }
cp "$D/ctl/ctl_tests_fx.lm2" "$D/ctl/ctl_tests_fxa.lm2" "$T/lmx-dev/kernel-3/tests/" || exit 2
cp "$D/programs/ctl_programs_fx.lm2" "$T/lmx-dev/kernel-3/programs/" || exit 2
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --jobs 2 --table "$D/ctl-probe.tsv" ctl_tests_fx ctl_tests_fxa ctl_programs_fx
echo "== ctl location harness exit $?"
for c in ctl_tests_fx ctl_tests_fxa ctl_programs_fx; do
  echo "-- $c: $(head -c 160 "$OUT/$c/tool.out" 2>/dev/null | tr '\n' ' ')"
done
echo "== ctl location done $(date +%H:%M:%S)"

#!/bin/sh
# probe-step-hp.sh (helper, 29 December 2026; opus's step 1 and mac-sonnet's decisive experiment, one room job, in order). A) the package folder helperprint holds the
# repo's fx.lm2 byte for byte; the test fxk_raise with import: helperprint.* (expected 8). B) the tree's copy of fx.lm2 with the two groups of helperprint appended
# (the fx folder of the tree only; the repo's fx is not changed), the program with import: fx.* calling HelperPrint\print(42) (expected 42). Tool 232 (tool-gcc,
# short way). After B the repo's fx.lm2 is put back into the tree. Words of a refusal are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
TOOL=/tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx
export LMX_CASE_WAY=short
mkdir -p "$T/lmx-dev/libraries/helperprint" "$T/lmx-dev/libraries/fx" "$T/lmx-dev/kernel-3/programs" || exit 2

# A: the package named helperprint, its content fx.lm2 byte for byte
cp "$REPO/lmx-dev/libraries/fx/fx.lm2" "$T/lmx-dev/libraries/helperprint/helperprint.lm2" || exit 2
cp "$D/programs/fxk_raise_hp.lm2" "$T/lmx-dev/kernel-3/programs/" || exit 2
OUTA=/tmp/k3-coder-helper-step-hp-A
[ -e "$OUTA" ] && { echo "out exists: $OUTA"; exit 2; }
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUTA" --jobs 1 --table "$D/print-step-hp.tsv" fxk_raise_hp
echo "== A harness exit $?"
echo "-- A tool.out: $(head -c 300 "$OUTA/fxk_raise_hp/tool.out" 2>/dev/null | tr '\n' ' ')"

# B: the tree's fx package with the two groups appended
cat "$REPO/lmx-dev/libraries/fx/fx.lm2" "$D/append-hp.lm2" > "$T/lmx-dev/libraries/fx/fx.lm2" || exit 2
cp "$D/programs/pr_pkg_path_run_fx.lm2" "$D/programs/pr_pkg_path_run_fx.out" "$T/lmx-dev/kernel-3/programs/" || exit 2
OUTB=/tmp/k3-coder-helper-step-hp-B
[ -e "$OUTB" ] && { echo "out exists: $OUTB"; exit 2; }
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUTB" --jobs 1 --table "$D/print-step-hp.tsv" pr_pkg_path_run_fx
echo "== B harness exit $?"
echo "-- B tool.out: $(head -c 300 "$OUTB/pr_pkg_path_run_fx/tool.out" 2>/dev/null | tr '\n' ' ')"

# put the repo's fx package back into the tree
cp "$REPO/lmx-dev/libraries/fx/fx.lm2" "$T/lmx-dev/libraries/fx/fx.lm2"
echo "== step hp done $(date +%H:%M:%S)"

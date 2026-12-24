#!/bin/bash
# wrapper_w2.sh (haiku, 24 December 2026): the count's wrapper with the packages of the recipe read beside its components (acceptance_run.lm2,
# the tool's read as tool.lm2:689), built over f9373e0f9 into W2; then run on the three rows with `packages: numbers;` (387 decimal_ops, 390 power_check,
# 391 operator_branches), on the two that rest on the C door (388 decimal_values, 389 decimal_compare, listed apart), and on four rows without packages
# (4 lexer, 157 branch_copy, 88 postfix_update, 277 running_answer) that must keep their outcome of the count. Probe base: /tmp/k3-haiku-pk-probe3.
set -u
GEN=/tmp/k3-haiku-count-j192/gen
TREE=/tmp/k3-haiku-tree-f9373e0f9
W2=/tmp/k3-haiku-count-j192-w2
C=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run
mkdir -p "$W2" || exit 2
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/wrapper/build_wrapper_wsl.sh "$GEN" "$W2/wrapper" "$TREE" > "$W2/wrapper-build.out" 2>&1
echo "build exit $?: $(tail -n 1 "$W2/wrapper-build.out" | cut -c1-160)"
P=/tmp/k3-haiku-pk-probe3
mkdir -p "$P/full" || exit 2
ln -sfn "$W2/wrapper" "$P/wrapper"
ln -sfn "$GEN" "$P/gen"
cp /tmp/k3-haiku-count-j192/population.tsv "$P/population.tsv"
cp /tmp/k3-haiku-count-j192/kernel-id "$P/kernel-id"
printf '%s\n' 387 390 391 388 389 4 157 88 277 | xargs -P 4 -I{} bash "$C/case_one.sh" "$P" "$TREE" {}
echo "W2-END $(date +%H:%M:%S)"

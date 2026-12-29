#!/bin/sh
# base232.sh (helper, 29 December 2026; opus's order 1, after «table ended»): the judge's base on the release 232 (k3-tool COMMIT 7a222fa51): translate_cost.sh
# gives the start and the translation of the 7-line program with C, instructions, cpu, wall and peak. The tree is the main checkout (its tools/lmx_dev/target_row.sh
# holds the flags of the build). Output: /tmp/k3-helper-judge/base232.tsv (WSL).
set -u
mkdir -p /tmp/k3-helper-judge || exit 2
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/tools/lmx_dev/translate_cost.sh /home/mtk/k3-tool /mnt/c/Nyasha_Planet/LMX > /tmp/k3-helper-judge/base232.tsv 2> /tmp/k3-helper-judge/base232.err
code=$?
echo "== base232: exit $code"
cat /tmp/k3-helper-judge/base232.tsv

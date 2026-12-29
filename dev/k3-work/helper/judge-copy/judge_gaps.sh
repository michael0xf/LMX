#!/bin/sh
# judge_gaps.sh (helper, 29 December 2026; sonnet's judge on the 233 tool): the two runs of judge.sh with LM_GAPS=1, which prints the GAPS lines (the unreached
# records by kind, the count in brackets). The spoiled run adds ONE unreached Structure to the owner arena before the count (LM_SPOIL=1, this copy only).
# The raw outputs: /tmp/k3-judge-base233g.txt and /tmp/k3-judge-spoil233g.txt; the translation runs: /tmp/k3-coder-sonnet-tr-base233g/out/run.txt and -spoil233g.
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-copy
TOOL=/tmp/k3-fifth-v233g/b/3
TREE=/tmp/k3-tree-sonnet-232
LM_GAPS=1 bash "$J/judge.sh" "$TOOL" "$TREE" base233g
echo "== base done $(date +%H:%M:%S)"
LM_GAPS=1 LM_SPOIL=1 bash "$J/judge.sh" "$TOOL" "$TREE" spoil233g
echo "== spoil done $(date +%H:%M:%S)"

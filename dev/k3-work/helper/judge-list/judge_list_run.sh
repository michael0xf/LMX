#!/bin/sh
# judge_list_run.sh (helper, 29 December 2026; sonnet's question): the judge with every unreached record listed and its allocation site (judge-list/patch_arena.py),
# on the 233 tool, LM_GAPS=1. The start listing: /tmp/k3-judge-list233.txt (the GAP_RECORD lines before each GAPS used= line); the listing after the program text:
# /tmp/k3-coder-sonnet-tr-list233/out/run.txt (the same lines before each APPEND report). Done line: == list done.
export LM_GAPS=1
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-list/judge.sh /tmp/k3-fifth-v233g/b/3 /tmp/k3-tree-sonnet-232 list233
echo "== list done $(date +%H:%M:%S)"

#!/bin/sh
# count228-run.sh (haiku, 28 Dec 2026): the count on the 228 C (count228.sh) and the graph-inputs lines of the verdict of the all-in-one
# generations (/tmp/k3-coder-fast-haiku-all, run-all.sh of two-returns). Read-only in WSL. Run through room_wsl_q.sh only.
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/graph-inputs/count228.sh
echo "== verdict of the all-in-one generations (haiku-all):"
V=/tmp/k3-coder-fast-haiku-all/generations/verdict.txt
if [ -f "$V" ]; then grep -E 'kernel methods|GENERATIONS|GRAPH|verdict=|product 1' "$V" | cut -c1-200; else echo "no verdict file: $V"; fi
echo "count228-run done"

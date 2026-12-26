#!/bin/sh
# run_bare223_v2.sh (mac-haiku, 26 December 2026): the bare form (k)v++ with Pair given a value (occ_bare2.lm2), on base 223, both roads.
# One memory-window job. The outputs are small; words and exit codes are the answer.
set -u
I=dev/k3-work/mac-haiku/catch-223/item10
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
K=build/mac-haiku/base223/lmx-dev/kernel-3
T=build/mac-haiku/base223/gen/b/3/lmx
O=build/mac-haiku/item10-bare2-223
mkdir -p $O
python3 -B "$RUN" "$K" "$T" "$I/occ_bare2.lm2" 'Probe\run' "$O/tr-occ_bare2" < /dev/null > "$O/tr-occ_bare2.log" 2>&1
python3 -B "$RUN" "$K" "$T" "$I/occ_bare2_interpreted.lm2" - "$O/in-occ_bare2" < /dev/null > "$O/in-occ_bare2.log" 2>&1
echo "done: $O"

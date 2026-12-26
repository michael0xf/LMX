#!/bin/sh
# run_bare223.sh (mac-haiku, 26 December 2026): the bare form (k)v++ of item 10 on base 223, both roads. One memory-window job.
set -u
I=dev/k3-work/mac-haiku/catch-223/item10
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
K=build/mac-haiku/base223/lmx-dev/kernel-3
T=build/mac-haiku/base223/gen/b/3/lmx
O=build/mac-haiku/item10-bare223
mkdir -p $O
python3 -B "$RUN" "$K" "$T" "$I/occ_bare.lm2" 'Probe\run' "$O/tr-occ_bare" < /dev/null > "$O/tr-occ_bare.log" 2>&1
python3 -B "$RUN" "$K" "$T" "$I/occ_bare_interpreted.lm2" - "$O/in-occ_bare" < /dev/null > "$O/in-occ_bare.log" 2>&1
echo "done: $O"

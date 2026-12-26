#!/bin/sh
# run_base223.sh (mac-haiku, 26 December 2026): item 10's two programs on base 223, the translator road (Probe\run) and the interpreter
# road (the twin, a letter). One memory-window job. The outputs are small; words and exit codes are the answer.
set -u
I=dev/k3-work/mac-haiku/catch-223/item10
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
K=build/mac-haiku/base223/lmx-dev/kernel-3
T=build/mac-haiku/base223/gen/b/3/lmx
O=build/mac-haiku/item10-base223
mkdir -p $O
for n in occ_incr occ_const; do
  python3 -B "$RUN" "$K" "$T" "$I/$n.lm2" 'Probe\run' "$O/tr-$n" < /dev/null > "$O/tr-$n.log" 2>&1
  python3 -B "$RUN" "$K" "$T" "$I/${n}_interpreted.lm2" - "$O/in-$n" < /dev/null > "$O/in-$n.log" 2>&1
done
echo "done: $O"

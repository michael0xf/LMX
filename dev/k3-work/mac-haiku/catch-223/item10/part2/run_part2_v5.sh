#!/bin/sh
# run_part2_v5.sh (mac-haiku, 26 December 2026): the part-2 runtime cases on the v5 product (name in the statement refusal too), both roads. One memory-window job.
set -u
P=dev/k3-work/mac-haiku/catch-223/item10/part2
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
MK=dev/k3-work/mac-haiku/catch-223/proof/make_twin.py
K=build/mac-haiku/item10-occ5-root
T=build/mac-haiku/item10-occ5-gen/b/3/lmx
O=build/mac-haiku/occ-part2/v5
mkdir -p $O
for n in p12a_runtime_composite p12b_runtime_bare; do
  python3 -B "$RUN" "$K" "$T" "$P/$n.lm2" 'Probe\run' "$O/tr-$n" < /dev/null > "$O/tr-$n.log" 2>&1
  python3 -B "$RUN" "$K" "$T" "$P/${n}_interpreted.lm2" - "$O/in-$n" < /dev/null > "$O/in-$n.log" 2>&1
done
echo "done: $O"

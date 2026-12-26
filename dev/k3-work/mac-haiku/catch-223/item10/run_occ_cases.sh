#!/bin/sh
# run_occ_cases.sh LABEL KERNEL_ROOT PRODUCT (mac-haiku, 26 December 2026): item 10's rows p1-p11 and the neighbour tests with ++, += and const,
# on one product: the translator by each case's entry; the interpreter by its letter twin where the file has a Probe block. One memory-window job.
set -u
L=$1; K=$2; T=$3
C=dev/k3-work/mac-haiku/catch-223/item10
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
MK=dev/k3-work/mac-haiku/catch-223/proof/make_twin.py
O=build/mac-haiku/occ-cases/$L
mkdir -p $O
tidy() { find "$1" -mindepth 1 ! -name program.out -delete 2>/dev/null; find "$1" -mindepth 1 -type d -empty -delete 2>/dev/null; }
while IFS="$(printf '\t')" read -r N SRC ENTRY PROBE; do
  [ -n "$N" ] || continue
  if [ "$ENTRY" != "-" ]; then
    python3 -B "$RUN" "$K" "$T" "$SRC" "$ENTRY" "$O/tr-$N" < /dev/null > "$O/tr-$N.log" 2>&1; tidy "$O/tr-$N"
  fi
  if [ "$PROBE" = "1" ]; then
    python3 -B "$MK" "$SRC" "$O/$N"_interp.lm2 > /dev/null 2>&1
    python3 -B "$RUN" "$K" "$T" "$O/$N"_interp.lm2 - "$O/in-$N" < /dev/null > "$O/in-$N.log" 2>&1; tidy "$O/in-$N"
  fi
done < $C/cases.txt
echo "done: $O"

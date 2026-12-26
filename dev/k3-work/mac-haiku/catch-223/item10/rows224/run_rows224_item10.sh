#!/bin/sh
# run_rows224_item10.sh (mac-haiku, 26 December 2026): rows p1-p8 of item 10, both roads, over the 224 base: first the unpatched product on
# its root, then the product with items 7 v5 and group v4 on its root. One memory-window job. Outputs: words, exit codes, program output.
set -u
I=dev/k3-work/mac-haiku/catch-223/item10/rows224
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
O=build/mac-haiku/item10-rows224
mkdir -p $O
tidy() { find "$1" -mindepth 1 ! -name program.out -delete 2>/dev/null; find "$1" -mindepth 1 -type d -empty -delete 2>/dev/null; }
run_set() {
  D=$O/$1; mkdir -p $D
  for n in item10_p1_pairs item10_p2_const_assign item10_p3_const_incr item10_p4_const_pair_incr item10_p5_const_pair_decr item10_p6_const_pair_plus item10_p7_explicit_incr item10_p8_explicit_assign; do
    python3 -B "$RUN" "$2" "$3" "$I/$n.lm2" 'Probe\run' "$D/tr-$n" < /dev/null > "$D/tr-$n.log" 2>&1; tidy "$D/tr-$n"
    python3 -B "$RUN" "$2" "$3" "$I/${n}_interpreted.lm2" - "$D/in-$n" < /dev/null > "$D/in-$n.log" 2>&1; tidy "$D/in-$n"
  done
}
run_set base build/mac-haiku/item10-root224 build/mac-haiku/join224-full/base-gen/b/3/lmx
run_set both build/mac-haiku/item10-root224-both build/mac-haiku/join224-full/both-gen/b/3/lmx
echo "done: $O"

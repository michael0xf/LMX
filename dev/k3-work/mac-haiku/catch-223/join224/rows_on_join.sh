#!/bin/sh
# rows_on_join.sh (mac-haiku, 26 December 2026): the acceptance rows of the join 224 base (the whole kernel-3 of b194e2387 with the
# join's kernel files over it), unpatched product against the product with item 7 v5 and group v4. The interpreter twins of the item-7
# proof, the post, the eight refusal rows, the 31 catch rows, the two group probes on the translator, and the merge with a null source.
# Each test is copied outside tests first; after each run only its program output and log are kept. One memory-window job.
set -u
A=dev/k3-work/mac-haiku/catch-223
G=$A/group
O=build/mac-haiku/rows-join224
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
PR=dev/k3-work/cloud-fable-3/programs
TWINS="$A/no-handler/n1a_null_read_interpreted.lm2 $A/no-handler/n1c_division_interpreted.lm2 $A/proof/n2_caller_catch_interpreted.lm2 $A/translator/twins/t1_division_interpreted.lm2 $A/translator/twins/t2_remainder_interpreted.lm2 $A/translator/twins/t3_index_literal_interpreted.lm2 $A/translator/twins/t4_index_variable_interpreted.lm2 $A/translator/twins/t5_null_read_interpreted.lm2 $A/translator/twins/t6_null_write_interpreted.lm2 $A/twins/s1852_01a_interpreted.lm2 $A/twins/s1852_01b_interpreted.lm2 $A/twins/s1852_01c_interpreted.lm2 $A/twins/s1834_01a_interpreted.lm2 $A/twins/s1834_02a_interpreted.lm2 $A/join224/merge_null_catch_interpreted.lm2"
mkdir -p "$O/src"
tidy() { find "$1" -mindepth 1 ! -name program.out -delete 2>/dev/null; find "$1" -mindepth 1 -type d -empty -delete 2>/dev/null; }
for v in base both; do
  if [ $v = base ]; then K=build/mac-haiku/join224-full/base-root; T=build/mac-haiku/join224-full/base-gen/b/3/lmx; else K=build/mac-haiku/join224-full/both-root; T=build/mac-haiku/join224-full/both-gen/b/3/lmx; fi
  D=$O/$v; mkdir -p "$D"
  for f in $TWINS; do n=$(basename "$f" .lm2); python3 -B "$RUN" "$K" "$T" "$f" - "$D/$n" < /dev/null > "$D/$n.log" 2>&1; tidy "$D/$n"; done
  python3 -B "$RUN" "$K" "$T" "$A/proof/n3_post_null.lm2" 'PostNull\turn' "$D/n3_post_null" < /dev/null > "$D/n3_post_null.log" 2>&1; tidy "$D/n3_post_null"
  for n in s1834_01a s1834_02a; do python3 -B "$RUN" "$K" "$T" "$PR/$n.lm2" 'Probe\run' "$D/tr-$n" < /dev/null > "$D/tr-$n.log" 2>&1; tidy "$D/tr-$n"; done
  python3 -B "$RUN" "$K" "$T" "$A/join224/merge_null_catch.lm2" 'Probe\run' "$D/tr-merge_null_catch" < /dev/null > "$D/tr-merge_null_catch.log" 2>&1; tidy "$D/tr-merge_null_catch"
  for lst in $A/refusal-rows.tsv $G/catch-rows.tsv; do
    while read -r case file entry exit; do
      [ -n "$case" ] || continue
      cp "$K/tests/$file" "$O/src/$case.$v.lm2"
      python3 -B "$RUN" "$K" "$T" "$O/src/$case.$v.lm2" "$entry" "$D/$case" < /dev/null > "$D/$case.log" 2>&1
      tidy "$D/$case"
    done < "$lst"
  done
done
echo "done: $O"

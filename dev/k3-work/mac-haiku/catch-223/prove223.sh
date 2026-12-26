#!/bin/sh
# prove223.sh (mac-haiku, 26 December 2026): the catch of the operation refusals (item 7, one place: apply_raise.py) on kernel 223
# (b194e2387), base against patched, side by side. Run from the repository root inside one memory-window job.
set -u
A=dev/k3-work/mac-haiku/catch-223
O=build/mac-haiku/proof223
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
GEN=dev/k3-work/mac-haiku/array-count/generations_mac.py
CCW=$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh
BK=build/mac-haiku/base223
PK=build/mac-haiku/catch-223/kernel-3
PT=build/mac-haiku/catch-223/gen/b/3/lmx
mkdir -p "$O"
# 1. the patched generations: generation 1 is the seed tool of base 223, the kernel root is the patched copy
if [ ! -x "$PT" ]; then
  env CC="$CCW" python3 -B "$GEN" "$BK/seedout/1/lmx" "$PK" build/mac-haiku/catch-223/gen > build/mac-haiku/catch-223/gen.log 2>&1
fi
grep -q 'GENERATIONS EQUAL' build/mac-haiku/catch-223/gen.log || { echo "patched generations are not equal: see build/mac-haiku/catch-223/gen.log"; exit 3; }
# 2. the runs on the interpreter road, each product: the no-catch programs, the caller's catch, the method's catch, the post, the rows
TWINS="$A/no-handler/n1a_null_read_interpreted.lm2 $A/no-handler/n1c_division_interpreted.lm2 $A/proof/n2_caller_catch_interpreted.lm2 $A/translator/twins/t1_division_interpreted.lm2 $A/translator/twins/t2_remainder_interpreted.lm2 $A/translator/twins/t3_index_literal_interpreted.lm2 $A/translator/twins/t4_index_variable_interpreted.lm2 $A/translator/twins/t5_null_read_interpreted.lm2 $A/translator/twins/t6_null_write_interpreted.lm2 $A/twins/s1852_01a_interpreted.lm2 $A/twins/s1852_01b_interpreted.lm2 $A/twins/s1852_01c_interpreted.lm2 $A/twins/s1834_01a_interpreted.lm2 $A/twins/s1834_02a_interpreted.lm2"
for v in base patched; do
  if [ $v = base ]; then K=$BK/lmx-dev/kernel-3; T=$BK/gen/b/3/lmx; else K=$PK; T=$PT; fi
  D=$O/$v; mkdir -p "$D"
  for f in $TWINS; do n=$(basename "$f" .lm2); python3 -B "$RUN" "$K" "$T" "$f" - "$D/$n" < /dev/null > "$D/$n.log" 2>&1; done
  python3 -B "$RUN" "$K" "$T" "$A/proof/n3_post_null.lm2" 'PostNull\turn' "$D/n3_post_null" < /dev/null > "$D/n3_post_null.log" 2>&1
  while read -r case file entry exit; do
    [ -n "$case" ] || continue
    python3 -B "$RUN" "$K" "$T" "$K/tests/$file" "$entry" "$D/$case" < /dev/null > "$D/$case.log" 2>&1
  done < "$A/refusal-rows.tsv"
done
# 3. the summary: exit, failures and programs of each run, and the first words of its output
{ printf 'product\trun\texit\tfailures\tprograms\twords\n'
  for v in base patched; do
    for log in "$O/$v"/*.log; do
      n=$(basename "$log" .log)
      ex=$(grep -o 'program exit: [0-9-]*' "$log" | tail -n 1 | sed 's/program exit: //')
      fl=$(grep -o 'failures: [0-9]*' "$log" | tail -n 1 | sed 's/failures: //')
      pg=$(grep -o 'programs: [0-9]*' "$log" | tail -n 1 | sed 's/programs: //')
      w=$(head -c 160 "$O/$v/$n/program.out" 2>/dev/null | tr '\n\t' '  ')
      printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$v" "$n" "${ex:--}" "${fl:--}" "${pg:--}" "$w"
    done
  done; } > "$O/SUMMARY.tsv"
echo "summary: $O/SUMMARY.tsv"

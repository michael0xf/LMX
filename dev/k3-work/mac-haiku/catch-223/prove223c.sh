#!/bin/sh
# prove223c.sh (mac-haiku, 26 December 2026): item 7 v3 (apply_raise3.py: the end of run keeps an implicit failure that nobody caught a
# refusal with its own words, mac-opus's rule) on kernel 223, base against v3, side by side: the generations of v3 first, then the
# twins, the post and the eight acceptance rows (each test copied outside tests first). Run from the repository root inside one job.
set -u
A=dev/k3-work/mac-haiku/catch-223
O=build/mac-haiku/proof223c
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
GEN=dev/k3-work/mac-haiku/array-count/generations_mac.py
CCW=$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh
BK=build/mac-haiku/base223
VK=build/mac-haiku/catch-v3/kernel-3
VT=build/mac-haiku/catch-v3/gen/b/3/lmx
mkdir -p "$O/src"
if [ ! -x "$VT" ]; then
  env CC="$CCW" python3 -B "$GEN" "$BK/seedout/1/lmx" "$VK" build/mac-haiku/catch-v3/gen > build/mac-haiku/catch-v3/gen.log 2>&1
fi
grep -q 'GENERATIONS EQUAL' build/mac-haiku/catch-v3/gen.log || { echo "v3 generations are not equal: see build/mac-haiku/catch-v3/gen.log"; exit 3; }
TWINS="$A/no-handler/n1a_null_read_interpreted.lm2 $A/no-handler/n1c_division_interpreted.lm2 $A/proof/n2_caller_catch_interpreted.lm2 $A/translator/twins/t1_division_interpreted.lm2 $A/translator/twins/t2_remainder_interpreted.lm2 $A/translator/twins/t3_index_literal_interpreted.lm2 $A/translator/twins/t4_index_variable_interpreted.lm2 $A/translator/twins/t5_null_read_interpreted.lm2 $A/translator/twins/t6_null_write_interpreted.lm2 $A/twins/s1852_01a_interpreted.lm2 $A/twins/s1852_01b_interpreted.lm2 $A/twins/s1852_01c_interpreted.lm2 $A/twins/s1834_01a_interpreted.lm2 $A/twins/s1834_02a_interpreted.lm2"
for v in base v3; do
  if [ $v = base ]; then K=$BK/lmx-dev/kernel-3; T=$BK/gen/b/3/lmx; else K=$VK; T=$VT; fi
  D=$O/$v; mkdir -p "$D"
  for f in $TWINS; do n=$(basename "$f" .lm2); python3 -B "$RUN" "$K" "$T" "$f" - "$D/$n" < /dev/null > "$D/$n.log" 2>&1; done
  python3 -B "$RUN" "$K" "$T" "$A/proof/n3_post_null.lm2" 'PostNull\turn' "$D/n3_post_null" < /dev/null > "$D/n3_post_null.log" 2>&1
  while read -r case file entry exit; do
    [ -n "$case" ] || continue
    cp "$K/tests/$file" "$O/src/$case.$v.lm2"
    python3 -B "$RUN" "$K" "$T" "$O/src/$case.$v.lm2" "$entry" "$D/$case" < /dev/null > "$D/$case.log" 2>&1
  done < "$A/refusal-rows.tsv"
done
{ printf 'product\trun\texit\tfailures\tprograms\twords\n'
  for v in base v3; do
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

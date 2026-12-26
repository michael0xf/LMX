#!/bin/sh
# prove_group2.sh (v2 of prove_group.sh, same runs, the v2 copy) (mac-haiku, 26 December 2026): item 6 (group places of a catch) on kernel 223, base against group, side by side.
# Run from the repository root inside one memory-window job. Generations of the group copy first, then the runs of both products.
set -u
A=dev/k3-work/mac-haiku/catch-223
G=$A/group
O=build/mac-haiku/proof-group2
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
GEN=dev/k3-work/mac-haiku/array-count/generations_mac.py
CCW=$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh
BK=build/mac-haiku/base223
GK=build/mac-haiku/group2-223/kernel-3
GT=build/mac-haiku/group2-223/gen/b/3/lmx
PR=dev/k3-work/cloud-fable-3/programs
mkdir -p "$O"
if [ ! -x "$GT" ]; then
  env CC="$CCW" python3 -B "$GEN" "$BK/seedout/1/lmx" "$GK" build/mac-haiku/group2-223/gen > build/mac-haiku/group2-223/gen.log 2>&1
fi
grep -q 'GENERATIONS EQUAL' build/mac-haiku/group2-223/gen.log || { echo "group generations are not equal: see build/mac-haiku/group2-223/gen.log"; exit 3; }
for v in base group; do
  if [ $v = base ]; then K=$BK/lmx-dev/kernel-3; T=$BK/gen/b/3/lmx; else K=$GK; T=$GT; fi
  D=$O/$v; mkdir -p "$D"
  # the translator road: the two probes as they are (Probe\run from the root)
  for n in s1834_01a s1834_02a; do python3 -B "$RUN" "$K" "$T" "$PR/$n.lm2" 'Probe\run' "$D/tr-$n" < /dev/null > "$D/tr-$n.log" 2>&1; done
  # the interpreter road: the same probes as twins (the root is a letter)
  for n in s1834_01a s1834_02a; do python3 -B "$RUN" "$K" "$T" "$A/twins/${n}_interpreted.lm2" - "$D/in-$n" < /dev/null > "$D/in-$n.log" 2>&1; done
  # the acceptance rows that have a catch, the translator road, as the table has them
  while read -r case file entry exit; do
    [ -n "$case" ] || continue
    python3 -B "$RUN" "$K" "$T" "$K/tests/$file" "$entry" "$D/$case" < /dev/null > "$D/$case.log" 2>&1
  done < "$G/catch-rows.tsv"
done
{ printf 'product\trun\texit\tfailures\tprograms\twords\n'
  for v in base group; do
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

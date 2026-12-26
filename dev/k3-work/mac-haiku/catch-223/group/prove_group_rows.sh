#!/bin/sh
# prove_group_rows.sh (mac-haiku, 26 December 2026): the 31 catch rows of the acceptance table on base 223 and on group2 (apply_group2.py).
# Each test is copied outside tests first: the earlier run of these rows (prove_group2.sh) hit SameFileError and proved nothing.
set -u
A=dev/k3-work/mac-haiku/catch-223
G=$A/group
O=build/mac-haiku/proof-group2-rows
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
BK=build/mac-haiku/base223
GK=build/mac-haiku/group2-223/kernel-3
GT=build/mac-haiku/group2-223/gen/b/3/lmx
mkdir -p "$O/src"
for v in base group2; do
  if [ $v = base ]; then K=$BK/lmx-dev/kernel-3; T=$BK/gen/b/3/lmx; else K=$GK; T=$GT; fi
  D=$O/$v; mkdir -p "$D"
  while read -r case file entry exit; do
    [ -n "$case" ] || continue
    cp "$K/tests/$file" "$O/src/$case.$v.lm2"
    python3 -B "$RUN" "$K" "$T" "$O/src/$case.$v.lm2" "$entry" "$D/$case" < /dev/null > "$D/$case.log" 2>&1
  done < "$G/catch-rows.tsv"
done
echo "done: $O"

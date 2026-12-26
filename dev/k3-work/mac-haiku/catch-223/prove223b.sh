#!/bin/sh
# prove223b.sh (mac-haiku, 26 December 2026): the seven acceptance rows of prove223.sh that copy a test of kernel tests/ into itself
# (the case runner copies its source into the kernel's tests; the source must be a file of its own). The same rows, sources copied
# to a scratch folder first, base 223 against the patched copy. Run from the repository root inside one memory-window job.
set -u
A=dev/k3-work/mac-haiku/catch-223
O=build/mac-haiku/proof223b
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
BK=build/mac-haiku/base223
PK=build/mac-haiku/catch-223/kernel-3
PT=build/mac-haiku/catch-223/gen/b/3/lmx
mkdir -p "$O/src"
for v in base patched; do
  if [ $v = base ]; then K=$BK/lmx-dev/kernel-3; T=$BK/gen/b/3/lmx; else K=$PK; T=$PT; fi
  D=$O/$v; mkdir -p "$D"
  while read -r case file entry exit; do
    [ -n "$case" ] || continue
    case "$file" in ../*) continue ;; esac
    cp "$K/tests/$file" "$O/src/$case.lm2"
    python3 -B "$RUN" "$K" "$T" "$O/src/$case.lm2" "$entry" "$D/$case" < /dev/null > "$D/$case.log" 2>&1
  done < "$A/refusal-rows.tsv"
done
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

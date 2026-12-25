#!/bin/sh
# own_judge.sh (fifth, 25 December): the judge of «own or whole» after an acceptance run (fable_pc, THE-START share 3).
# own_judge.sh ACCEPTANCE_OUT   (the folder acceptance_by_tool_wsl.sh wrote: results.tsv and <case>/product/lmx.c)
# A product is own where its written main says no kernel_end. Prints how many products are own and whole, and every own product whose
# row is not PASS. Exit 1 where some own row is not PASS (the number that must be 0), else 0.
out=$1
[ -f "$out/results.tsv" ] || { echo "own_judge: no results.tsv in $out" >&2; exit 2; }
own=0; whole=0; bad=0
for c in "$out"/*/product/lmx.c; do
  case_dir=${c%/product/lmx.c}; name=${case_dir##*/}
  if grep -q '(arena->kernel_end) = [1-9]' "$c"; then whole=$((whole + 1)); continue; fi
  own=$((own + 1))
  verdict=$(awk -F'\t' -v n="$name" '$1 == n { print $2; exit }' "$out/results.tsv")
  case $verdict in
    PASS*) ;;
    *) bad=$((bad + 1)); echo "OWN NOT PASS: $name $verdict" ;;
  esac
done
echo "own $own, whole $whole, own not PASS $bad"
[ "$bad" = 0 ]

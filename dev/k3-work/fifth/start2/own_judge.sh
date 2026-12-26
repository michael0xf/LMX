#!/bin/sh
# own_judge.sh (fifth, 25 December): the judge of «own or whole» after an acceptance run (fable_pc, THE-START share 3).
# own_judge.sh ACCEPTANCE_OUT [CASES.tsv]   (ACCEPTANCE_OUT: the folder acceptance_by_tool_wsl.sh wrote, results.tsv and <case>/product/lmx.c;
# CASES.tsv: the case table, by default acceptance_cases.tsv beside this script)
# A product is own where its written main says no kernel_end. Prints how many products are own and whole, and every own product whose
# row is not PASS. Exit 1 where some own row is not PASS or a row's asked class is wrong (the numbers that must be 0), else 0.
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
# A row whose note starts `whole:` or `own:` asks that class of its product (a right exit alone does not show it: an own product could give it
# by luck); `says=WORDS;` in the note asks WORDS in run.err. Only rows that are in this run's results.tsv are judged.
cases=${2:-$(dirname "$0")/acceptance_cases.tsv}
asked=0; wrong=0
if [ -f "$cases" ]; then
    while IFS="$(printf '\t')" read -r name file entry expected note; do
        note=$(printf '%s' "$note" | tr -d '\r')
        # a row that builds with packages says them first (the driver reads them there): the class is asked behind them
        case $note in "packages: "*";"*) note=${note#*;}; note=${note# } ;; esac
        case $note in whole:*) want=whole ;; own:*) want=own ;; *) continue ;; esac
        awk -F'\t' -v n="$name" '$1 == n { found = 1 } END { exit !found }' "$out/results.tsv" || continue
        asked=$((asked + 1))
        c=$out/$name/product/lmx.c
        if [ ! -f "$c" ]; then got=none
        elif grep -q '(arena->kernel_end) = [1-9]' "$c"; then got=whole
        else got=own; fi
        [ "$got" = "$want" ] || { wrong=$((wrong + 1)); echo "CLASS WRONG: $name is $got, asked $want"; }
        case $note in
            *says=*) words=${note#*says=}; words=${words%%;*}
                grep -q -F -- "$words" "$out/$name/run.err" 2>/dev/null || { wrong=$((wrong + 1)); echo "WORDS MISSING: $name: $words"; } ;;
        esac
    done < "$cases"
fi
echo "own $own, whole $whole, own not PASS $bad; asked by a row $asked, wrong $wrong"
[ "$bad" = 0 ] && [ "$wrong" = 0 ]

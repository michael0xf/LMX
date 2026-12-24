# one proof of mac-numbers: sh dev/k3-work/mac-numbers/tools/prove.sh <name> (from the repository's root): a snapshot of HEAD's kernel, step.sh (generations, C byte for byte,
# calls, the neighbours), then the programs of my own cases and the print case
R=$(pwd)/build/mac-numbers
H=dev/k3-work/mac-numbers/tools
W="python3 -B dev/k3-work/texts/window/window.py run"
S=$1
mkdir -p $R/snap-$S && git archive HEAD lmx-dev/kernel-3 | tar -x -C $R/snap-$S || exit 2
export KSNAP=$R/snap-$S/lmx-dev/kernel-3
cases="physical walk_check $(grep -v '^#' tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -v '^physical$\|^walk_check$' | grep -i "decimal\|conver\|operat\|arith\|fold\|power\|number\|types_arenas\|interpret\|literal\|common\|builder\|graph\|reader\|printer\|writer" | head -46 | tr '\n' ' ')"
sh $H/step.sh $S $cases
for p in "decimal_field DecimalField" "decimal_field_minus DecimalField" "decimal_fold_quantum FoldQuantum" "decimal_bare_operands DecimalBareOperands" "decimal_from_int DecimalFromInt" "power_fold PowerFold" "power_real PowerReal" "decimal_places DecimalPlaces" "decimal_signs DecimalSigns" "decimal_case_array DecimalCaseArray"; do
  echo $p | { read n m; $W --jobs 1 --minutes 3 --mib 600 "mac-numbers: $n" -- sh $H/pr.sh $R/$S $n $m 2>&1 | grep -v "^window:\|warning"; grep -m6 differ $R/pr/$n/probe.out 2>/dev/null; }
done
# my new rows through the acceptance, with my libraries laid over main's
mkdir -p $R/libs-$S && cp -R lmx-dev/libraries/. $R/libs-$S/ && cp dev/k3-work/mac-numbers/libraries/numbers/*.lm2 $R/libs-$S/numbers/
sed "s#ln -s \"\$ROOT/lmx-dev/libraries\" \"\$WORK/checkout/lmx-dev/libraries\"#ln -s \"$R/libs-$S\" \"\$WORK/checkout/lmx-dev/libraries\"#" dev/k3-work/mac/mac_acceptance.sh > $R/acc-lib-$S.sh
grep . dev/k3-work/mac-numbers/ACCEPTANCE-ROWS-next.tsv > $R/next-$S.tsv
$W --jobs 2 --minutes 7 "mac-numbers: $S, the new rows with my libraries" -- sh $R/acc-lib-$S.sh $R/$S $R/next-$S --table $R/next-$S.tsv --jobs 2 $(cut -f1 $R/next-$S.tsv) > $R/next-$S.log 2>&1
grep "^===\| | " $R/next-$S.log | cut -c1-200

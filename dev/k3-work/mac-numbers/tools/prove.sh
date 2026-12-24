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
for p in "decimal_field DecimalField" "decimal_field_minus DecimalField" "decimal_bare_operands DecimalBareOperands" "decimal_from_int DecimalFromInt" "power_fold PowerFold" "power_real PowerReal" "decimal_places DecimalPlaces" "decimal_signs DecimalSigns" "decimal_case_array DecimalCaseArray" "decimal_text DecimalText"; do
  echo $p | { read n m; $W --jobs 1 --minutes 3 --mib 600 "mac-numbers: $n" -- sh $H/pr.sh $R/$S $n $m 2>&1 | grep -v "^window:\|warning"; grep -m6 differ $R/pr/$n/probe.out 2>/dev/null; }
done
grep '^decimal_print' dev/k3-work/mac-numbers/ACCEPTANCE-ROWS-next.tsv > $R/dp-$S.tsv
$W --jobs 1 --minutes 4 --mib 700 "mac-numbers: the print case" -- sh dev/k3-work/mac/mac_acceptance.sh $R/$S $R/dp-$S --table $R/dp-$S.tsv --jobs 1 decimal_print > $R/dp-$S.log 2>&1
grep "^===\|decimal_print" $R/dp-$S.log | cut -c1-200

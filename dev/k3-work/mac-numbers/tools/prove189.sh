# the proof of the include189 share: sh dev/k3-work/mac-numbers/tools/prove189.sh <name>: gens of main with include189 over it, C byte for byte, the changed rows and the neighbours
R=$(pwd)/build/mac-numbers
H=dev/k3-work/mac-numbers/tools
W="python3 -B dev/k3-work/texts/window/window.py run"
S=$1
mkdir -p $R/snap-$S && git archive HEAD lmx-dev/kernel-3 | tar -x -C $R/snap-$S || exit 2
export KSNAP=$R/snap-$S/lmx-dev/kernel-3
export MINE=dev/k3-work/mac-numbers/include189
cases="physical walk_check $(grep -v '^#' tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -v '^physical$\|^walk_check$' | grep -i "decimal\|builder\|unit\|graph_tool\|common\|numbers\|power" | head -50 | tr '\n' ' ')"
sh $H/step.sh $S $cases
# the changed rows with main's libraries' tests replaced by mine (the include gone)
mkdir -p $R/libs-$S && cp -R lmx-dev/libraries/. $R/libs-$S/ && cp dev/k3-work/mac-numbers/include189/libraries/numbers/tests/*.lm2 $R/libs-$S/numbers/tests/
sed "s#ln -s \"\$ROOT/lmx-dev/libraries\" \"\$WORK/checkout/lmx-dev/libraries\"#ln -s \"$R/libs-$S\" \"\$WORK/checkout/lmx-dev/libraries\"#" dev/k3-work/mac/mac_acceptance.sh > $R/acc-lib-$S.sh
cp dev/k3-work/mac-numbers/include189/ROWS.tsv $R/rows-$S.tsv
grep "^decimal_sum\|^refused_no_common_type\|^decimal_ops" tools/lmx_dev/acceptance_cases.tsv >> $R/rows-$S.tsv
$W --jobs 4 --minutes 9 "mac-numbers: $S, the rows without the include" -- sh $R/acc-lib-$S.sh $R/$S $R/inc-$S --table $R/rows-$S.tsv --jobs 4 $(cut -f1 $R/rows-$S.tsv) > $R/inc-$S.log 2>&1
grep "^===\| | " $R/inc-$S.log | grep -v "| PASS" | cut -c1-200

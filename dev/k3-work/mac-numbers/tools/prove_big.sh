# the proof of a bigint share: sh dev/k3-work/mac-numbers/tools/prove_big.sh <name>: gens with my overlay, C byte for byte, calls, neighbours, then the bigint and include rows
R=$(pwd)/build/mac-numbers
H=dev/k3-work/mac-numbers/tools
W="python3 -B dev/k3-work/texts/window/window.py run"
S=$1
mkdir -p $R/snap-$S && git archive HEAD lmx-dev/kernel-3 | tar -x -C $R/snap-$S || exit 2
export KSNAP=$R/snap-$S/lmx-dev/kernel-3
export MINE=dev/k3-work/mac-numbers
cases="physical walk_check pair reader_check $(grep -v '^#' tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -v '^physical$\|^walk_check$\|^pair$\|^reader_check$' | grep -i "decimal\|conver\|operat\|types_arenas\|interpret\|literal\|common\|builder\|graph\|printer\|writer\|transfer\|copy\|numbers" | head -58 | tr '\n' ' ')"
sh $H/step.sh $S $cases
{ grep . dev/k3-work/mac-numbers/include189/ROWS.tsv; grep '^bigint' dev/k3-work/mac-numbers/ACCEPTANCE-ROWS-next.tsv; grep -v '^#' dev/k3-work/mac-haiku/bigint-cases/ROWS.tsv; } | grep . > $R/rows-$S.tsv
$W --jobs 4 --minutes 9 "mac-numbers: $S, the bigint and include rows" -- sh dev/k3-work/mac/mac_acceptance.sh $R/$S $R/big-$S --table $R/rows-$S.tsv --jobs 4 $(cut -f1 $R/rows-$S.tsv) > $R/big-$S.log 2>&1
grep "^===\| | " $R/big-$S.log | grep -v "| PASS" | cut -c1-200

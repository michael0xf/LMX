# the proof of bigint step 3: sh dev/k3-work/mac-numbers/tools/prove3.sh <name>: generations of main and with my overlay, C on main's sources byte for byte, calls,
# neighbours of main's table, then the bigint rows from a staged tree with my library, wrapper and tools
R=$(pwd)/build/mac-numbers
H=dev/k3-work/mac-numbers/tools
W="python3 -B dev/k3-work/texts/window/window.py run"
S=$1
mkdir -p $R/snap-$S && git archive HEAD lmx-dev/kernel-3 | tar -x -C $R/snap-$S || exit 2
export KSNAP=$R/snap-$S/lmx-dev/kernel-3
export MINE=dev/k3-work/mac-numbers
cases="physical walk_check pair reader_check $(grep -v '^#' tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -v '^physical$\|^walk_check$\|^pair$\|^reader_check$\|^bigint' | grep -i "decimal\|power\|conver\|operat\|common\|types_arenas\|interpret\|literal\|numbers\|condition\|sizeof\|printer\|writer\|transfer\|copy\|graph\|builder" | head -60 | tr '\n' ' ')"
sh $H/step.sh $S $cases
{ grep '^bigint\|^interpreter_bigint' tools/lmx_dev/acceptance_cases.tsv; grep '^bigint_integers' dev/k3-work/mac-numbers/ACCEPTANCE-ROWS-next.tsv; } > $R/rows-$S.tsv
sh $H/stage.sh $R/stage-$S || exit 2
cd $R/stage-$S && $W --jobs 3 --minutes 6 "mac-numbers: $S, the bigint rows" -- sh dev/k3-work/mac/mac_acceptance.sh build/mac-numbers/$S build/mac-numbers/big-$S --table build/mac-numbers/rows-$S.tsv --jobs 3 $(cut -f1 $R/rows-$S.tsv) > $R/big-$S.log 2>&1
grep "^=== [0-9]\| | " $R/big-$S.log | cut -c1-200

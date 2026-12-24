# the proof of the print188 share: sh dev/k3-work/mac-numbers/tools/prove188.sh <name>: base gens of main, gens with print188 over main, C byte for byte, calls, neighbours
R=$(pwd)/build/mac-numbers
H=dev/k3-work/mac-numbers/tools
S=$1
mkdir -p $R/snap-$S && git archive HEAD lmx-dev/kernel-3 | tar -x -C $R/snap-$S || exit 2
export KSNAP=$R/snap-$S/lmx-dev/kernel-3
export MINE=dev/k3-work/mac-numbers/print188
cases="physical walk_check pair $(grep -v '^#' tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -v '^physical$\|^walk_check$\|^pair$' | grep -i "decimal\|conver\|operat\|arith\|fold\|power\|number\|types_arenas\|interpret\|literal\|common\|builder\|graph\|reader\|printer\|writer\|pair" | head -60 | tr '\n' ' ')"
sh $H/step.sh $S $cases

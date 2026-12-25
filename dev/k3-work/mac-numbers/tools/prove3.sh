# the proof of bigint step 3: sh dev/k3-work/mac-numbers/tools/prove3.sh <name>: generations of main and with my overlay, C on main's sources byte for byte, calls,
# neighbours of main's table, then the bigint rows from a staged tree with my library, wrapper and tools
R=$(pwd)/build/mac-numbers
H=dev/k3-work/mac-numbers/tools
W="python3 -B dev/k3-work/texts/window/window.py run"
S=$1
mkdir -p $R/snap-$S && git archive HEAD lmx-dev/kernel-3 | tar -x -C $R/snap-$S || exit 2
# the base is the next join while opus has one unpublished (dev/k3-work/opus/next), else main
TABLE=tools/lmx_dev/acceptance_cases.tsv
# (a next/ left from a published join is older than main: it is taken only where its BASE is the kernel main holds)
NEXT_BASE=$(cat dev/k3-work/opus/next/BASE 2>/dev/null); MAIN_KERNEL=$(git log -1 --format=%h -- lmx-dev/kernel-3)
if [ -n "$NEXT_BASE" ] && [ "${MAIN_KERNEL#$NEXT_BASE}" != "$MAIN_KERNEL" ]; then cp -R dev/k3-work/opus/next/lmx-dev/kernel-3/. $R/snap-$S/lmx-dev/kernel-3/; TABLE=dev/k3-work/opus/next/acceptance_cases.tsv; fi
export KSNAP=$R/snap-$S/lmx-dev/kernel-3
export MINE=dev/k3-work/mac-numbers
cases="physical walk_check pair reader_check lexer $(grep -v '^#' $TABLE | cut -f1 | grep -v '^lexer$\|^sljit_emit$\|^physical$\|^walk_check$\|^pair$\|^reader_check$\|^bigint' | grep -i "decimal\|power\|conver\|operat\|common\|types_arenas\|interpret\|literal\|numbers\|condition\|sizeof\|printer\|writer\|transfer\|copy\|graph\|builder" | head -60 | tr '\n' ' ')"
sh $H/step.sh $S --table $TABLE $cases
{ grep '^bigint\|^interpreter_bigint\|^decimal' $TABLE; grep '^real_\|^point_\|^decimal_point\|^pointer_path\|^sizeof_told' dev/k3-work/mac-numbers/ACCEPTANCE-ROWS-next.tsv; } > $R/rows-$S.tsv
sh $H/stage.sh $R/stage-$S || exit 2
cd $R/stage-$S && $W --jobs 3 --minutes 6 "mac-numbers: $S, the bigint rows" -- sh dev/k3-work/mac/mac_acceptance.sh build/mac-numbers/$S build/mac-numbers/big-$S --table build/mac-numbers/rows-$S.tsv --jobs 3 $(cut -f1 $R/rows-$S.tsv) > $R/big-$S.log 2>&1
grep "^=== [0-9]\| | " $R/big-$S.log | cut -c1-200

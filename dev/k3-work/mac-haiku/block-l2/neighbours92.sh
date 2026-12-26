#!/bin/sh
# The fifty neighbours of the L2 change over ce7193f8bf, run by the team's acceptance driver (dev/k3-work/mac/mac_acceptance.sh) on
# product 2 of the chain's generations (chain92.sh); then the two probes of a return under if with else (run_case_long.py, the long way).
# The fifty cases are in build/mac-haiku/block-l2/neighbours92.txt (made by select92.py). Each job goes through the memory window.
#   sh dev/k3-work/mac-haiku/block-l2/neighbours92.sh <OUT of chain92.sh> <OUT of this run, not there yet>
# Run from the root of the checkout. Exit: the acceptance driver's exit (0 where every case that can run passed).
set -u
[ "$#" = 2 ] || { echo "usage: sh $0 CHAIN_OUT ACCEPTANCE_OUT (not there yet)" >&2; exit 2; }
CH=$1
ACC=$2
D=dev/k3-work/mac-haiku/block-l2
[ -x "$CH/gen/b/3/lmx" ] || { echo "no product 2 in $CH/gen/b"; exit 2; }
grep -q 'GENERATIONS EQUAL' "$CH/gen/verdict.txt" || { echo "the generations of $CH are not equal: no neighbours"; exit 2; }
[ -f build/mac-haiku/block-l2/neighbours92.txt ] || { echo "no list of neighbours"; exit 2; }
GEN="$CH/gen/b"
rm -rf "$GEN/sources"
cp -R "$CH/kern" "$GEN/sources" || { echo "copy of the sources failed"; exit 2; }
CASES=$(cat build/mac-haiku/block-l2/neighbours92.txt)
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 500 "mac-haiku: the fifty neighbours of block-l2 over ce7193f8bf (acceptance driver, product 2)" -- sh dev/k3-work/mac/mac_acceptance.sh "$GEN" "$ACC" --jobs 2 $CASES
code=$?
echo "acceptance exit: $code"
for p in v1 v2; do
    python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 20 --mib 400 "mac-haiku: probe return under if with else, $p (long way)" -- python3 -B "$D/run_case_long.py" "$GEN/sources" "$GEN/3/lmx" "$D/probe/ret_if_else_$p.lm2" "Probe\\run" "$ACC-probe-$p"
    echo "probe $p: exit $?"
done
exit $code

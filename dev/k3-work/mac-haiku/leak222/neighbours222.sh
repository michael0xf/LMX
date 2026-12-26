#!/bin/sh
# The fifty neighbours of the 222 set (the eleven edits of the one script, over the join of 8b3d2dcbf3), run by the team's acceptance driver
# (dev/k3-work/mac/mac_acceptance.sh) on product 2 of the join's generations (join_full.sh). The cases are in
# dev/k3-work/mac-haiku/leak222/neighbours222.txt (made by select222.py). The job goes through the memory window.
#   sh dev/k3-work/mac-haiku/leak222/neighbours222.sh <OUT of join_full.sh> <ACCEPTANCE OUT, not there yet>
# Run from the root of the checkout. Exit: the acceptance driver's exit (0 where every case that can run passed).
set -u
[ "$#" = 2 ] || { echo "usage: sh $0 JOIN_OUT ACCEPTANCE_OUT (not there yet)" >&2; exit 2; }
JOIN=$1
ACC=$2
D=dev/k3-work/mac-haiku
[ -x "$JOIN/gen/b/3/lmx" ] || { echo "no product 2 in $JOIN/gen/b"; exit 2; }
grep -q 'GENERATIONS EQUAL' "$JOIN/gen/verdict.txt" || { echo "the generations of $JOIN are not equal: no neighbours"; exit 2; }
[ -f dev/k3-work/mac-haiku/leak222/neighbours222.txt ] || { echo "no list of neighbours"; exit 2; }
[ ! -e "$ACC" ] || { echo "exists: $ACC"; exit 2; }
GEN="$JOIN/gen/b"
rm -rf "$GEN/sources"
cp -R "$JOIN/root/lmx-dev/kernel-3" "$GEN/sources" || { echo "copy of the sources failed"; exit 2; }
CASES=$(cat dev/k3-work/mac-haiku/leak222/neighbours222.txt)
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 500 "mac-haiku: the fifty neighbours of the 222 set over 8b3d2dcbf3 (acceptance driver, product 2)" -- sh dev/k3-work/mac/mac_acceptance.sh "$GEN" "$ACC" --jobs 2 $CASES
code=$?
echo "acceptance exit: $code"
exit $code

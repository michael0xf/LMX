#!/bin/sh
# round4.sh (mac-haiku, 28 December 2026): the fourth round, on kernel 229 (base 96304a03b): the literal mend (the top of a method or of the root; a literal
# that is the value of a frame refused; the root's last indent taken back when no route into int, W2) and the rows: the nine cases, the root block literal
# and the forty neighbours, ONE case at a time (--jobs 1, the memory window at 700 MiB). Run from the root of the checkout, inside the memory window.
set -u
REPO=$(pwd)
R=$REPO/build/mac-haiku/root-229
F=$REPO/dev/k3-work/mac-haiku/literal-statement
cd "$R" && MINE=../mine-round4 sh dev/k3-work/mac/mac_generations.sh ../gen-literal-4 > ../gen-literal-4.log 2>&1
echo "generations exit: $?"
grep -E 'GENERATIONS (EQUAL|DIFFER)' "$REPO/build/mac-haiku/gen-literal-4.log" | sed 's/^/generations: /'
test -x "$REPO/build/mac-haiku/gen-literal-4/3/lmx" || { echo "no tool built: see build/mac-haiku/gen-literal-4.log"; exit 2; }
CASES="literal_mid_method text_mid_method root_seven_last root_text_last root_seven_then_call root_block_literal book_g0164_01a book_g1180_01b names_plain names_space $(awk -F'\t' 'NR>1 && $1 !~ /^#/ {print $1}' $F/neighbours.tsv | tr '\n' ' ')"
echo "cases: $(echo $CASES | wc -w | tr -d ' ')"
cd "$R" && sh dev/k3-work/mac/mac_acceptance.sh ../gen-literal-4 ../acc-literal-4 --jobs 1 $CASES > ../acc-literal-4.log 2>&1
echo "acceptance exit: $?  (log build/mac-haiku/acc-literal-4.log)"

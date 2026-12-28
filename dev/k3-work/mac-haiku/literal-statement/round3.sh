#!/bin/sh
# round3.sh (mac-haiku, 28 December 2026): the third round of the literal mend with the narrowed guard (opus, 28 December): a literal is skipped only at the top
# of a method or of the root (state list = state method); a literal that is the value of a named frame is refused, not dropped. The overlay is build/mac-haiku/mine-round3
# (walk and interpreter from the share, and mac_shim.h). Generations first, then the acceptance of the nine case rows and the forty neighbours, ONE case at a time
# (--jobs 1, memory window 700 MiB). Run from the root of the checkout, inside the memory window; the outputs are build outputs, deleted after they are read.
set -u
REPO=$(pwd)
R=$REPO/build/mac-haiku/root-base
F=$REPO/dev/k3-work/mac-haiku/literal-statement
cd "$R" && MINE=../mine-round3 sh dev/k3-work/mac/mac_generations.sh ../gen-literal-3 > ../gen-literal-3.log 2>&1
echo "generations exit: $?"
test -x "$REPO/build/mac-haiku/gen-literal-3/3/lmx" || { echo "no tool built: see build/mac-haiku/gen-literal-3.log"; exit 2; }
grep -E 'GENERATIONS (EQUAL|DIFFER)' "$REPO/build/mac-haiku/gen-literal-3.log" | sed 's/^/generations: /'
CASES="literal_mid_method text_mid_method root_seven_last root_text_last root_seven_then_call book_g0164_01a book_g1180_01b names_plain names_space $(awk -F'\t' 'NR>1 && $1 !~ /^#/ {print $1}' $F/neighbours.tsv | tr '\n' ' ')"
echo "cases: $(echo $CASES | wc -w | tr -d ' ')"
cd "$R" && sh dev/k3-work/mac/mac_acceptance.sh ../gen-literal-3 ../acc-literal-3 --jobs 1 $CASES > ../acc-literal-3.log 2>&1
echo "acceptance exit: $?  (log build/mac-haiku/acc-literal-3.log)"

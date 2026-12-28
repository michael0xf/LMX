#!/bin/sh
# acceptance_47.sh (mac-haiku, 28 December 2026): step (1) of check_mend.sh alone: the seven rows and the forty neighbours through the Mac's acceptance on the tool
# of the equal generations (build/mac-haiku/gen-literal-1). Run from the root of the checkout, inside the memory window.
set -u
REPO=$(pwd)
GEN=${GEN:-gen-literal-2}
OUTNAME=${OUTNAME:-acc-literal-2}
G=$REPO/build/mac-haiku/$GEN
R=$REPO/build/mac-haiku/root-base
F=$REPO/dev/k3-work/mac-haiku/literal-statement
test -x "$G/3/lmx" || { echo "no tool: $G/3/lmx"; exit 2; }
CASES="literal_mid_method text_mid_method root_seven_last root_text_last root_seven_then_call book_g0164_01a book_g1180_01b $(awk -F'\t' 'NR>1 && $1 !~ /^#/ {print $1}' $F/neighbours.tsv | tr '\n' ' ')"
echo "== acceptance: $(echo $CASES | wc -w | tr -d ' ') cases"
(cd "$R" && sh dev/k3-work/mac/mac_acceptance.sh "$G" "$REPO/build/mac-haiku/$OUTNAME" --jobs 2 $CASES) > "$REPO/build/mac-haiku/$OUTNAME.log" 2>&1
echo "acceptance exit: $?  (log build/mac-haiku/$OUTNAME.log)"

#!/bin/sh
# check_mend.sh (mac-haiku, 28 December 2026): the checks of the literal mend after its generations are equal (build/mac-haiku/gen-literal-1).
# (1) the acceptance of the seven rows and the forty neighbours on the tool of the generations (the Mac's acceptance, a copy of the clean base);
# (2) the runner built from BASE (4d54c8ff06e59b2e26de27b47d7c6fe382ef1536) with my three kernel files laid over it, by the tool of the generations;
# (3) the runner's road for the two methods and the two book programs (the root rows are on the translator only: the runner starts the last method).
# Run from the root of the checkout, inside the memory window:  sh dev/k3-work/mac-haiku/literal-statement/check_mend.sh
set -u
REPO=$(pwd)
G=$REPO/build/mac-haiku/gen-literal-1
R=$REPO/build/mac-haiku/root-base
F=$REPO/dev/k3-work/mac-haiku/literal-statement
TOOL=$G/3/lmx
test -x "$TOOL" || { echo "no tool: $TOOL"; exit 2; }
cmp -s "$G/3/lmx.c" "$G/4/lmx.c" || { echo "GENERATIONS DIFFER: stop"; exit 1; }
echo "generations equal: product 3 and product 4"
CASES="literal_mid_method text_mid_method root_seven_last root_text_last root_seven_then_call book_g0164_01a book_g1180_01b $(awk -F'\t' 'NR>1 && $1 !~ /^#/ {print $1}' $F/neighbours.tsv | tr '\n' ' ')"
echo "== (1) acceptance: $(echo $CASES | wc -w | tr -d ' ') cases"
(cd "$R" && sh dev/k3-work/mac/mac_acceptance.sh "$G" "$REPO/build/mac-haiku/acc-literal-1" --jobs 2 $CASES) > "$REPO/build/mac-haiku/acc-literal-1.log" 2>&1
echo "acceptance exit: $?  (log build/mac-haiku/acc-literal-1.log)"
echo "== (2) the runner from BASE with the overlay"
LMX_PREPARE_TOOL="$TOOL" LM3_SOURCES="$REPO/build/mac-haiku/src-base" LM3_REV=4d54c8ff06e59b2e26de27b47d7c6fe382ef1536 LM3_REPO="$REPO" \
  sh "$REPO/dev/k3-work/mac-haiku/step-by-name-227/build_lm3_number.sh" "$TOOL" "$REPO/build/mac-haiku/lm3-runner-literal" > "$REPO/build/mac-haiku/lm3-build-literal.log" 2>&1
echo "runner build exit: $?"; test -x "$REPO/build/mac-haiku/lm3-runner-literal" || { echo "no runner"; exit 3; }
echo "== (3) the runner's road: methods and books"
MT_FOLDER="$F" LMX_TESTS_COMMIT=4d54c8ff06e59b2e26de27b47d7c6fe382ef1536 MT_SKIP_COMPILED=literal_mid_method,text_mid_method,book_g0164_01a,book_g1180_01b \
  python3 -B "$REPO/dev/k3-work/mac-haiku/store-by-name-227/run_store.py" "$R/lmx-dev/kernel-3" "$TOOL" "$REPO/build/mac-haiku/lm3-runner-literal" literal_mid_method,text_mid_method,book_g0164_01a,book_g1180_01b > "$REPO/build/mac-haiku/literal-rows-mend-runner.tsv" 2> "$REPO/build/mac-haiku/literal-rows-mend-runner.err"
echo "runner road exit: $?  (rows build/mac-haiku/literal-rows-mend-runner.tsv)"

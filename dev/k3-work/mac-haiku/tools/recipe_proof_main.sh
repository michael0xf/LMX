#!/bin/sh
# dev/k3-work/mac-haiku/tools/recipe_proof_main.sh (mac-haiku, 23 December 2026, for mac-numbers and mac-opus): the second proof of the recipe
# change, with the recipes that the two test preparers WRITE and not with recipes written by hand. The first proof (recipe_proof.sh) wrote its new
# recipe by hand, so its verdict does not answer the question for main's preparer. Old side: tools/lmx_dev/prepare_case.sh of blob 8efba364
# (`components: kernel test`; the same file at e356eeb3c, a9206fd91 and 73681a12e), pinned in tools/lmx_dev_pinned. New side: the preparer of
# main as it is now (blob 18ff1190, commit 57c99759b: `components: kernel`, `program: test`), given as the third argument, with its
# case_closure.py beside it. Both get the same kernel folder, the same case file and the same entry; then the program file of both is set to
# the same line (the program line of each case), so the recipe and the component files that the preparer copies are the only difference.
# The tool translates each sources folder; the verdict compares the two C files byte for byte.
#   sh dev/k3-work/mac-haiku/tools/recipe_proof_main.sh <tool folder: lmx, lmx.lmx, sources/> <work folder, outside the checkout> <new preparer>
set -u
T=${1:?tool folder}
W=${2:?work folder}
NEW=${3:?the new preparer, prepare_case.sh}
ROOT=$(pwd)
OLD=$ROOT/dev/k3-work/mac-haiku/tools/lmx_dev_pinned/prepare_case.sh
TS=$T/sources/tests
test -x "$T/lmx" && test -f "$T/lmx.lmx" && test -d "$T/sources/kernel" && test -d "$TS" || { echo "no tool folder at $T"; exit 2; }
test -f "$OLD" && test -f "$NEW" && test -f "$(dirname "$NEW")/case_closure.py" || { echo "no preparer (or its case_closure.py): $OLD or $NEW"; exit 2; }
GATE=$TS/form_gate.lm2
[ -f "$GATE" ] || { echo "no form_gate.lm2 in the tool's tests"; exit 2; }
rm -rf "$W" && mkdir -p "$W" || exit 2
echo "# $(head -n 1 "$T/ID.txt" 2>/dev/null || echo "tool: $T (no ID.txt)")"
echo "# old preparer: $OLD, blob $(git hash-object "$OLD" | cut -c1-8); new preparer: $NEW, blob $(git hash-object "$NEW" | cut -c1-8)"

# run_case <case> <the test file> <the entry the preparer writes> <the program line used for both sides>
run_case() {
    c=$1
    tfile=$2
    entry=$3
    prog=$4
    for v in old new; do
        D=$W/$c/$v
        mkdir -p "$D/product" || exit 2
        if [ "$v" = old ]; then PREPARE=$OLD; else PREPARE=$NEW; fi
        if ! sh "$PREPARE" "$T/sources" "$D/sources" "$tfile" "$entry" > "$D/prep.out" 2>&1; then
            echo "$c $v: the preparer refused: $(head -n 1 "$D/prep.out" | cut -c1-160)"
            echo "VERDICT $c: not run (a preparer refused)"
            return
        fi
        printf '%s\n' "$prog" > "$D/sources/program.lm2" || exit 2
        echo "$c $v recipe: $(tr '\n' ' ' < "$D/sources/recipe.lm2" | sed 's/  */ /g')"
        echo "$c $v test files: $(ls "$D/sources/test" 2>/dev/null | tr '\n' ' ')"
        ( cd "$D" && "$T/lmx" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/program.lm2" "$D/product" > "$D/tool.out" 2> "$D/tool.err" < /dev/null )
        code=$?
        if [ -f "$D/product/lmx.c" ]; then
            echo "$c $v: tool exit $code, lmx.c $(wc -c < "$D/product/lmx.c" | tr -d ' ') bytes, sha256 $(shasum -a 256 "$D/product/lmx.c" | cut -c1-16)"
        else
            echo "$c $v: tool exit $code, no lmx.c; first line: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^ *$' | head -n 1 | cut -c1-160)"
        fi
    done
    if [ -f "$W/$c/old/product/lmx.c" ] && [ -f "$W/$c/new/product/lmx.c" ] && cmp -s "$W/$c/old/product/lmx.c" "$W/$c/new/product/lmx.c"; then
        echo "VERDICT $c: the C is byte for byte the same with main's preparer and with the one of 8efba364"
    else
        echo "VERDICT $c: NOT the same (or one run gave no C); the first differing lines follow"
        [ -f "$W/$c/old/product/lmx.c" ] && [ -f "$W/$c/new/product/lmx.c" ] && diff "$W/$c/old/product/lmx.c" "$W/$c/new/product/lmx.c" | head -n 12
    fi
}

# the three cases: the checker of syntax_build_wsl.sh, a native test of natives_by_tool_wsl.sh, the gate of form_gate_wsl.sh
run_case syntax "$T/sources/tests/syntax_check.lm2" 'SyntaxCheck\launched\run' 'SyntaxCheck\launched\run(Thread\item_to_ref_lmx\launch(Thread\ref_lmx\current()))'
run_case natives "$T/sources/tests/catch_break.lm2" 'CatchBreak\run' 'CatchBreak\run()'
run_case gate "$GATE" 'FormGate\run' 'FormGate\run()'

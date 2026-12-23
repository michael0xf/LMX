#!/bin/sh
# dev/k3-work/mac-haiku/tools/recipe_proof.sh (mac-haiku, 23 December 2026, for mac-numbers): the proof that the recipe change is a change of
# the recipe only. For one recipe of each hand-written script (syntax_build_wsl.sh, natives_by_tool_wsl.sh, form_gate_wsl.sh) the tool
# writes the same C with the old recipe (components: kernel test) and with the new one (components: kernel, then program: test). The two
# sources folders hold the same files: the kernel of the tool, the same test file, the same program file; only recipe.lm2 differs.
#   sh dev/k3-work/mac-haiku/tools/recipe_proof.sh <the tool folder: lmx, lmx.lmx and sources/> <work folder, outside the checkout>
# Prints a line per tool run and one verdict per case. Changes nothing in the checkout.
set -u
T=${1:?tool folder}
W=${2:?work folder}
ROOT=$(pwd)
KS=$T/sources/kernel
TS=$T/sources/tests
test -x "$T/lmx" && test -f "$T/lmx.lmx" && test -d "$KS" && test -d "$TS" || { echo "no tool folder at $T"; exit 2; }
GATE=$TS/form_gate.lm2
[ -f "$GATE" ] || GATE=$ROOT/dev/k3-work/helper/kernel-3/tests/form_gate.lm2
[ -f "$GATE" ] || { echo "no form_gate.lm2 in the tool's tests or in the helper's folder"; exit 2; }
rm -rf "$W" && mkdir -p "$W" || exit 2
echo "# $(head -n 1 "$T/ID.txt" 2>/dev/null || echo "tool: $T (no ID.txt)")"

# run_case <case> <the test file> <the program line>
run_case() {
    c=$1
    tfile=$2
    prog=$3
    for v in old new; do
        D=$W/$c/$v
        mkdir -p "$D/sources/kernel" "$D/sources/test" "$D/product" || exit 2
        cp "$KS"/*.lm2 "$D/sources/kernel/" || exit 2
        cp "$tfile" "$D/sources/test/" || exit 2
        if [ "$v" = old ]; then
            printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    checks:\n' > "$D/sources/recipe.lm2" || exit 2
        else
            printf 'recipe:\n    components: kernel\n    program: test\n    product: "lmx.c"\n    checks:\n' > "$D/sources/recipe.lm2" || exit 2
        fi
        printf '%s\n' "$prog" > "$D/sources/program.lm2" || exit 2
        ( cd "$D" && "$T/lmx" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/program.lm2" "$D/product" > "$D/tool.out" 2> "$D/tool.err" < /dev/null )
        code=$?
        if [ -f "$D/product/lmx.c" ]; then
            echo "$c $v: tool exit $code, lmx.c $(wc -c < "$D/product/lmx.c" | tr -d ' ') bytes, sha256 $(shasum -a 256 "$D/product/lmx.c" | cut -c1-16)"
        else
            echo "$c $v: tool exit $code, no lmx.c; first line: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^ *$' | head -n 1 | cut -c1-160)"
        fi
    done
    if [ -f "$W/$c/old/product/lmx.c" ] && [ -f "$W/$c/new/product/lmx.c" ] && cmp -s "$W/$c/old/product/lmx.c" "$W/$c/new/product/lmx.c"; then
        echo "VERDICT $c: the C is byte for byte the same with the old and the new recipe"
    else
        echo "VERDICT $c: NOT the same (or one run produced no C); the first differing lines follow"
        [ -f "$W/$c/old/product/lmx.c" ] && [ -f "$W/$c/new/product/lmx.c" ] && diff "$W/$c/old/product/lmx.c" "$W/$c/new/product/lmx.c" | head -n 20
    fi
}

# the three cases: the checker of syntax_build_wsl.sh, a native test of natives_by_tool_wsl.sh, the gate of form_gate_wsl.sh
run_case syntax "$TS/syntax_check.lm2" 'SyntaxCheck\launched\run(Thread\item_to_ref_lmx\launch(Thread\ref_lmx\current()))'
run_case natives "$TS/catch_break.lm2" 'CatchBreak\run()'
run_case gate "$GATE" 'FormGate\run()'

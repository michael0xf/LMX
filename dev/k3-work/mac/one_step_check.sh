#!/bin/sh
# one_step_check.sh (mac, 24 December 2026): a tool built in ONE step from the seed, over a kernel with one printed line changed, must not take the methods of its own C,
# which the seed's kernel printed: it walks, says so, and the program it builds is right. The changed line is the typedef of the thunk (the failure of the 115 programs).
#   sh dev/k3-work/mac/one_step_check.sh <out folder, not there yet>          EXTRA=<folder laid over lmx-dev/kernel-3>, TCC=<tcc>
set -u
OUT=${1:?out folder}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
[ -x "$TCC" ] || TCC=tcc
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/seed" "$OUT/sources" "$OUT/tool" "$OUT/case" || exit 2
OUT=$(cd "$OUT" && pwd)
fail() { echo "one_step_check: FAIL $1"; exit 1; }
cc() { "$TCC" -pthread -D_GNU_SOURCE "$@"; }

# both files stand beside the binary under its name: the C tells the tool its own kernel, the writer of what it prints
cp seed/linux/lmx.c "$OUT/seed/lmx.c" && cp seed/linux/lmx.lmx "$OUT/seed/lmx.lmx" || exit 2
cc -o "$OUT/seed/lmx" "$OUT/seed/lmx.c" || fail "the seed is not built"
cp -R lmx-dev/kernel-3/. "$OUT/sources/" || exit 2
[ -z "${EXTRA:-}" ] || cp -R "$EXTRA/." "$OUT/sources/" || exit 2
OLD='lm_native_thunk (actuals :@@; result :@; failure :@; entry :@; graph :@) int'
NEW='lm_native_thunk (actuals :@@; result :@; failure :@; entry :@; graph_of_call :@) int'
F="$OUT/sources/kernel/native_thunks.lm2"
grep -q -F "$OLD" "$F" || fail "the line to change is not in native_thunks.lm2"
sed "s/$(printf '%s' "$OLD" | sed 's/[][\.*^$/]/\\&/g')/$NEW/" "$F" > "$F.new" && mv "$F.new" "$F" || exit 2
grep -q -F "$NEW" "$F" || fail "the line is not changed"

( cd "$OUT/tool" && "$OUT/seed/lmx" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/tool" > run.out 2>&1 ) || fail "the seed's tool does not translate"
cc -o "$OUT/tool/lmx" "$OUT/tool/lmx.c" || fail "the tool of one step is not built"

sh tools/lmx_dev/prepare_case.sh "$OUT/sources" "$OUT/case/src" "$OUT/sources/tests/native_row.lm2" 'NativeRowCheck\run' > /dev/null || exit 2
( cd "$OUT/case" && "$OUT/tool/lmx" src/recipe.lm2 src src/program.lm2 "$OUT/case" > run.out 2>&1 ) || fail "the tool of one step does not translate the program"
grep -q 'the C beside the program was written by another kernel' "$OUT/case/run.out" || fail "the report does not say that the C was written by another kernel"
grep -q 'graph_of_call' "$OUT/case/lmx.c" || fail "the program's C does not have the changed line"
cc -Werror -Wimplicit-function-declaration -o "$OUT/case/lmx" "$OUT/case/lmx.c" || fail "the program is not built"
( cd "$OUT/case" && ./lmx ) || fail "the program exits $?"

# a tool whose own C is not beside it says so in one line and writes an empty mark; its product is still right
mkdir -p "$OUT/bare/tool" "$OUT/bare/case" && cp "$OUT/tool/lmx" "$OUT/tool/lmx.lmx" "$OUT/bare/tool/" || exit 2
( cd "$OUT/bare/case" && "$OUT/bare/tool/lmx" "$OUT/case/src/recipe.lm2" "$OUT/case/src" "$OUT/case/src/program.lm2" "$OUT/bare/case" > run.out 2>&1 ) || fail "the tool without its C does not translate the program"
grep -q 'carries no mark of its writer' "$OUT/bare/case/run.out" || fail "the report does not say that the tool's C is not beside it"
sed -n '1,3p' "$OUT/bare/case/lmx.c" | grep -q ' 0000000000000000 \*/' || fail "the mark of the writer is not empty"
cc -Werror -Wimplicit-function-declaration -o "$OUT/bare/case/lmx" "$OUT/bare/case/lmx.c" || fail "the program of the bare tool is not built"
( cd "$OUT/bare/case" && ./lmx ) || fail "the program of the bare tool exits $?"
echo "one_step_check: PASS"

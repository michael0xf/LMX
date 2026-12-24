#!/bin/sh
# dev/k3-work/mac-haiku/mixa/run_rights.sh (mac-haiku, 24 December 2026): the rights check of docs/com.mtk.map/rights (check/) on this Mac with TinyCC.
# No libsodium is on this Mac (none installed, none fetched), so the sodium part cannot be linked. Two products, both translated by the Tool:
#  official: access.lm2, sodium.lm2 and check/check.lm2 with check/recipe.lm2 and check/program.lm2, as the README's L2 check. TinyCC compiles the C
#            to an object (-c). It is not linked: the program's `delegation OK` and `sodium OK` are not run by it.
#  delegation: access.lm2 and delegation.lm2, where delegation.lm2 is the lines of check/check.lm2 that print `delegation OK` (its start\run up to that
#            line), copied by this script verbatim into a module of its own, without the sodium part. It is linked by TinyCC (no libsodium symbol in
#            it) and run.
#   sh dev/k3-work/mac-haiku/mixa/run_rights.sh <Tool folder> <work folder, outside the repository, not there yet>
# Run from the root of the checkout. Changes nothing under docs/.
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
R=docs/com.mtk.map/rights
INC=$ROOT/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include
SW=$(sed -n 's/^mac\.switches=//p' "$T/lmx.build" | tr -d '\r')
mkdir -p "$P/off/src/modules" "$P/off/out" "$P/del/src/modules" "$P/del/out" || exit 2
# official
cp "$R/access.lm2" "$R/sodium.lm2" "$R/check/check.lm2" "$P/off/src/modules/" || exit 2
( cd "$P/off/out" && "$T/lmx" "$ROOT/$R/check/recipe.lm2" "$P/off/src" "$ROOT/$R/check/program.lm2" "$P/off/out" ) > "$P/off/translate.out" 2> "$P/off/translate.err"
t=$?
echo "official translate: exit $t"
if [ "$t" = 0 ]; then
    "$TCC" $SW -I"$INC" -c -o "$P/off/out/lmx.o" "$P/off/out/lmx.c" > "$P/off/compile.out" 2>&1
    echo "official compile to an object (not linked): exit $?"
else
    echo "official translate refused: see $P/off/translate.out"
fi
# delegation: the lines of check.lm2 from the start group to the line that prints `delegation OK`, verbatim, in a module of their own
L=$(grep -n 'c.puts("delegation OK")' "$R/check/check.lm2" | head -n 1 | cut -d: -f1)
S0=$(grep -n -E '^    start:[[:space:]]*$' "$R/check/check.lm2" | head -n 1 | cut -d: -f1)
[ -n "$L" ] && [ -n "$S0" ] || { echo "the check has no delegation part as expected" >&2; exit 2; }
{
    echo 'include: "<stdio.h>"'
    echo ''
    echo '# delegation.lm2 (mac-haiku, copied by run_rights.sh from check/check.lm2): the delegation part of the rights check, verbatim, without the sodium part'
    echo 'MixRightsDelegation:'
    echo '    import: @MixAuthority'
    sed -n "${S0},${L}p" "$R/check/check.lm2"
    echo '            return: 0'
} > "$P/del/src/modules/delegation.lm2"
cp "$R/access.lm2" "$P/del/src/modules/" || exit 2
printf 'MixRightsDelegation.start\\run()\n' > "$P/del/program.lm2"
cp "$R/check/recipe.lm2" "$P/del/recipe.lm2"
( cd "$P/del/out" && "$T/lmx" "$P/del/recipe.lm2" "$P/del/src" "$P/del/program.lm2" "$P/del/out" ) > "$P/del/translate.out" 2> "$P/del/translate.err"
t=$?
echo "delegation translate: exit $t"
[ "$t" = 0 ] || exit "$t"
"$TCC" $SW -I"$INC" -o "$P/del/out/lmx" "$P/del/out/lmx.c" > "$P/del/compile.out" 2>&1
c=$?
echo "delegation compile and link (no libsodium): exit $c"
[ "$c" = 0 ] || exit "$c"
"$P/del/out/lmx" > "$P/del/run.out" 2> "$P/del/run.err" < /dev/null
r=$?
echo "delegation run: exit $r"
cat "$P/del/run.out"
exit "$r"

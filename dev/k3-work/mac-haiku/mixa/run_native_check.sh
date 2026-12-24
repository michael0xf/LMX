#!/bin/sh
# dev/k3-work/mac-haiku/mixa/run_native_check.sh (mac-haiku, 24 December 2026): the native check of the Mix drafts,
# docs/com.mtk.map/validation/native, on this Mac with TinyCC and a Tool that exists already (no seed, no GCC).
# The README of that check builds the Tool from seed/linux with GCC; here the Tool is taken as it stands.
#   sh dev/k3-work/mac-haiku/mixa/run_native_check.sh <Tool folder> <work folder, outside the repo, not there yet>
# The Tool folder holds lmx, lmx.lmx and lmx.build (for example build/mac-haiku/tool-f9373e0f9/b).
# Run from the root of the checkout. Steps: 1 the Tool translates the package `modules` (recipe.lm2: http, lmx_commander, check.lm2) into lmx.c;
# 2 TinyCC compiles lmx.c with the switches of the Mac row of the Tool's lmx.build; 3 the program runs (exit 0 and three lines of the check).
# It reads the drafts only; it changes nothing under docs/, and it does not run validation/temporary (the window and HTTP adapters).
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
N=docs/com.mtk.map/validation/native
mkdir -p "$P/src/modules" "$P/out" || exit 2
cp docs/com.mtk.map/http/*.lm2 docs/com.mtk.map/lmx_commander/*.lm2 "$N/check.lm2" "$P/src/modules/" || exit 2
echo "modules: $(ls "$P/src/modules" | wc -l | tr -d ' ') .lm2 files in the package"
( cd "$P/out" && "$T/lmx" "$ROOT/$N/recipe.lm2" "$P/src" "$ROOT/$N/program.lm2" "$P/out" ) > "$P/translate.out" 2> "$P/translate.err"
t=$?
echo "1 translate: exit $t"
[ "$t" = 0 ] || exit "$t"
SW=$(sed -n 's/^mac\.switches=//p' "$T/lmx.build" | tr -d '\r')
"$TCC" $SW -o "$P/out/lmx" "$P/out/lmx.c" > "$P/compile.out" 2>&1
c=$?
echo "2 compile with TinyCC: exit $c"
[ "$c" = 0 ] || exit "$c"
"$P/out/lmx" > "$P/run.out" 2> "$P/run.err" < /dev/null
r=$?
echo "3 run: exit $r"
cat "$P/run.out"
exit "$r"

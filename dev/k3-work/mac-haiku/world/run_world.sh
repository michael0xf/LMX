#!/bin/sh
# dev/k3-work/mac-haiku/world/run_world.sh (mac-haiku, 24 December 2026): the World Wide Mix draft of docs/com.mtk.map/world on this Mac, with the
# Tool folder given as the argument.
#   1 the check WorldCheck.start\run: docs/com.mtk.map/world/check/program.lm2 with its recipe; the seven modules of the package, as the README of
#     the world lists them: world/tree.lm2, world/value.lm2, world/check/check.lm2, rights/access.lm2, rights/sodium.lm2, http/address.lm2 and
#     lmx_commander/document.lm2 (copied into the package's modules folder);
#   2 the reader of owner.lmx and example.lmx: readworld.lm2 with readworld_program.lm2 (the kernel's Reader and Builder, by path).
# Each product is translated by the Tool, compiled by TinyCC with the Mac switches of the Tool's lmx.build, and run from the root of the checkout
# (the reader reads by paths). The outputs and the exit codes are printed. Nothing under docs/ is changed.
#   sh dev/k3-work/mac-haiku/world/run_world.sh <Tool folder> <work folder, outside the repository, not there yet>
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
W=docs/com.mtk.map/world
HERE=dev/k3-work/mac-haiku/world
SW=$(sed -n 's/^mac\.switches=//p' "$T/lmx.build" | tr -d '\r')
mkdir -p "$P/check/src/modules" "$P/check/out" "$P/read/src/modules" "$P/read/out" || exit 2

# 1 the check
cp "$W/tree.lm2" "$W/value.lm2" "$W/check/check.lm2" docs/com.mtk.map/rights/access.lm2 docs/com.mtk.map/rights/sodium.lm2 docs/com.mtk.map/http/address.lm2 docs/com.mtk.map/lmx_commander/document.lm2 "$P/check/src/modules/" || exit 2
( cd "$P/check/out" && "$T/lmx" "$ROOT/$W/check/recipe.lm2" "$P/check/src" "$ROOT/$W/check/program.lm2" "$P/check/out" ) > "$P/check/translate.out" 2> "$P/check/translate.err"
t=$?
echo "1 check: translate by the Tool: exit $t"
if [ "$t" != 0 ]; then
    head -n 6 "$P/check/translate.err"
else
    "$TCC" $SW -o "$P/check/out/lmx" "$P/check/out/lmx.c" > "$P/check/cc.out" 2>&1
    c=$?
    echo "1 check: compile with TinyCC: exit $c"
    if [ "$c" != 0 ]; then
        head -n 6 "$P/check/cc.out"
    else
        "$P/check/out/lmx" < /dev/null > "$P/check/run.out" 2> "$P/check/run.err"
        r=$?
        echo "1 check: output:"; cat "$P/check/run.out"
        echo "1 check: run exit $r"
        [ -s "$P/check/run.err" ] && { echo "stderr:"; head -n 5 "$P/check/run.err"; }
    fi
fi

# 2 the reader of the two documents
cp "$HERE/readworld.lm2" "$P/read/src/modules/" || exit 2
( cd "$P/read/out" && "$T/lmx" "$ROOT/$W/check/recipe.lm2" "$P/read/src" "$ROOT/$HERE/readworld_program.lm2" "$P/read/out" ) > "$P/read/translate.out" 2> "$P/read/translate.err"
t=$?
echo "2 read: translate by the Tool: exit $t"
if [ "$t" != 0 ]; then
    head -n 6 "$P/read/translate.err"
else
    "$TCC" $SW -o "$P/read/out/lmx" "$P/read/out/lmx.c" > "$P/read/cc.out" 2>&1
    c=$?
    echo "2 read: compile with TinyCC: exit $c"
    if [ "$c" != 0 ]; then
        head -n 6 "$P/read/cc.out"
    else
        "$P/read/out/lmx" < /dev/null > "$P/read/run.out" 2> "$P/read/run.err"
        r=$?
        echo "2 read: output:"; cat "$P/read/run.out"
        echo "2 read: run exit $r"
        [ -s "$P/read/run.err" ] && { echo "stderr:"; head -n 5 "$P/read/run.err"; }
    fi
fi

#!/bin/sh
# test_list3.sh TOOL (helper, 26 December 2026): the check beside the list road's acceptance row (opus, 26 December): one start of the tool
# with a list of three prepared cases, one of them refused (names: exit 0; test_expression: exit 15, a refusal is an answer; base: exit 0),
# and the codes are read from the stream; the start exits 0 (every case ran to its end). Then the limit: names with one second: its line
# says exit 124 and the start exits 1. The prepared folders are those of the five-case acceptance test (/tmp/k3-coder-lm3acc-list-test).
# A program in tests that starts the tool is not used: it would need the test program to spawn the tool and read its stream, which the
# acceptance's rows do not express. This script is the check beside the row. WSL only, through the room (room_wsl_q.sh), light (three
# translations with three places and one second of the limit).
set -u
TOOL=${1:?the tool}
P=/tmp/k3-coder-lm3acc-list-test
R=/tmp/k3-coder-list3
for n in names test_expression base; do
    [ -f "$P/$n/sources/recipe.lm2" ] || { echo "no prepared case $n in $P (run the five-case test first)" >&2; exit 2; }
done
rm -rf "$R"
mkdir -p "$R" || exit 2
: > "$R/three.list"
for n in names test_expression base; do
    mkdir -p "$R/three/$n/product" || exit 2
    printf '%s\t%s\t%s\t%s\t%s\n' "$n" "$P/$n/sources/recipe.lm2" "$P/$n/sources" "$P/$n/sources/program.lm2" "$R/three/$n/product" >> "$R/three.list"
done
cd "$R" || exit 2
"$TOOL" "$R/three.list" 900 3 > "$R/three.stream" 2> "$R/three.err"
echo "three cases: the start exited $?"
cat "$R/three.stream"
mkdir -p "$R/limit/names/product" || exit 2
printf '%s\t%s\t%s\t%s\t%s\n' names "$P/names/sources/recipe.lm2" "$P/names/sources" "$P/names/sources/program.lm2" "$R/limit/names/product" > "$R/limit.list"
"$TOOL" "$R/limit.list" 1 1 > "$R/limit.stream" 2> "$R/limit.err"
echo "limit of one second: the start exited $?"
cat "$R/limit.stream"
echo "=== done"

#!/bin/bash
# judge_prepare_row.sh NAME   (haiku, 28 December 2026: one row of the list judge, prepared the acceptance's way for list mode:
# LMX_LIST=1 LMX_CASE_WAY=short; the tool translates the rows of a list by ONE start). judge_list.sh sets the environment
# (OUT, W, TREE, TABLE, LMXDEV, PP) and runs it for each row. The row's folder gets its recipe, its sources and its program; the
# translation itself is judge_list.sh's, in one start of each tool.
set -u
name=$1
L=$OUT/lines
mkdir -p "$L" || exit 2
skip() { printf '%s\t%s\n' "$name" "$1" > "$L/$name.skip"; exit 0; }
line=$(awk -F '\t' -v n="$name" '$1 == n {print; exit}' "$TABLE")
[ -n "$line" ] || skip "not in the table"
file=$(printf '%s' "$line" | cut -f2)
entry=$(printf '%s' "$line" | cut -f3)
note=$(printf '%s' "$line" | cut -f5)
case "$note" in
    packages:*) skip "packages row (not judged here)" ;;
    library:*) skip "library row (not judged here)" ;;
esac
R=$W/$name
rm -rf "$R" && mkdir -p "$R" || skip "no folder"
if ! ( env -u LMX_CASE_CLOSURE LMX_PREPARE="$PP" LMX_DEV_TOOLS="$LMXDEV" LMX_LIST=1 LMX_CASE_WAY=short sh "$LMXDEV/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$R/sources" "$TREE/lmx-dev/kernel-3/tests/$file" "$entry" ) > "$R/prepare.out" 2> "$R/prepare.err"; then
    skip "preparation refused: $(grep -m1 . "$R/prepare.err" | cut -c1-160)"
fi
case "$note" in
    *"start: full;"*) sed -i 's/^recipe:$/recipe:\n    start: full/' "$R/sources/recipe.lm2" ;;
    *"start: compact;"*) sed -i 's/^recipe:$/recipe:\n    start: compact/' "$R/sources/recipe.lm2" ;;
esac
echo ok > "$L/$name.prep"
exit 0

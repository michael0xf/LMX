#!/bin/sh
# Run from the repository root. Every tested path is under a fresh directory.
set -eu
[ "$#" -eq 1 ] || { echo 'usage: marks.sh TOOL' >&2; exit 2; }
tool=$(realpath "$1")
port=$(cd "$(dirname "$0")/.." && pwd)
root=$(cd "$port/../../../.." && pwd)
. "$root/tools/lmx_dev/target_row.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$tool.build" "${ATOMIC:-}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
work=$(cd "$work" && pwd)
mkdir -p "$work/src/modules" "$work/bin" "$work/run"
cp "$port/marks.lm2" "$port/operations.lm2" "$work/src/modules/"
cp "$port/tests/marks.lm2" "$work/src/modules/check.lm2"
printf '%s\n' 'MarksCheck.test\run()' > "$work/program.lm2"
"$tool" "$port/../../validation/native/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
"${CC:-tcc}" $CFLAGS -std=c99 -I"$port" -o "$work/bin/lmx" "$work/bin/lmx.c" $LIBS
cd "$work/run"
touch .test-created-here
mkdir -p left/tree/a left/dest right abc/skip/under/with ab target reverse direct moved
printf alone > left/single
printf other > right/other
printf back > left/tree/a/again
printf excluded > left/tree/a/omit
dd if=/dev/zero of=left/tree/keep bs=150000 count=1 2>/dev/null
for name in one two; do
    path=abc/skip/under/with/$name
    mkdir -p "$path"
    printf '%s' "$name" > "$path/same"
    printf excluded > "$path/omit"
done
printf excluded > abc/skip/omit
printf ordinary > abc/public
printf block > target/abc
cp -r left/tree group
cp -r left/tree remove
mkdir -p delete-one
printf untouched > delete-one/second
printf delete > delete-one/first
printf old > victim
printf replacement > new
for name in $(seq 1 96); do printf '%s' "$name" > "many-$name"; done
ln -s ../left left/link
"$work/bin/lmx" || { rc=$?; echo "marks check $rc failed" >&2; exit "$rc"; }
cmp right/tree/keep left/tree/keep
test "$(cat right/tree/a/again)" = back
test ! -e right/tree/a/omit
test ! -e right/again
test "$(cat left/dest/single)" = changed
test "$(cat left/dest/previous)" = alone
test "$(cat right/other)" = other
test "$(find target -type f | LC_ALL=C sort)" = "$(printf '%s\n' target/abc/public \
    target/abc/skip/under/with/one/same target/abc/skip/under/with/two/same)"
for name in one two; do
    test "$(cat "target/abc/skip/under/with/$name/same")" = "$name"
done
test "$(cat reverse/abc/skip/under/with/one/same)" = one
test ! -e reverse/one
test ! -e reverse/abc/skip/under/with/one/omit
test "$(cat reverse/abc/skip/under/with/two/omit)" = excluded
test -d direct/ab
test "$(cat direct/same)" = one
test ! -e direct/abc
cmp left/tree/keep moved/group/keep
test "$(cat moved/group/a/again)" = back
test ! -e moved/group/a/omit
test ! -e group/a/again
test ! -e group/keep
test "$(cat group/a/omit)" = excluded
test ! -e remove/keep
test ! -e remove/a/again
test ! -e delete-one/first
test "$(cat remove/a/omit)" = excluded
test "$(cat delete-one/second)" = untouched
test "$(cat victim)" = replacement
for name in $(seq 1 96); do cmp "many-$name" "right/many-$name"; done
test -z "$(find . -name '.lmx-part-*' -print)"
echo 'PASS: two panels, grouping, nested exclusions, retry, relative paths, partial move and delete'

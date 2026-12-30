#!/bin/sh
# Linux fixture. Only the translated program performs the operation under
# test. All paths, including the journal and the simulated foreign files,
# live below a new private temporary directory.
set -eu
tool=$(realpath "$1")
n=$(cd "$(dirname "$0")/.." && pwd -P)
cd "$n/../../../.."
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' INT HUP TERM
mkdir -p "$out/src/modules" "$out/product" "$out/home" "$out/application"
cp "$n/tables/sheet.lm2" "$n/rename_io.lm2" "$n/tests/rename_journal.lm2" "$out/src/modules/"
printf '%s\n' 'recipe:' '    start: compact' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$out/src/recipe.lm2"
printf '%s\n' 'RenameJournalCheck.start\run()' > "$out/src/program.lm2"
"$tool" "$out/src/recipe.lm2" "$out/src" "$out/src/program.lm2" "$out/product"
. tools/lmx_dev/target_row.sh
lmx_target seed/linux/lmx.build ""
${CC:-gcc} $CFLAGS -std=c99 -I"$n" "$out/product/lmx.c" -o "$out/product/lmx" $LIBS
cd "$out/home"
export HOME="$PWD" LMX_APP_DIR="$out/application"
journal="$LMX_APP_DIR/data/.lmx-rename.pending"
unset INTERRUPT_AT CANCEL_AT OCCUPY_AT REOPEN_LOG
expect_result() {
    wanted=$1
    shift
    rc=0
    env "$@" "$out/product/lmx" || rc=$?
    if [ "$rc" -ne "$wanted" ]; then
        echo "Expected exit $wanted, received $rc for $*" >&2
        exit 1
    fi
}
originals() {
    test "$(cat A)" = alpha
    test "$(cat B)" = bravo
    test "$(cat C)" = charlie
    test ! -e "$journal"
    test "$(find . -maxdepth 1 -type f | wc -l)" -eq 3
}
printf alpha > A
printf bravo > B
printf charlie > C
RENAME_PLAN=$(printf '%s\tA\tB\t1\n%s\tB\tC\t1\n%s\tC\tA\t1' "$PWD" "$PWD" "$PWD")
export RENAME_PLAN
# Before the first move, after each temporary name, between phases,
# and after each publication including the final uncommitted step.
for i in 0 1 2 3 4 5 6 7; do
    expect_result 9 INTERRUPT_AT="$i"
    test -f "$journal"
    test ! -e "$HOME/.lmx-rename.pending"
    expect_result 0 REOPEN_LOG=1
    originals
    expect_result 13 CANCEL_AT="$i"
    originals
done
# Recovery must preserve an unrelated occupant of the original path.
expect_result 9 INTERRUPT_AT=1
printf foreign > A
expect_result 22 REOPEN_LOG=1
test "$(cat A)" = foreign
test -f "$journal"
rm A
expect_result 0 REOPEN_LOG=1
originals
# Race on the second destination after the first has been published.
RENAME_PLAN=$(printf '%s\tA\tE\t1\n%s\tB\tD\t1' "$PWD" "$PWD")
expect_result 13 OCCUPY_AT=4
test "$(cat D)" = foreign
rm D
originals
echo 'PASS rename cancellation, interrupted cycles, rollback obstruction and destination occupied mid-run'

#!/usr/bin/env bash
# Run from the repository root. The tool must include repeat.patch.
set -eu
[ "$#" = 2 ] || { echo "usage: bash $0 TOOL CASE" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
mkdir -p "$work/src/test" "$work/out"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
program="$work/src/test/probe.lm2"
case "$2" in
    lifetime) entry=Lifetime; expected=0; cp "$here/repeat/lifetime.lm2" "$program" ;;
    native-exit) entry=ExitCheck; expected=53; cp "$here/repeat/native-exit.lm2" "$program" ;;
    endturn|return)
        entry=Launch; expected=37
        cp "$here/repeat/report.lm2" "$program"
        if [ "$2" = return ]; then
            sed '/^Launch:$/,$ { /sys.endturn()/d;s/return: 2/return: 0/; }' "$here/repeat/report.lm2" > "$program"
        fi ;;
    copies)
        # Use mac-haiku's actual comparison of all six sets. Supply only the root and its arena.
        entry=CheckCopies; expected=0
        judge=dev/k3-work/texts/modifier-tables/tests/judge_modifiers.lm2
        git show "HEAD:$judge" > "$work/judge"
        awk '/^Judge:$/ {print; print "    arena :@KernelArena"; print "    top :@KernelLmx"; found=1; next}
             found && /^    run:$/ {skip=1; print "    check:"; next}
             /^        if: top = 0$/ {skip=0}
             !skip && !/^end: Judge$/ {print}' "$work/judge" > "$program"
        cat "$here/modifiers/copies.lm2" >> "$program" ;;
    *) echo 'Select lifetime, native-exit, endturn, return or copies' >&2; exit 2 ;;
esac
printf '%s.run()\n' "$entry" > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/out"
"${CC:-gcc}" $CFLAGS -O0 -Ithird_party/sljit/sljit_src -o "$work/out/lmx" "$work/out/lmx.c" $LIBS
cd "$work/out"
# Bash 3.2 with nounset can exit successfully before running a command
# prefixed by an empty array. Keep the executable explicit on both paths.
rc=0
if command -v timeout >/dev/null; then
    timeout 20 ./lmx > actual 2>&1 || rc=$?
else
    ./lmx > actual 2>&1 || rc=$?
fi
cat actual
test "$rc" = "$expected"
case "$2" in
    return|endturn) printf 'once\nthird\n' > wanted; cmp actual wanted ;;
    lifetime) grep -q 'lifetime PASS' actual; grep -q 'main algorithm did not come to its end' actual ;;
    copies) test "$(grep -c '^addresses .* overflow 0$' actual)" = 3
            test "$(grep -Ec 'both [1-9][0-9]* lift only 0 table only 0$' actual)" = 18 ;;
esac
echo "$2 PASS (exit $rc)"

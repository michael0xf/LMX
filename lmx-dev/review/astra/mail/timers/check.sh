#!/usr/bin/env bash
# Run from the LMX root with a tool built from the patched kernel.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
shift
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
timer_program() {
    local name="$1" directory="$work/$1" result=0
    local entry
    entry=$(sed -n 's/^\([A-Za-z][A-Za-z0-9_]*\):$/\1/p' "$here/$name.lm2" | head -1)
    test -n "$entry"
    mkdir -p "$directory/src/test" "$directory/out"
    cp "$here/$name.lm2" "$directory/src/test/probe.lm2"
    printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$directory/src/recipe.lm2"
    printf '%s.run()\n' "$entry" > "$directory/src/program.lm2"
    "$tool" "$directory/src/recipe.lm2" "$directory/src" "$directory/src/program.lm2" "$directory/out" > "$directory/translation.log" 2>&1 || result=$?
    if [[ "$name" = non_integer ]]; then
        if [[ "$result" = 0 ]] || ! grep -Eq 'number with a fraction|whole number of milliseconds' "$directory/translation.log"; then
            cat "$directory/translation.log"
            return 1
        fi
    else
        if [[ "$result" != 0 ]]; then
            cat "$directory/translation.log"
            return 1
        fi
        local program="$directory/out/lmx"
        "${CC:-gcc}" $CFLAGS -o "$program" "$directory/out/lmx.c" $LIBS
        case "$name" in
            invalid|negative)
                "$program" > "$directory/invalid.log" 2>&1 || result=$?
                test "$result" = 16
                grep -F 'sys.actor: expected a positive finite number' "$directory/invalid.log" ;;
            interpreted)
                ACTOR_SOURCE="$(cat "$here/own.lm2")" "$program"
                local refused
                for refused in invalid negative; do
                    result=0
                    ACTOR_SOURCE="$(cat "$here/$refused.lm2")" "$program" > "$directory/$refused.log" 2>&1 || result=$?
                    test "$result" = 12
                    grep -F 'sys.actor: expected a positive finite number' "$directory/$refused.log"
                done ;;
            *) "$program" ;;
        esac
    fi
    printf 'timers %s PASS\n' "$name"
}
if [[ $# = 0 ]]; then set -- liveness changes own interpreted invalid negative non_integer; fi
for test_name in "$@"; do
    case "$test_name" in
        liveness|changes|own|interpreted|invalid|negative|non_integer) timer_program "$test_name" ;;
        *) echo "Unknown timers case $test_name" >&2; exit 2 ;;
    esac
done

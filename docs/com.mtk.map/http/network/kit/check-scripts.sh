#!/bin/sh
# Exercise the installed launcher with a script that leaves the result empty
# and one that explicitly returns a number. Both stdout and status matter.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh check-scripts.sh KIT' >&2; exit 2; }
kit=$(cd "$1" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
run() {
    status=0
    env -i LC_ALL=C HOME="$work" LMX_KIT_HOME="$work/profile" TERM=dumb PATH=/nonexistent \
        "$kit/mix" --run "$work/my script.lmx" >"$work/actual" || status=$?
    if [ "$status" != "$1" ] || ! cmp "$work/expected" "$work/actual"; then
        printf 'Expected exit %s, got %s. Actual script output follows.\n' "$1" "$status" >&2
        cat "$work/actual" >&2
        exit 1
    fi
}
printf '%s\n' 'c.puts("hello")' >"$work/my script.lmx"
printf '%s\n' hello >"$work/expected"
run 0
printf '%s\n' 'Status:' '    return: int' '    run:' '        return: 7' 'c.puts("hello")' 'Status\run()' >"$work/my script.lmx"
printf '%s\n' 7 >>"$work/expected"
run 7
echo 'PASS script output and exit status with and without return.'

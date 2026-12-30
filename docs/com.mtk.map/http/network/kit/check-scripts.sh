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
    expected=$1
    shift
    status=0
    env -i LC_ALL=C HOME="$work" LMX_KIT_HOME="$work/profile" TERM=dumb PATH=/nonexistent \
        "$kit/lmx" "$@" >"$work/actual" || status=$?
    if [ "$status" != "$expected" ] || ! cmp "$work/expected" "$work/actual"; then
        printf 'Expected exit %s, got %s. Actual script output follows.\n' "$expected" "$status" >&2
        cat "$work/actual" >&2
        exit 1
    fi
}
printf '%s\n' 'c.puts("hello")' >"$work/my script.lmx"
printf '%s\n' hello >"$work/expected"
run 0 run: "$work/my script.lmx"
run 0 "run: \"$work/my script.lmx\""
printf '%s\n' 'Status:' '    return: int' '    run:' '        return: 7' 'c.puts("hello")' 'Status\run()' >"$work/my script.lmx"
printf '%s\n' 7 >>"$work/expected"
run 7 run: "$work/my script.lmx"
run 7 "run: \"$work/my script.lmx\""
if "$kit/lmx" 'run: "unterminated.lmx' >"$work/actual" 2>&1; then exit 1; else test "$?" = 2; fi
"$kit/lmx" help | grep -Fq 'lmx run:'
"$kit/lmx" install: help | grep -Fq 'lmx install: list'
echo 'PASS script output and exit status with and without return.'

# Use the real service model and launcher in an empty directory. No compiler,
# installed packages or network access are needed to generate the sources.
orders=$(cd "$(dirname "$0")/../../orders" && pwd -P)
cp "$orders/service.lmx" "$work/service.lmx"
(
    cd "$work"
    generate() {
        env -i LC_ALL=C HOME="$work" TERM=dumb PATH=/nonexistent "$kit/lmx" service </dev/null
    }
    generate >generated.lm2
    grep -Fq 'CREATE TABLE IF NOT EXISTS orders' generated.lm2
    cmp program.lm2 "$orders/program.lm2"
    printf 'keep this file\n' >program.lm2
    if generate >repeat.lm2 2>refusal; then exit 1; fi
    printf 'keep this file\n' | cmp - program.lm2
    test ! -s repeat.lm2
    rm program.lm2
    printf 'service: 0\n' >service.lmx
    if generate >invalid.lm2 2>refusal; then exit 1; fi
    test ! -e program.lm2 && test ! -s invalid.lm2
)
echo 'PASS microservice builder, existing file protection and invalid description.'

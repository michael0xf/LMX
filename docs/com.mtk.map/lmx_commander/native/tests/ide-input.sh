#!/bin/sh
# The valid prefix has an observable side effect. A truncated or overlong
# transmission must fail before the first line is executed.
set -eu
[ "$#" = 1 ] || { echo "usage: sh ide-input.sh COMMANDER" >&2; exit 2; }
commander=$(realpath "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
cd "$work"
printf '# ж\r\nc.puts("draft-only")\r\nc.exit(17)\r\n' >source
run() {
    rc=0
    cat source | timeout 60 "$commander" --run "-$1" >out 2>err || rc=$?
    if [ "$rc" != "$2" ]; then cat out err; exit 1; fi
    if [ "$rc" = 17 ]; then
        grep -Fxq draft-only out
    else
        test ! -s out
        grep -Fq "$3" err
    fi
}
size=$(wc -c <source)
run "$size" 17
run "$((size + 1))" 2 'exact source snapshot'
run "$((size - 1))" 2 'exact source snapshot'
printf '#%70000s\n' '' >large
cat source >>large
mv large source
run "$(wc -c <source)" 17
printf 'hello:\r\n    ж: )\r\n' >source
run "$(wc -c <source)" 2 'IDE:2:9:'
run 18446744073709551616 2 'invalid source length'
echo 'PASS IDE checked snapshot, UTF-8, CRLF, length and short reads'

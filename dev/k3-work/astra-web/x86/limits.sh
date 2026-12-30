#!/bin/sh
# Same declarations on the 64-bit build host and on both 32-bit targets.
set -eu
[ "$#" = 1 ] || { echo "usage: limits.sh HOST_TOOL" >&2; exit 2; }
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
mkdir "$dir/modules" "$dir/out"
printf '%s\n' 'LimOverLimit.run()' >"$dir/main.lm2"
ulimit -s 65536
ulimit -v 1550000
check() {
    printf '%s\n' 'recipe:' '    packages: modules' '    product: "lmx.c"' \
        '    targets:' "        $1:" '            libraries: ""' '    checks:' >"$dir/recipe.lm2"
    printf '%s\n' 'include: "<stddef.h>"' '' 'LimOverLimit:' '    import: @layout' '    return: int' '    run:' \
        "        a :${2}int" '        return: 0' >"$dir/modules/over_limit_declared.lm2"
    rc=0
    "$tool" "$dir/recipe.lm2" "$dir" "$dir/main.lm2" "$dir/out" >"$dir/log" 2>&1 || rc=$?
    if [ "$rc" != "$3" ] || ! grep -Fq "$4" "$dir/log"; then
        cat "$dir/log" >&2
        echo "$1 $2 expected exit $3, got $rc" >&2
        exit 1
    fi
    echo "$1 $2 OK ($rc)"
}
tool=$1
axes='[1][1][1][1][1][1][1][1]'
axes=$axes$axes$axes$axes
for target in dos nt32 i386; do
    check "$target" '[32768][32768]' 11 'more elements than a size can count'
    check "$target" "$axes" 11 'more axes than a size can count'
    check "$target" '[31][32]' 0 'tool: text:'
done
check win "$axes" 0 'tool: text:'
check default "$axes" 0 'tool: text:'

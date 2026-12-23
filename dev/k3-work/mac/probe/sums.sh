#!/bin/sh
# each line in a program of its own, the C of its method shown, the folder removed after. From the root of the checkout:
#   sh dev/k3-work/mac/probe/sums.sh <gen folder> [line …]      (N and M are the long numerals; "; " parts two statements)
S=$(pwd)/build/mac
mkdir -p "$S"
G=$(cd "$1" && pwd) || exit 2
LINES_DEFAULT="'a :double 1.0 / 3.0' 'b :double 1.0 / 3.0 * 3.0' 'c :double 2.0 / 7.0' 'd :double 7.0 / 2.0' 'e :ldouble N + 1.0' 'f :ldouble 1.0 + N' 'g :ldouble N - 1.0' 'h :ldouble N + 2.5' 'i :ldouble N + 1' 'j :ldouble 1 + N' 'n :double 2.0; a :double n + N' 'k :int 2; a :ldouble k + N' 'm :ldouble N * 2' 'o :ldouble -N' 'p :int N = N' 'q :int N ? 1 : 2' 'r :ldouble M + 1.0' 's :float 1.0 / 3.0' 't :double 1.0 / 3.0 + 1.0' 'u :double 2.0; a :double u + 1.0 / 3.0' 'v :double -(1.0 / 3.0)' 'w :int 1.0 / 3.0 > 0.3' 'x :int 1; a :double x ? 1.0 / 3.0 : 2.5' 'y :double 0.0; y := 1.0 / 3.0' 'z :int 1.0 / 3.0'"
[ $# -gt 1 ] && shift || eval "set -- $LINES_DEFAULT"
for line in "$@"; do
    text=$(printf '%s' "$line" | sed 's/N/0.1234567890123456789012345/g; s/M/12345678901234567890123.0/g; s/; /\
        /g')
    T=$(mktemp -d "$S/s1.XXXXXX") || exit 2
    mkdir -p "$T/k/tests" "$T/p"
    cp -R "$G/sources/." "$T/k/"
    printf 'include: "<stddef.h>"\n\nSums:\n    import: @layout\n    return: int\n    run:\n        %s\n        return: 0\n' "$text" > "$T/k/tests/sums.lm2"
    if sh tools/lmx_dev/prepare_case.sh "$T/k" "$T/src" "$T/k/tests/sums.lm2" 'Sums\run' > /dev/null; then
        ( cd "$T/p" && "$G/3/lmx" "$T/src/recipe.lm2" "$T/src" "$T/src/program.lm2" "$T/p" > out 2>&1 )
        code=$?
        got=
        [ ! -f "$T/p/lmx.c" ] || got=$(awk '/^static int l_Sums_Sums_run_[a-z0-9]*\(void\)$/{p=1} p{print} p&&/^}/{exit}' "$T/p/lmx.c" | { [ -n "${FULL:-}" ] && cat || grep -E ' := | = '; } | tr '\n' ' ' | sed 's/0\.1234567890123456789012345/N/g; s/12345678901234567890123\.0/M/g')
        echo "$line => exit $code $got$([ "$code" = 0 ] || head -2 "$T/p/out" | tr '\n' ' ' | cut -c1-160)"
    fi
    rm -rf "$S"/s1.??????
done

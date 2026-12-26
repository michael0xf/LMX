#!/bin/sh
# Translate each case separately so a refusal cannot mask a second one.
# Exit nonzero if any program cannot be translated, compiled or run.
set -eu
[ "$#" = 1 ] || { echo "usage: sh probe_vectors.sh TOOL" >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
. "$root/tools/lmx_dev/target_row.sh"
printf '%s\n' 'recipe:' '    program: examples' '    product: "lmx.c"' '    checks:' > "$work/recipe.lm2"
printf '%s\n' 'Probe\run()' > "$work/program.lm2"
status=0
for name in empty resize merge cursor pointer linefield; do
    mkdir -p "$work/$name/examples" "$work/$name/out"
    cp "$here/probes/$name.lm2" "$work/$name/examples/"
    printf '\n%s\n' "$name"
    out=$work/$name/out
    if "$tool" "$work/recipe.lm2" "$work/$name" "$work/program.lm2" "$out"; then
        flags=$out/lmx.build
        [ -f "$flags" ] || flags=$tool.build
        lmx_target "$flags" "${ATOMIC:-}"
        if "${CC:-tcc}" $CFLAGS -std=c99 -o "$out/lmx" "$out/lmx.c" $LIBS && "$out/lmx"; then
            echo "PASS $name"
        else
            echo "FAIL $name: compilation or execution"
            status=1
        fi
    else
        echo "FAIL $name: translator exit $?"
        status=1
    fi
done
exit "$status"

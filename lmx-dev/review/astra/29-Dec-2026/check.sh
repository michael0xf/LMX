#!/bin/sh
# Run from the repository root with a Linux kernel tool and its companion files.
set -eu
here=$(CDPATH='' cd "$(dirname "$0")" && pwd)
tool=$(realpath "${1:?Pass the path of the lmx kernel tool}")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
failed=0
run_probe() {
    dir="$work/$1"
    mkdir -p "$dir/src/test" "$dir/out"
    cp "$here/$1.lm2" "$dir/src/test/"
    printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$dir/recipe.lm2"
    printf '%s.%s()\n' "$2" "${3:-run}" > "$dir/program.lm2"
    echo "$1"
    "$tool" "$dir/recipe.lm2" "$dir/src" "$dir/program.lm2" "$dir/out"
    "${CC:-gcc}" $CFLAGS -o "$dir/out/lmx" "$dir/out/lmx.c" $LIBS
    result=0
    "$dir/out/lmx" || result=$?
    echo "exit $result"
    if [ "$result" -ne 0 ]; then failed=1; fi
}
case "${2:-models}" in
    models)
        run_probe independent_merge IndependentProbe
        run_probe nested_array NestedProbe
        run_probe subscriber ReceiverProbe
        ;;
    mail)
        run_probe mail_alias Letter turn
        run_probe mail_kept Letter turn
        ;;
    *) echo "Choose models or mail." >&2; exit 2 ;;
esac
exit "$failed"

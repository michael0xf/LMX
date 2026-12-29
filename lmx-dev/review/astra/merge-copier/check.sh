#!/bin/bash
# From the repository root. Use a tool containing the patched kernel.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
LMX_KERNEL=${LMX_KERNEL:-}
shift
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
run_probe() {
    local label=$1 file=$2 entry=$3 components dir="$work/$1"
    mkdir -p "$dir/src/test" "$dir/out"
    cp "$here/$file.lm2" "$dir/src/test/probe.lm2"
    if [ "$label" = wide ]; then
        for ((i=0; i<1000; i++)); do
            printf 'Unused%d:\n    num :int %d\n' "$i" "$((9000+i))" >"$dir/src/test/unused$i.lm2"
        done
    fi
    if [ -n "$LMX_KERNEL" ]; then
        mkdir "$dir/src/kernel"
        cp "$LMX_KERNEL"/*.lm2 "$dir/src/kernel/"
        components=$'    components: kernel\n'
    else
        components=""
    fi
    printf 'recipe:\n%s    packages: test\n    product: "lmx.c"\n    checks:\n' "$components" >"$dir/src/recipe.lm2"
    printf '%s()\n' "$entry" >"$dir/src/program.lm2"
    echo "=== $label ==="
    "$tool" "$dir/src/recipe.lm2" "$dir/src" "$dir/src/program.lm2" "$dir/out"
    gcc $CFLAGS -o "$dir/out/lmx" "$dir/out/lmx.c" $LIBS
    case "$label" in
        paths) sh "$here/tests/all.sh" "$dir/out/lmx" ;;
        meter|detail|reserve|fast) (cd "$dir/out" && . "$here/meter/run.sh") ;;
        *) "$dir/out/lmx" ;;
    esac
}
if [ "$#" -eq 0 ]; then set -- paths single batch alias cycle owner kept compiled; fi
for label in "$@"; do
    case "$label" in
        paths)    run_probe paths tests/check CheckMerge.run ;;
        single)   run_probe single ../29-Dec-2026/independent_merge IndependentProbe.run ;;
        wide)     run_probe wide ../29-Dec-2026/independent_merge IndependentProbe.run ;;
        batch)    run_probe batch batch Combined.run ;;
        alias)    run_probe alias ../29-Dec-2026/mail_alias Letter.turn ;;
        cycle)    run_probe cycle letters/cycle Letter.turn ;;
        owner)    run_probe owner letters/owner Letter.turn ;;
        kept)     run_probe kept ../29-Dec-2026/mail_kept Letter.turn ;;
        compiled) run_probe compiled compiled Compiled.run ;;
        storage)  run_probe storage cost/instance_storage Probe.run ;;
        threshold) run_probe threshold cost/name-threshold NameThreshold.run ;;
        meter|detail|reserve|fast) run_probe "$label" meter/meter MeterProbe.run ;;
        *) echo "unknown test $label" >&2 ; exit 2 ;;
    esac
done

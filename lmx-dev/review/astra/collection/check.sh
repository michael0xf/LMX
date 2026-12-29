#!/bin/bash
# Run from the checkout on Linux x86-64. The baseline and the real tree are read-only.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
tree=$(realpath "$2")
shift 2
tests=$(realpath -m "${LMX_TESTS:-$tree/lmx-dev/kernel-3/tests}")
repo=$PWD
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
kernel=lmx-dev/kernel-3/kernel
mkdir -p "after/$kernel"
cp "$tree/$kernel/"*.lm2 "after/$kernel/"
(cd after && git apply --check "$here/collection.patch" && git apply "$here/collection.patch")
build() {
    local out="$tmp/$1" root="$2" source="$3" entry="$4"
    mkdir -p "$out/src/kernel" "$out/src/test"
    cp "$root/$kernel/"*.lm2 "$out/src/kernel/"
    cp "$source" "$out/src/test/probe.lm2"
    printf 'recipe:\n    components: kernel\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$out/src/recipe.lm2"
    printf '%s()\n' "$entry" > "$out/src/program.lm2"
    (cd "$out" && "$tool" "$out/src/recipe.lm2" "$out/src" "$out/src/program.lm2" "$out")
}
suite() {
    local mode=$1 batch=$2
    local -a cases=(memory ownership collect_current collect_waits running_message running mail executor_mail post_values memory_returned)
    local -a rows=({1..10})
    if [[ $batch = extended ]]; then
        cases=(graph_dump types_arenas post_node)
        rows=(11 12 13)
    fi
    if [[ ! -e "$batch/lmx.c" ]]; then
        {
            printf 'include: "<stdlib.h>"\n'
            for case_name in "${cases[@]}"; do
                cat "$tests/$case_name.lm2"
                echo
            done
            if [[ $batch = extended ]]; then cat "$here/weak.lm2"; fi
            cat "$here/$batch.lm2"
        } > "$batch.lm2"
        build "$batch" after "$batch.lm2" CollectionSuite.run
    fi
    (
        cd "$batch"
        compile=(-o lmx lmx.c)
        if [[ $mode = asan ]]; then
            compile=(-fsanitize=address -fno-omit-frame-pointer -no-pie "${compile[@]}")
            export ASAN_OPTIONS=detect_leaks=0
        fi
        gcc $CFLAGS "${compile[@]}" $LIBS
        for n in "${rows[@]}"; do
            # The RSS threshold in memory_returned does not apply to ASan's quarantine.
            if [[ $mode = asan && $n = 10 ]]; then continue; fi
            echo "$mode $n"
            GC_CASE=$n timeout 120 ./lmx
        done
    )
}
places() {
    mkdir -p lmx-dev/kernel-3/tests
    cp "$tests/sljit_places.lm2" lmx-dev/kernel-3/tests/
    git apply "$here/sljit-places.patch"
    cat "$tests/sljit_emit.lm2" lmx-dev/kernel-3/tests/sljit_places.lm2 > places.lm2
    build places after places.lm2 SljitPlaces.run
    (cd places && gcc $CFLAGS -I"$repo/third_party/sljit/sljit_src" -o lmx lmx.c $LIBS && timeout 180 ./lmx)
}
ping() {
    if [[ ! -e base/lmx.c ]]; then
        build base "$tree" "$here/pingpong.lm2" Probe.turn
        build patched after "$here/pingpong.lm2" Probe.turn
    fi
}
trace() {
    ping
    for dir in base patched; do
        (
            cd "$dir"
            python3 "$here/trace.py"
            gcc $CFLAGS -o trace trace.c $LIBS
            cp lmx.lmx trace.lmx
            timeout 120 ./trace 2>trace.log || { tail trace.log; exit 1; }
        )
    done
    python3 "$here/trace.py" base/trace.log patched/trace.log
}
meter() {
    ping
    for dir in base patched; do
        (
            cd "$dir"
            gcc $CFLAGS -O0 -mno-red-zone -S -o plain.s lmx.c
            python3 "$here/count.py"
            gcc -pthread -no-pie -o measured counted.s report.c $LIBS
            cp lmx.lmx measured.lmx
            for n in 1 2 3; do
                timeout 180 ./measured 2>"result.$n" || { tail "result.$n"; exit 1; }
            done
            python3 "$here/count.py" "$dir"
        )
    done
}
if [[ $# = 0 ]]; then set -- suite places trace meter; fi
for task in "$@"; do
    case "$task" in
        suite|asan) suite "$task" suite; suite "$task" extended ;;
        places|trace|meter) "$task" ;;
        *) echo "unknown task: $task" >&2; exit 2 ;;
    esac
done

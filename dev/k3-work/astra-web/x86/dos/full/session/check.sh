#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
threads=$here/../../threads
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
compile() {
    "${DOS_CC:-i586-pc-msdosdjgpp-gcc}" -std=gnu99 -march=i386 -Os -Wall -Wextra -Werror \
        -Wno-unused-function -I"$threads" -include "$here/../fs.h" -I"$here" "$@" \
        "$here/check.c" -lemu -s -o "$work/runtest.exe"
}
if [ "$#" = 0 ]; then
    compile
    MEM=${MEM:-32} sh "$threads/boot.sh" runtest "$work/runtest.exe"
elif [ "$#" = 1 ] || [ "$#" = 2 ]; then
    native=$(cd "$here/../../../../../../../docs/com.mtk.map/lmx_commander/native" && pwd)
    if [ "$#" = 1 ]; then
        mkdir -p "$work/src/modules"
        sh "$native/gui/math_prebuild.sh" "$work/src/modules"
        set -- "$work" "$1"
    fi
    test -s "$1/math_examples.h"
    compile -DNC_DOS_PLOT_TEST -I"$1" -I"$native"
    case "${DOS_SESSION_TEST:-plot}" in plot|ide) ;; *) exit 2 ;; esac
    MEM=${MEM:-256} TIMEOUT=${TIMEOUT:-600} sh "$threads/boot.sh" "runtest ${DOS_SESSION_TEST:-plot}" \
        "$work/runtest.exe" "$2/LMX.EXE" "$2/LMX.LMX" "$2/LMX.DB"
else
    echo "usage: check.sh [[STAGED_DIR] COMMANDER_DIR]" >&2; exit 2
fi

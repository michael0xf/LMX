#!/bin/sh
# lmx-dev/libraries/process/check/check.sh (helper, 26 December 2026): the checks of process.c on POSIX (Linux, macOS). It builds process_child
# and process_check with the C compiler (CC, default cc), makes a scratch folder whose name has Cyrillic letters and a space, and runs the checks.
#   sh check.sh OUTDIR        OUTDIR: a folder below /tmp, made again; the checks print PASS or FAIL, the exit is 0 when all pass.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=${1:?usage: check.sh OUTDIR (a folder below /tmp)}
case $OUT in /tmp/*) ;; *) echo "OUTDIR is to be below /tmp: $OUT" >&2; exit 2 ;; esac
rm -rf "$OUT"
mkdir -p "$OUT/scratch/каталог с пробелом" || exit 2
CC=${CC:-cc}
$CC -std=gnu99 -Wall -Wextra -O1 -o "$OUT/process_child" "$HERE/process_child.c"
$CC -std=gnu99 -Wall -Wextra -O1 -o "$OUT/process_check" "$HERE/process_check.c"
"$OUT/process_check" "$OUT/process_child" "$OUT/scratch/каталог с пробелом"

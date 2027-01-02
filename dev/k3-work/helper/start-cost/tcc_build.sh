#!/bin/sh
# tcc_build.sh TREE BUILDFILE OUTBIN SRC (helper, 29 December 2026): a development product compiled by TinyCC with -g (the project's compiler; no gcc),
# with the flags that the tree's tools/lmx_dev/target_row.sh gives for the build file. Used by the probes of helper from now on.
set -u
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
cd "$1" || exit 2
. tools/lmx_dev/target_row.sh
lmx_target "$2" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
"$TCC" -B"$TCC_LIBDIR" ${CFLAGS:-} ${XFLAGS:-} -g -o "$3" "$4" ${LIBS:-}

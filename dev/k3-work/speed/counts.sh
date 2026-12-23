#!/bin/sh
# counts.sh (speed, 23 December 2026), in WSL:  sh counts.sh RUN small|kernel
# After measure.sh RUN: the exact calls of every function of one translation (helper's instrument_counts.py). Counts only:
# the product is compared with the plain one of measure.sh. Writes /tmp/k3-speed-RUN/counts.txt.
set -u
RUN=${1:?}
WHAT=${2:?}
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/../helper/sampler/instrument_counts.py" "$W/tool/lmx.c" "$W/tool/cnt.c" || exit 2
"$TCC" -B"$LIB" -pthread -o "$W/tool/cnt" "$W/tool/cnt.c" "$ATOMIC" || exit 2
cp "$W/tool/lmx.c" "$W/tool/cnt.run.c" && cp "$W/tool/lmx.lmx" "$W/tool/cnt.lmx" && cp "$W/tool/lmx.c" "$W/tool/cnt.c" || exit 2
K=$W/tree/lmx-dev/kernel-3
if [ "$WHAT" = small ]; then
    set -- "$W/case/recipe.lm2" "$W/case" "$W/case/program.lm2"
else
    set -- "$K/recipe.lm2" "$K" "$K/tool-program.lm2"
fi
mkdir -p "$W/counted"
CT_OUT="$W/counts.txt" "$W/tool/cnt" "$@" "$W/counted"
echo "counted exit $?"
sha256sum "$W/plain/lmx.c" "$W/counted/lmx.c" | cut -c1-16
head -1 "$W/counts.txt"
sed 1d "$W/counts.txt" | sort -k1,1nr | head -45 | sed -E 's/ l_/ /; s/_[0-9a-f]{16}$//'

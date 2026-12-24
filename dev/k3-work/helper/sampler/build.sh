#!/bin/sh
# build.sh (helper, 22 December 2026): builds the sampler and the -g build of the tool's C with the pinned TinyCC 0.9.27.
#   sh build.sh OUTDIR TOOL_C
# OUTDIR gets libsampler.so and lmx_g (the tool's C of TOOL_C compiled with -g, so that its symbols are there: the shared tool
# is stripped). Nothing is written next to the sources; OUTDIR is a run folder (git-ignored), not build/.
set -e
OUT=$1
TOOL_C=$2
TCC=${TCC:-/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc}
TCC_LIBDIR=${TCC_LIBDIR:-/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0}
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
"$TCC" -B"$TCC_LIBDIR" -shared -DDEPTH="${SAMPLER_DEPTH:-4}" -o "$OUT/libsampler.so" "$HERE/sampler.c"
"$TCC" -B"$TCC_LIBDIR" -pthread -g -o "$OUT/lmx_g" "$TOOL_C" "$ATOMIC"
"$TCC" -B"$TCC_LIBDIR" -g -o "$OUT/selftest" "$HERE/selftest.c"
echo "built: $OUT/libsampler.so $OUT/lmx_g $OUT/selftest"

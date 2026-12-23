#!/bin/sh
# dev/k3-work/mac/lengths/run_lengths.sh (mac-haiku, 23 December 2026, for mac): the eight programs of this folder run ALONE on the
# tool of build/mac/genA (kernel 88cadc805), the way examples' run_examples.sh runs its programs: one line each (VALUE, REFUSED, DIFFERS,
# TCC, ENDED). The tool and its sources are first copied to build/mac-haiku/lengths-tool/, so a later change or removal of build/mac/genA
# does not change the run. The table is TABLE.tsv beside this file.
#   sh dev/k3-work/mac/lengths/run_lengths.sh <work folder, outside the checkout>      (from the root of the checkout)
set -u
ROOT=$(pwd)
W=${1:?work folder}
T=$ROOT/build/mac-haiku/lengths-tool
if [ ! -f "$T/lmx.lmx" ]; then
    rm -rf "$T"
    mkdir -p "$T" && cp "$ROOT/build/mac/genA/3/lmx" "$ROOT/build/mac/genA/3/lmx.lmx" "$T/" && cp -R "$ROOT/build/mac/genA/sources" "$T/sources" || exit 2
fi
LMX_PROGRAMS="$ROOT/dev/k3-work/mac/lengths" LMX_TOOL="$T" sh dev/k3-work/examples/run_examples.sh "$W" \
    len_axes_3x2_from_2x3

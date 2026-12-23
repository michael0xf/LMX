#!/bin/sh
# dev/k3-work/mac/lengths/run_lengths.sh (mac-haiku, 23 December 2026, for mac): the programs of this folder run ALONE on the tool of
# kernel 539cefe6e (build/mac-haiku/tool539/b, built from that commit's seed by dev/k3-work/mac-haiku/examples-batch/run539.sh), the way
# examples' run_examples.sh runs its programs: one line each (VALUE, REFUSED, DIFFERS, TCC, ENDED). It replaces the run on build/mac/genA
# (kernel 88cadc805), which no run begun after 539cefe6e uses. The table is TABLE.tsv beside this file; it names the kernel it is of.
#   sh dev/k3-work/mac/lengths/run_lengths.sh <work folder, outside the checkout>      (from the root of the checkout)
set -u
ROOT=$(pwd)
W=${1:?work folder}
T=$ROOT/build/mac-haiku/tool539/b
test -x "$T/lmx" && test -f "$T/lmx.lmx" && test -d "$T/sources" \
    || { echo "no tool of 539cefe6e at $T: run dev/k3-work/mac-haiku/examples-batch/run539.sh first"; exit 2; }
LMX_PROGRAMS="$ROOT/dev/k3-work/mac/lengths" LMX_TOOL="$T" sh dev/k3-work/examples/run_examples.sh "$W" \
    len_axes_3x2_from_2x3

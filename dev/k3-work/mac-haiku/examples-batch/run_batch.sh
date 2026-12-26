#!/bin/sh
# dev/k3-work/mac-haiku/examples-batch/run_batch.sh (examples batch, 23 December 2026): one driver of programs, with the steps that
# dev/k3-work/examples/run_examples.sh takes for one program: prepare_case.sh, the tool translates, TinyCC builds with the same
# flags and mac_shim.h, and the program runs with the same environment and perl alarm 60. The stdout of the run stays in
# <work>/run.out. The outcome goes to <work>/status and to stdout: PREP, REFUSED <tool exit>, TCC, or RAN <exit of the run>.
#   LMX_TOOL=<the tool folder, absolute> sh run_batch.sh <work folder, absolute> <folder of copies and driver> <driver file> <entry>
# From the root of the checkout. The entry is the driver's unit and its run, as the driver names them (DriverBatch1\run).
set -u
WORK=${1:?work folder}
SRC=${2:?folder of copies and driver}
DRIVER=${3:?driver file name}
ENTRY=${4:?entry}
M=${LMX_TOOL:?LMX_TOOL: the tool folder}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
R=$PWD
# pinned as in rows/run_rows.sh: the preparer of blob 8efba364 and the shim of blob 0b3f6adb
PREP=${LMX_PREPARE_CASE_SH:-$R/dev/k3-work/mac-haiku/tools/lmx_dev_pinned/prepare_case.sh}
SHIM=${LMX_SHIM:-$R/dev/k3-work/mac-haiku/tools/lmx_dev_pinned/mac_shim.h}
done_with() {
    echo "$1" > "$WORK/status"
    echo "$1"
}
rm -rf "$WORK"
mkdir -p "$WORK/product" "$WORK/out" || exit 2
if ! sh "$PREP" "$M/sources" "$WORK/sources" "$SRC/$DRIVER" "$ENTRY" > "$WORK/prep.out" 2>&1; then
    done_with "PREP: $(head -n 1 "$WORK/prep.out")"
    exit 0
fi
( cd "$WORK" && "$M/lmx" "$WORK/sources/recipe.lm2" "$WORK/sources" "$WORK/sources/program.lm2" "$WORK/product" > "$WORK/tool.out" 2> "$WORK/tool.err" )
told=$?
if [ "$told" != 0 ] || [ ! -f "$WORK/product/lmx.c" ]; then
    done_with "REFUSED $told"
    exit 0
fi
if ! "$TCC" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -include "$SHIM" -o "$WORK/product/lmx" "$WORK/product/lmx.c" > "$WORK/cc.out" 2>&1; then
    done_with "TCC"
    exit 0
fi
MODS=$(ls "$M"/sources/kernel/*.lm2 "$M"/sources/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
( cd "$WORK" && LMX_KERNEL_TEST_ROOT="$R" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell LMX_KERNEL_TEST_OUT="$WORK/out" \
    perl -e 'alarm 60; exec @ARGV' "$WORK/product/lmx" > "$WORK/run.out" 2> "$WORK/run.err" )
done_with "RAN $?"

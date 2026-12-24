#!/bin/bash
# case_one.sh BASE TREE I (haiku, 24 December 2026): one case of the interpreted count, as the acceptance driver runs it for one row
# (run_cases.py --part I I+1 with the turn wrapper): one process per case; its folders are its own (BASE/full/runs/rI, cases/cI, tables/table-I.md),
# so cases run side by side without sharing a folder. The kernel label is read from BASE/kernel-id. Exit code of the driver: printed, not returned.
set -u
BASE=$1; TREE=$2; I=$3
FULL=$BASE/full
WRAP=$BASE/wrapper/product/acceptance-run
POP=$BASE/population.tsv
GEN=$BASE/gen
KID=$(cat "$BASE/kernel-id")
NOTE=$(awk -F'\t' -v I="$I" '$1 !~ /^#/ { if (n == I) { print $5; exit } n++ }' "$POP")
PK=""
case "$NOTE" in "packages: "*";"*) PK=${NOTE#packages: }; PK=${PK%%;*} ;; esac
export LMX_CASE_PACKAGES="$PK"
export LMX_PACKAGES="$TREE/lmx-dev/libraries"
R=$FULL/runs/r$I; C=$FULL/cases/c$I
mkdir -p "$R/built" "$C" "$FULL/tables" || exit 2
cd "$TREE" || exit 2
export LMX_KERNEL_TEST_ROOT="$TREE"
export LMX_KERNEL_TEST_MODULES="$(ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')"
export LMX_KERNEL_TEST_OUT="$R/built"
# pop-all (the marker file of setup_kernel.sh): the row whatever its expected exit, the outcome is the interpreter's
ALL=""; [ -e "$BASE/pop-all" ] && ALL="--all"
python3 -B /mnt/c/Nyasha_Planet/LMX/dev/k3-work/mac-haiku/acceptance/run_cases.py "$WRAP" "$R" "$FULL/tables/table-$I.md" --part "$I" "$((I + 1))" --tsv "$POP" --gen-sources "$GEN/sources" --cases "$C" --kernel "$KID" --preparer tools/lmx_dev/prepare_case.sh $ALL > "$R.out" 2>&1
echo "case $I driver exit $?"
exit 0

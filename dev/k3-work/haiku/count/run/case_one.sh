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
# the rows whose note does not name their package, though the wrapper's recipe needs it (mac-opus, 24 December; the count over 203): package-override.tsv
CASE_NAME=$(awk -F'\t' -v I="$I" '$1 !~ /^#/ { if (n == I) { print $1; exit } n++ }' "$POP")
OVR=$(awk -F'\t' -v c="$CASE_NAME" '$1 == c { print $2; exit }' "$(dirname "$0")/package-override.tsv" 2>/dev/null)
[ -z "$PK" ] && [ -n "$OVR" ] && PK="$OVR"
export LMX_CASE_PACKAGES="$PK"
export LMX_PACKAGES="$TREE/lmx-dev/libraries"
# the folder of the C libraries, as the acceptance driver sets it (haiku, 24 December, pass 2): without it the preparer refused every row whose
# package names a library (51 of the 63 not-run rows of pass 1 were this refusal, a fault of this harness, not of the interpreter)
export LMX_LIBRARIES="$TREE/third_party/lmx_c99_compact/vendor"
R=$FULL/runs/r$I; C=$FULL/cases/c$I
mkdir -p "$R/built" "$C" "$FULL/tables" || exit 2
cd "$TREE" || exit 2
export LMX_KERNEL_TEST_ROOT="$TREE"
export LMX_KERNEL_TEST_MODULES="$(ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')"
export LMX_KERNEL_TEST_OUT="$R/built"
# pop-all (the marker file of setup_kernel.sh): the row whatever its expected exit, the outcome is the interpreter's
ALL=""; [ -e "$BASE/pop-all" ] && ALL="--all"
python3 -B /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run/run_cases_count.py "$WRAP" "$R" "$FULL/tables/table-$I.md" --part "$I" "$((I + 1))" --tsv "$POP" --gen-sources "$GEN/sources" --cases "$C" --kernel "$KID" --preparer tools/lmx_dev/prepare_case.sh $ALL --timeout "${COUNT_TIMEOUT:-20}" > "$R.out" 2>&1
echo "case $I driver exit $?"
exit 0

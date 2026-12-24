#!/bin/sh
# helper, 24 December 2026: one run of the acceptance driver for named cases of one copy of the tree.
# Only the case files named in the rows table (column 2) are copied into the copy's tests/, after the copy's earlier
# experiment files are taken away (two files of one module name would clash).
# Usage: sh vm_run.sh <copy name> <tool binary> <out folder name under /tmp/k3-coder-helper-type-rows/> <rows file> <case>...
set -u
NAME="${1:?copy name}"; TOOL="${2:?tool}"; OUTN="${3:?out name}"; ROWS="${4:?rows}"
shift 4
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/type-rows
R=/tmp/k3-helper-type-rows/$NAME
OUT=/tmp/k3-coder-helper-type-rows/$OUTN
T="$R/tree/lmx-dev/kernel-3/tests"
mkdir -p /tmp/k3-coder-helper-type-rows || exit 2
rm -f "$T"/exp_*.lm2 "$T"/type_rows_*.lm2
awk -F '\t' '!/^#/ && NF >= 2 { print $2 }' "$ROWS" | while read -r f; do
    cp "$H/$f" "$T/" || { echo "cannot copy $f" >&2; exit 2; }
done
bash "$R/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$R/tree" "$TOOL" "$OUT" --jobs 2 --table "$ROWS" "$@"
echo "driver exit $?"

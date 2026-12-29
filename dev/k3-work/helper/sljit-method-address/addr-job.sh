#!/bin/sh
# addr-job.sh (helper, 27 December 2026; sonnet's request for opus's task): one room job. A copy of opus's tree /tmp/k3-tree-opus-j226c (the tree is only
# read) in /tmp/k3-coder-addr/tree; sonnet's shares applied in order, `python3 -I SCRIPT COPY` (apply_decimal.py, apply_ctypes.py, apply_address.py); the
# method-address harness written into the copy (mkaddr.py); one acceptance row by the tool /tmp/k3-opus-t226e/lmx, the short way. The emitter is not changed.
set -u
O=/tmp/k3-tree-opus-j226c
TOOL=/tmp/k3-opus-t226e/lmx
W=/tmp/k3-coder-addr
SH=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/sonnet
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/sljit-method-address
rm -rf "$W"
mkdir -p "$W" || exit 2
cp -a "$O" "$W/tree" || { echo "copy failed"; exit 2; }
for s in apply_decimal apply_ctypes apply_address; do
    python3 -I "$SH/$s.py" "$W/tree" > "$W/$s.out" 2>&1 || { echo "$s failed"; tail -n 3 "$W/$s.out"; exit 2; }
    echo "$s: $(tail -n 1 "$W/$s.out" | cut -c1-160)"
done
python3 -B "$D/mkaddr.py" "$D/method-address-body.lm2" "$W/tree" sljit_method_address || { echo "harness not written"; exit 2; }
cd "$W/tree" || exit 2
LMX_CASE_WAY=short timeout 1800 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/out" --jobs 1 --table "$W/tree/dump.tsv" sljit_method_address > "$W/acceptance.log" 2>&1
echo "acceptance rc=$?"
grep -v '^#' "$W/out/results.tsv" 2>/dev/null | cut -c1-240
echo "=== run.out of the case:"
tr -d '\r' < "$W/out/sljit_method_address/run.out" 2>/dev/null | head -n 12 | cut -c1-240
echo "=== tool.err of the case:"
tr -d '\r' < "$W/out/sljit_method_address/tool.err" 2>/dev/null | head -n 12 | cut -c1-240
echo "=== acceptance.log tail:"
tail -n 6 "$W/acceptance.log" | cut -c1-240
echo "=== done"

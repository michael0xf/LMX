#!/bin/sh
# rules6_and_111.sh (helper, 29 December 2026; opus's list after the table of 232: the rows of rules-ch6, then the other 111 cases under guard.so). One room job,
# alone in its place. 1) rules-ch6: the programs are copied into the probe tree's kernel-3/programs (the tests folder is untouched) and the table runs on the release
# tool (tool-gcc), LMX_CASE_WAY=short, each product under guard.so. 2) the 111: the 151 cases of jk232's lists minus the first forty already run; run-guard-batch.sh.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
T=/tmp/k3-helper-bracket-tree
TOOL=/tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx
export LMX_CASE_WAY=short LMX_GUARD=/tmp/k3-helper-guard/guard.so LMX_PRODUCT_VMEM_KIB=8388608
# 1) rules-ch6
cp "$D"/rules-ch6/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/" || { echo "cannot copy rules-ch6 programs"; exit 2; }
OUT1=/tmp/k3-coder-helper-rules6-r1
if [ -e "$OUT1" ]; then echo "rules6: out exists, not run: $OUT1"; else
  CASES1=$(awk -F'\t' '!/^#/ && NF > 0 {print $1}' "$D/rules-ch6/rules-ch6.tsv")
  bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT1" --jobs 1 --table "$D/rules-ch6/rules-ch6.tsv" $CASES1
  echo "== rules6 exit $? ; results $OUT1/results.tsv"
fi
# 2) the other 111 under guard.so
L=/tmp/k3-helper-l232n
mkdir -p "$L" || exit 2
cat "$D"/jk232/cases-*.txt | awk '{print $1}' | grep -v '^$' | sort -u > "$L/all151.txt"
awk '{print $1}' "$L/first40.txt" | grep -v '^$' | sort -u > "$L/first40s.txt"
comm -23 "$L/all151.txt" "$L/first40s.txt" > "$L/rest111.txt"
echo "rest list: $(wc -l < "$L/rest111.txt") cases (all $(wc -l < "$L/all151.txt"), first forty $(wc -l < "$L/first40s.txt"))"
sh "$D/guard/run-guard-batch.sh" "$L/rest111.txt" rest111
echo "== rest111 done"

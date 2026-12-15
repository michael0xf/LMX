#!/bin/bash
# opus, 2026-11-29 (LMX-A4-WIDE-RECOVERY-20261129-02, LMX-A4-WIDE-SOURCES-IN-DEV-20261129-04): a copy of coder's script
# from steps/handoff/coder-20261129/coder-tools-20261129/, changed only in the paths of the removed infrastructure.
# The fixed-point comparisons of the two generations of `bootstrap quick` (W3 and W4 compared the same eight files):
# by the tool's own commands -- `same` is the byte equality of the whole files, `exe-same` the equality of two PE images
# apart from two four-byte linker stamps (the COFF TimeDateStamp at e_lfanew + 8 and the optional header's CheckSum at
# e_lfanew + 88) -- and beside them the raw SHA-256 of every file of both bundles and pe_mask_cmp.py for the images.
# Also the consumed-input manifests of the two generations (the generated inputs each generation read).
# Usage: bash g12_compare.sh STAGE ACC_DIR TOOL
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
S=$1; A=$2; TOOL=$3
ONE=$S/selfhost/g1
TWO=$S/selfhost/g2
O=$A/fixedpoint.log
: > $O
RC=0
cd $S
for f in tool/lmxtool.lm1 tool/lmxtool.c frontend/l2_libc.o runtime/driver.o runtime/driver-observe.o; do
  "$TOOL" 0 entry 0 -- same $ONE/$f $TWO/$f >> $O 2>&1 || RC=1
done
for f in tool/lmxtool-tool.exe frontend/l2trans.exe frontend/l1trans.exe; do
  "$TOOL" 0 entry 0 -- exe-same $ONE/$f $TWO/$f >> $O 2>&1 || RC=1
done
echo "--- raw SHA-256 of both bundles (bundle.sha256 of each generation):" >> $O
for g in g1 g2; do echo "[$g]" >> $O; sed 's#  .*/#  #' $S/selfhost/$g/bundle.sha256 >> $O; done
echo "--- pe_mask_cmp.py of the three images:" >> $O
for f in tool/lmxtool-tool.exe frontend/l2trans.exe frontend/l1trans.exe; do
  echo "$f: $(python -I C:/Nyasha_Planet/LMX/dev/acceptance/pe_mask_cmp.py $ONE/$f $TWO/$f)" >> $O
done
echo "--- consumed inputs of the two generations:" >> $O
for g in g1 g2; do
  if [ -f $S/selfhost/$g/consumed-inputs.sha256 ]; then
    sed 's#  .*/consumed-inputs/#  #' $S/selfhost/$g/consumed-inputs.sha256 | sort -k2 > $A/consumed-$g.txt
    echo "$g: $(wc -l < $A/consumed-$g.txt) files" >> $O
  else
    echo "$g: no consumed-inputs.sha256" >> $O
  fi
done
if [ -f $A/consumed-g1.txt ] && [ -f $A/consumed-g2.txt ]; then
  echo "difference of the two manifests (empty = agree): $(diff $A/consumed-g1.txt $A/consumed-g2.txt | wc -l) lines" >> $O
  diff $A/consumed-g1.txt $A/consumed-g2.txt | head -n 20 >> $O
fi
grep -a -E '^(SAME|EXE-SAME)' $O | awk '{print $1, $2, $NF}' | sed "s#$S/selfhost/##" | cut -c1-150
grep -a -E '^--- |^g[12]: |^difference|PE-MASKED' -A0 $O | cut -c1-160
echo "G12-COMPARE exit $RC (1 = a comparison is not SAME)"
exit $RC

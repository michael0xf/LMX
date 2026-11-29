#!/bin/bash
# Run graph-check rows on the earlier sets that still exist, with the input of today (the fixtures of the immutable
# stage of the wide check): to learn where a row that is red now was green last (the method of Sol for a row without a
# comparable receipt). Every set runs in its own stage; no build is made; the machine lock is not taken.
# Usage: bash g12_graph_bisect.sh LIST.tsv OUT_ROOT FIXTURES_DIR [SET ...]
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
S0=$CF/sol-m14-field-values-01
TY=$CF/sol-typed297-stable01/typed297-g
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
L=$1; O=$2; FX=$3; shift 3
SETS=${@:-w3 typed297 k4 k3n k3n2 k5a}
mkdir -p $O
one() {
  local name=$1 stage=$2 tool=$3 fe=$4 rt=$5 graph=$6
  if [ ! -x "$tool" ] || [ ! -x "$fe" ] || [ ! -e "$rt/driver.o" ] || [ ! -x "$graph" ] || [ ! -d "$stage/src" ]; then
    echo "$name: set incomplete" > $O/$name.out; return
  fi
  python $TMP/rows_set.py $L $O/$name $stage $tool $fe $rt $graph $FX > $O/$name.out 2>&1
  echo "rows exit $? at $(date '+%H:%M:%S')" >> $O/$name.out
}
for s in $SETS; do
  case $s in
    w3)      one w3 $T/w4-accept-20261124/root01/baseline-w3-immutable-stage $S0/codex-w3-s2126i-g2-tool/lmxtool-tool.exe $S0/codex-w3-s2126i-g2-frontend/l2trans.exe $S0/codex-w3-s2126i-g2-runtime $S0/codex-w3-s2126i-g2-graph/graph_trans-prod.exe &
    ;;
    typed297) one typed297 $CF/sol-typed297-stable01 $TY/g2/tool/lmxtool-tool.exe $TY/g2/frontend/l2trans.exe $TY/g2/runtime $CF/sol-typed297-stable01/typed297-g2-graph/graph_trans-prod.exe &
    ;;
    k4)      one k4 $CF/coder-k4-build-01 $TY/g2/tool/lmxtool-tool.exe $TY/g2/frontend/l2trans.exe $CF/coder-k4-build-01/coder-k4-rt01 $CF/coder-k4-build-01/coder-k4-graph01/graph_trans-prod.exe &
    ;;
    k3n)     one k3n $CF/coder-k3n-build-01 $CF/coder-k3n-build-01/coder-k3n-r2-tool01/lmxtool-tool.exe $CF/coder-k3n-build-01/coder-k3n-r2-feh01/l2trans.exe $CF/coder-k3n-build-01/coder-k3n-r2-rt02 $CF/coder-k3n-build-01/coder-k3n-r2-graph02/graph_trans-prod.exe &
    ;;
    k3n2)    one k3n2 $CF/coder-k3n2-build-01 $CF/coder-k3n2-build-01/coder-k3n2-r2-tool01/lmxtool-tool.exe $CF/coder-k3n2-build-01/coder-k3n2-r2-feh01/l2trans.exe $CF/coder-k3n2-build-01/coder-k3n2-r2-rt02 $CF/coder-k3n2-build-01/coder-k3n2-r2-graph02/graph_trans-prod.exe &
    ;;
    k5a)     one k5a $CF/coder-k5-build-01 $CF/coder-k5-build-01/coder-k5-tool01/lmxtool-tool.exe $CF/coder-k5-build-01/coder-k5-feh01/l2trans.exe $CF/coder-k5-build-01/coder-k5-rt02 $CF/coder-k5-build-01/coder-k5-graph02/graph_trans-prod.exe &
    ;;
    *) echo "unknown set $s" ;;
  esac
done
wait
for s in $SETS; do echo "$s: $(tail -n 2 $O/$s.out 2>/dev/null | tr '\n' ' ' | cut -c1-120)"; done

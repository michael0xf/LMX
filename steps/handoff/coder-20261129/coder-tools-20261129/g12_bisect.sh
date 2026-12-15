#!/bin/bash
# Run a small suite list on every earlier set that still exists, to find where a row turned red (the method of Sol: a row
# without a comparable receipt is checked in an addressed way on an accepted compatible set with the same input).
# Usage: bash g12_bisect.sh LIST.tsv OUT_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
S0=$CF/sol-m14-field-values-01
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
L=$1; O=$2
mkdir -p $O
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "bisect lock taken $(date '+%H:%M:%S')" > $O/bisect.out
run() {
  local name=$1 stage=$2 tool=$3 fe=$4 rt=$5
  if [ ! -x "$tool" ] || [ ! -x "$fe" ] || [ ! -e "$rt/driver.o" ] || [ ! -d "$stage/src" ] || [ ! -d "$stage/tests" ]; then
    echo "$name: set incomplete" >> $O/bisect.out; return
  fi
  mkdir -p $O/$name
  ( cd $stage && "$tool" 0 entry 0 -- suite $L $R $stage $B $fe $rt/driver.o $O/$name $rt/driver-observe.o > $O/$name/suite.log 2>&1 )
  echo "$name ($(date '+%H:%M:%S')): $(grep -a -E '^SUITE' $O/$name/suite.log | head -n 1 | cut -c1-60) | $(grep -a -E '^FAIL ' $O/$name/suite.log | grep -v '\[exit\]' | sed 's/^FAIL //' | awk '{print $1, $2, $3}' | tr '\n' ';')" >> $O/bisect.out
}
run w3       $T/w4-accept-20261124/root01/baseline-w3-immutable-stage $S0/codex-w3-s2126i-g2-tool/lmxtool-tool.exe $S0/codex-w3-s2126i-g2-frontend/l2trans.exe $S0/codex-w3-s2126i-g2-runtime
run w4       $S0 $S0/codex-w4-s2126j-g2-tool/lmxtool-tool.exe $S0/codex-w4-s2126j-g2-frontend/l2trans.exe $S0/codex-w4-s2126j-g2-runtime
run typed297 $CF/sol-typed297-stable01 $CF/sol-typed297-stable01/typed297-g/g2/tool/lmxtool-tool.exe $CF/sol-typed297-stable01/typed297-g/g2/frontend/l2trans.exe $CF/sol-typed297-stable01/typed297-g/g2/runtime
run k4       $CF/coder-k4-build-01 $CF/sol-typed297-stable01/typed297-g/g2/tool/lmxtool-tool.exe $CF/sol-typed297-stable01/typed297-g/g2/frontend/l2trans.exe $CF/coder-k4-build-01/coder-k4-rt01
run k3n      $CF/coder-k3n-build-01 $CF/coder-k3n-build-01/coder-k3n-r2-tool01/lmxtool-tool.exe $CF/coder-k3n-build-01/coder-k3n-r2-feh01/l2trans.exe $CF/coder-k3n-build-01/coder-k3n-r2-rt02
run k3n2     $CF/coder-k3n2-build-01 $CF/coder-k3n2-build-01/coder-k3n2-r2-tool01/lmxtool-tool.exe $CF/coder-k3n2-build-01/coder-k3n2-r2-feh01/l2trans.exe $CF/coder-k3n2-build-01/coder-k3n2-r2-rt02
run k5a      $CF/coder-k5-build-01 $CF/coder-k5-build-01/coder-k5-tool01/lmxtool-tool.exe $CF/coder-k5-build-01/coder-k5-feh01/l2trans.exe $CF/coder-k5-build-01/coder-k5-rt02
run sf12     $CF/coder-sf12-build-01 $CF/coder-sf12-build-01/coder-sf12-tool01/lmxtool-tool.exe $CF/coder-sf12-build-01/coder-sf12-feh01/l2trans.exe $CF/coder-sf12-build-01/coder-sf12-rt02
rmdir $T/machine.lock.d
echo "bisect done $(date '+%H:%M:%S')" >> $O/bisect.out
cat $O/bisect.out

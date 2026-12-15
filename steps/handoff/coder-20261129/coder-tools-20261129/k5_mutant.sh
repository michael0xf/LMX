#!/bin/bash
# Build the runtime of a K5a mutant (in its own stage, from its own copy of the sources) and run the K5a kernel
# self-test arena_hot_subsequence on it. The repository's working tree is not written. The machine lock is taken for
# the build only.
#   bash k5_mutant.sh J|O|D|A|R|F
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
M=$1; L=$(echo $M | tr 'A-Z' 'a-z')
R2=$TMP/k5-mutant-$M/repo
S2=$CF/coder-k5-mutant-$L
CAND=$CF/coder-k5-build-01
A=$TMP/k5-accept01/mutant-$L
FE=$CAND/coder-k5-feh01/l2trans.exe
TOOL=$CAND/coder-k5-tool01/lmxtool-tool.exe
RT=$S2/coder-k5-mutant-$L-rt01
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
B=$CF/cold-candidate48/full48/g2/frontend
if [ ! -d "$R2/selfbuild/src" ] || [ ! -d "$S2/src" ]; then echo "prepare the mutant first"; exit 5; fi
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "mutant $M: lock taken at $(date '+%H:%M:%S')"
mkdir -p $A
cd $S2 || exit 2
$PS -Tool $TOOL -Dir $S2 -Log $A/build-rt.log -Out $A/build-rt.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-runtime $R2 $S2 $B $FE coder-k5-mutant-$L-rt01"
RC=$?
echo "build-runtime exit $RC | $(tail -n 1 $A/build-rt.guard)"
rmdir $T/machine.lock.d
if [ $RC = 0 ]; then
  echo "mutant runtime: driver.o $(sha256sum $RT/driver.o | cut -c1-16)"
  printf 'machine\tdyn/arena_hot_subsequence.lm2\t7\tnf\tahs_check\n' > $S2/tests/k5-mutant.tsv
  rm -rf $A/selftest
  $TOOL 0 entry 0 -- suite $S2/tests/k5-mutant.tsv C:/Nyasha_Planet/LMX $S2 $B $FE $RT/driver.o $A/selftest $RT/driver-observe.o > $A/suite.log 2>&1
  echo "suite exit $?"
  grep -E '^(SUITE|PASS|FAIL) ' $A/suite.log | cut -c1-200
  for v in native forced; do for r in root0 root1; do f=$A/selftest/arena_hot_subsequence-$v/run-$r.log; [ -s "$f" ] && echo "--- $v $r: $(grep -v '^\. ' $f | tr '\n' '|' | cut -c1-300)"; done; done
fi
echo "mutant $M: done at $(date '+%H:%M:%S')"

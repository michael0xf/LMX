#!/bin/bash
# Build the runtime of a K3n part 2 mutant (in its own stage, from its own copy of the sources), run the kernel
# self-test graph_structure_result on it and the rows of the tail and of part 1. The repository's working tree is not
# written. The machine lock is taken for the build only.
#   bash k3n2_mutant.sh N1|N2|N3|C|S|T|P
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
M=$1; L=$(echo $M | tr 'A-Z' 'a-z')
R2=$TMP/k3n2-mutant-$M/repo
S2=$CF/coder-k3n2-mutant-$L
CAND=$CF/coder-k3n2-build-01
A=$TMP/k3n2-accept01/mutant-$L
FE=$CAND/coder-k3n2-feh01/l2trans.exe
TOOL=$CAND/coder-k3n2-tool01/lmxtool-tool.exe
RT=$S2/coder-k3n2-mutant-$L-rt01
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
B=$CF/cold-candidate48/full48/g2/frontend
if [ ! -d "$R2/selfbuild/src" ] || [ ! -d "$S2/src" ]; then echo "prepare the mutant first"; exit 5; fi
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "mutant $M: lock taken at $(date '+%H:%M:%S')"
mkdir -p $A
cd $S2 || exit 2
$PS -Tool $TOOL -Dir $S2 -Log $A/build-rt.log -Out $A/build-rt.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-runtime $R2 $S2 $B $FE coder-k3n2-mutant-$L-rt01"
RC=$?
echo "build-runtime exit $RC | $(tail -n 1 $A/build-rt.guard)"
rmdir $T/machine.lock.d
if [ $RC = 0 ]; then
  echo "mutant runtime: driver.o $(sha256sum $RT/driver.o | cut -c1-16) (candidate 6b4cf8a4)"
  printf 'machine\tdyn/graph_structure_result.lm2\t7\tnf\tgsr_check\n' > $S2/tests/k3n2-mutant.tsv
  rm -rf $A/selftest
  $TOOL 0 entry 0 -- suite $S2/tests/k3n2-mutant.tsv C:/Nyasha_Planet/LMX $S2 $B $FE $RT/driver.o $A/selftest $RT/driver-observe.o > $A/suite.log 2>&1
  echo "suite exit $?"
  grep -E '^(SUITE|PASS|FAIL) ' $A/suite.log | cut -c1-200
  for v in native forced; do for r in root0 root1; do f=$A/selftest/graph_structure_result-$v/run-$r.log; [ -s "$f" ] && echo "--- $v $r: $(grep -v '^\. ' $f | tr '\n' '|' | cut -c1-300)"; done; done
  python $TMP/k3n2_mutant.py rows $M
fi
echo "mutant $M: done at $(date '+%H:%M:%S')"

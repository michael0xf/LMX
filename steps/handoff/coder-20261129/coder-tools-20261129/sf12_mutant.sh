#!/bin/bash
# Build the runtime of mutants of the two small fixes (each in its own stage, from its own copy of the sources), one
# after another under the machine lock; the rows of every mutant start in the background right after its build. The
# repository's working tree is not written. The rows run on the mutant's runtime with the candidate's frontend and
# graph producer: the interpreter mode keeps the candidate's kernel, the native and forced modes run the mutant.
#   bash sf12_mutant.sh LIST_B.tsv LIST_P.tsv
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
LB=$1; LP=$2
CAND=$CF/coder-sf12-build-01
FE=$CAND/coder-sf12-feh01/l2trans.exe
TOOL=$CAND/coder-sf12-tool01/lmxtool-tool.exe
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
B=$CF/cold-candidate48/full48/g2/frontend
for M in B1 B2 B3 B4 P1 P2; do
  L=$(echo $M | tr 'A-Z' 'a-z')
  R2=$TMP/sf12-mutant-$M/repo
  S2=$CF/coder-sf12-mutant-$L
  RT=$S2/coder-sf12-mutant-$L-rt01
  A=$TMP/sf12-accept01/mutant-$L
  if [ ! -d "$R2/selfbuild/src" ] || [ ! -d "$S2/src" ]; then echo "mutant $M is not prepared"; continue; fi
  if [ -e "$A" ]; then echo "mutant $M: the output folder exists"; continue; fi
  mkdir -p $A
  while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
  echo "mutant $M: lock taken at $(date '+%H:%M:%S')"
  cd $S2 || exit 2
  $PS -Tool $TOOL -Dir $S2 -Log $A/build-rt.log -Out $A/build-rt.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-runtime $R2 $S2 $B $FE coder-sf12-mutant-$L-rt01"
  RC=$?
  echo "build-runtime exit $RC | $(tail -n 1 $A/build-rt.guard)"
  rmdir $T/machine.lock.d
  cd C:/Nyasha_Planet/LMX
  if [ $RC = 0 ]; then
    echo "mutant $M runtime: driver.o $(sha256sum $RT/driver.o | cut -c1-16) (candidate fe093e74)"
    case $M in
      P*) LIST=$LP ;;
      *) LIST=$LB ;;
    esac
    ( python $TMP/rows_set.py $LIST $A/rows $S2 $TOOL $FE $RT $CAND/coder-sf12-graph02/graph_trans-prod.exe $CAND/tests/graph > $A/rows.out 2>&1; echo "rows exit $? at $(date '+%H:%M:%S')" >> $A/rows.out ) &
  fi
  echo "mutant $M: built at $(date '+%H:%M:%S')"
done
wait
for L in b1 b2 b3 b4 p1 p2; do echo "mutant $L rows: $(tail -n 2 $TMP/sf12-accept01/mutant-$L/rows.out 2>/dev/null | tr '\n' ' ' | cut -c1-200)"; done
echo "all mutants: done at $(date '+%H:%M:%S')"

#!/bin/bash
# Second half of the mutants of the two small fixes: build each mutant's graph producer (the interpreter of the
# graph-check `interp` mode is the kernel linked into that producer from the mutant's driver.o) and run its rows with
# the mutant's runtime AND graph producer, so all three modes run the mutant. The repository's working tree is not
# written. The machine lock is taken for the builds only.
#   bash sf12_mutant_graph.sh LIST_B.tsv LIST_P.tsv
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
  if [ -e "$A/rows-g" ]; then echo "mutant $M: rows-g exists"; continue; fi
  while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
  echo "mutant $M graph: lock taken at $(date '+%H:%M:%S')"
  cd $S2 || exit 2
  $PS -Tool $TOOL -Dir $S2 -Log $A/build-graph.log -Out $A/build-graph.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-graph $R2 $S2 $B $FE $RT coder-sf12-mutant-$L-graph01"
  RC=$?
  echo "build-graph exit $RC | $(tail -n 1 $A/build-graph.guard)"
  rmdir $T/machine.lock.d
  cd C:/Nyasha_Planet/LMX
  if [ $RC = 0 ]; then
    G=$S2/coder-sf12-mutant-$L-graph01/graph_trans-prod.exe
    echo "mutant $M graph: graph_trans-prod.exe $(sha256sum $G | cut -c1-16) (candidate b332da11)"
    case $M in
      P*) LIST=$LP ;;
      *) LIST=$LB ;;
    esac
    ( python $TMP/rows_set.py $LIST $A/rows-g $S2 $TOOL $FE $RT $G $CAND/tests/graph > $A/rows-g.out 2>&1; echo "rows exit $? at $(date '+%H:%M:%S')" >> $A/rows-g.out ) &
  fi
  echo "mutant $M graph: built at $(date '+%H:%M:%S')"
done
wait
for L in b1 b2 b3 b4 p1 p2; do echo "mutant $L rows-g: $(tail -n 2 $TMP/sf12-accept01/mutant-$L/rows-g.out 2>/dev/null | tr '\n' ' ' | cut -c1-200)"; done
echo "all mutant graph producers: done at $(date '+%H:%M:%S')"

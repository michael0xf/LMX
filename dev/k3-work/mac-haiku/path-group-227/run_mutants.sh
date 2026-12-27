#!/bin/sh
# run_mutants.sh (mac-haiku, 27 December 2026): kernel_status.probe on the 32 catalogue variants whose closures reach a changed group, for the
# edited library (the reference) and for two mutants of it: the declaration of RxPatternOwner.engine deleted (support.lmx:118), and that of
# RxCursorOwner.state deleted (support.lmx:144). If a mutant changes no answer, these probes do not read the declaration, and the equal
# answers before and after say nothing about the edit. Rows: build/mac-haiku/sens/<snapshot>.tsv. Run from the repository root:
#   sh dev/k3-work/mac-haiku/path-group-227/run_mutants.sh
set -u
S=/private/tmp/claude-501/s/431164140249/scratchpad/path-group-227
N=$S/reach-names.tsv
mkdir -p build/mac-haiku/sens
for snap in after mut-owner mut-cursor; do
  python3 -B dev/k3-work/mac-haiku/path-group-227/subset_probe.py "$S/$snap/docs/spec/patterns/LMX_Fn_Receivers" build/mac-haiku/tool225/lmx build/mac-haiku/lm3-runner "$N" > build/mac-haiku/sens/$snap.tsv 2> build/mac-haiku/sens/$snap.log
  echo "$snap exit $?"
done
echo "all done"

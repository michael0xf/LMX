#!/bin/sh
# run_targeted.sh (mac-haiku, 27 December 2026): the targeted programs of targeted_probe.py on six snapshots of the library, on the tool of 225
# and the LM3 runner built on it: base (the group form), after2 (the single forms of the three declarations, the four profile blocks and
# FxRetryPostJob), and four mutants of after2, each with one declaration removed, as the control that shows whether a program reads the
# declaration at all: mut-owner (RxPatternOwner.engine), mut-cursor (RxCursorOwner.state), mut-array (FxArrayIndexDefaults.hasReduction),
# mut-retry (FxRetryPostJob.delay). Rows: build/mac-haiku/targeted/<snapshot>.tsv. Run from the root:
#   sh dev/k3-work/mac-haiku/path-group-227/run_targeted.sh
set -u
S=/private/tmp/claude-501/s/431164140249/scratchpad/path-group-227
mkdir -p build/mac-haiku/targeted
for snap in base after2 mut-owner mut-cursor mut-array mut-retry; do
  python3 -B dev/k3-work/mac-haiku/path-group-227/targeted_probe.py "$S/$snap/docs/spec/patterns/LMX_Fn_Receivers" build/mac-haiku/tool225/lmx build/mac-haiku/lm3-runner build/mac-haiku/targeted/work > build/mac-haiku/targeted/$snap.tsv 2> build/mac-haiku/targeted/$snap.log
  echo "$snap exit $?"
done
echo "all done"

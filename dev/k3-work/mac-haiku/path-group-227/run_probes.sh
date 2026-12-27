#!/bin/sh
# run_probes.sh (mac-haiku, 27 December 2026): the translator's answer for each catalogue variant of the library, on the base (origin/main
# 5f32f2156) and on the edited snapshot (the three places of mac-opus's change), one after another, as one window job. The snapshots are the
# session's scratch copies (git archive of origin/main, and that copy with the three edits and the assembled file regenerated). The rows of each
# run go to build/mac-haiku/pg-base225/rows.tsv and build/mac-haiku/pg-after225/rows.tsv; the logs beside them.
# Run from the repository root:  sh dev/k3-work/mac-haiku/path-group-227/run_probes.sh
set -u
S=/private/tmp/claude-501/s/431164140249/scratchpad/path-group-227
python3 -B dev/k3-work/mac-haiku/path-group-227/probe_translate.py "$S/base/docs/spec/patterns/LMX_Fn_Receivers" build/mac-haiku/tool225/lmx build/mac-haiku/pg-base225 > build/mac-haiku/pg-base225.log 2>&1
echo "base exit $?"
python3 -B dev/k3-work/mac-haiku/path-group-227/probe_translate.py "$S/after/docs/spec/patterns/LMX_Fn_Receivers" build/mac-haiku/tool225/lmx build/mac-haiku/pg-after225 > build/mac-haiku/pg-after225.log 2>&1
echo "after exit $?"
echo "all done"

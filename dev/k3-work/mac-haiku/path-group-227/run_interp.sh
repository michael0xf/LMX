#!/bin/sh
# run_interp.sh (mac-haiku, 27 December 2026): the interpreter's answers of the catalogue, base and edited snapshot, with the LM3 runner built
# on the plain 225 tool (build/mac-haiku/lm3-runner), one after another, as one window job. Rows: build/mac-haiku/pi-base225/rows-interp.tsv
# and build/mac-haiku/pi-after225/rows-interp.tsv.
# Run from the repository root:  sh dev/k3-work/mac-haiku/path-group-227/run_interp.sh
set -u
S=/private/tmp/claude-501/s/431164140249/scratchpad/path-group-227
python3 -B dev/k3-work/mac-haiku/path-group-227/probe_interp.py "$S/base/docs/spec/patterns/LMX_Fn_Receivers" build/mac-haiku/lm3-runner build/mac-haiku/pi-base225 > build/mac-haiku/pi-base225.log 2>&1
echo "base exit $?"
python3 -B dev/k3-work/mac-haiku/path-group-227/probe_interp.py "$S/after/docs/spec/patterns/LMX_Fn_Receivers" build/mac-haiku/lm3-runner build/mac-haiku/pi-after225 > build/mac-haiku/pi-after225.log 2>&1
echo "after exit $?"
echo "all done"

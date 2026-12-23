#!/bin/sh
# dev/k3-work/mac-haiku/forms/rerun.sh (mac-haiku, 23 December 2026): the forms of this folder that were refused or had no log,
# rerun after the restart. Each form runs from a folder of its own (LMX_PROGRAMS), so no other program of a folder joins its case.
# The output lines and the exit code of each form go to build/mac-haiku/forms/runs/<name>.txt. This script edits no source.
#   sh dev/k3-work/mac-haiku/forms/rerun.sh      (from anywhere; inside window.py)
set -u
R=$(cd "$(dirname "$0")/../../../.." && pwd) || exit 2
cd "$R" || exit 2
OUT=$R/build/mac-haiku/forms/work
LOGS=$R/build/mac-haiku/forms/runs
export LMX_TOOL=/private/tmp/claude-501/s/301900303157/scratchpad/gen22/2
mkdir -p "$OUT" "$LOGS" || exit 2
for spec in form_group_two_arguments:programs-B form_context_sample:programs-C formreturnxplus4:programs-A-rerun/formreturnxplus4 formyarrayextent:programs-A-rerun/formyarrayextent formassigninsum:programs-A-rerun/formassigninsum; do
    name=${spec%%:*}
    folder=${spec#*:}
    LMX_PROGRAMS=$R/build/mac-haiku/forms/$folder sh dev/k3-work/examples/run_examples.sh "$OUT" "$name" > "$LOGS/$name.txt" 2>&1
    rc=$?
    echo "exit $rc" >> "$LOGS/$name.txt"
done
echo "done"

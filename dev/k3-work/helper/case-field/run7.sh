#!/bin/sh
# run7.sh (helper, 26 December 2026): the seven table rows whose closure is changed by the field rule, run by the acceptance itself: its
# preparation program is built from the patched case.lm2 (the scratch checkout /tmp/casefix, whose tools/lm3/case holds it), the tool is the
# corrected list tool's generation 3. Expected: every row PASS (a program that declares the name needs no neighbour's file). WSL only,
# through the room (room_wsl_q.sh).
set -u
CHK=/tmp/casefix
TOOL=/tmp/k3-coder-fast-listR/generations/b/3/lmx
OUT=/tmp/k3-coder-run7
if ! grep -q 'a FIELD this file declares' "$CHK/tools/lm3/case/case.lm2"; then echo "the scratch checkout does not hold the field rule" >&2; exit 2; fi
rm -rf "$OUT"
bash "$CHK/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$CHK" "$TOOL" "$OUT" --jobs 3 \
    group_pointer group_occurrence group_occurrence_written typed_head_group root_bare_pointer group_pointer_takes_array group_pointer_sljit
echo "run7 exit $?"
echo "=== done"

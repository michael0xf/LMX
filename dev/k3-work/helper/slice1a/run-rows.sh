#!/bin/sh
# run-rows.sh MODE [CASE …] (helper, 29 December 2026; coder's rows of slice 1a, opus: «собери свою копию дерева»).
# The 34 rows of rows.tsv, run by the acceptance harness in the helper's own copy of the tree: /tmp/k3-helper-s1a-tree holds the kernel-3 folder and
# tools/lmx_dev of /tmp/k3-tree-opus-jk232, the programs in lmx-dev/kernel-3/tests/s1a/ (names S1a* where a name collided with a test file, see
# the note of 29 December), and the table s1a-acceptance.tsv (rows.tsv with the file column under s1a/).
# MODE quarantine: the quarantined tool of jk232 generation b/3 with LMX_QUARANTINE=1; MODE plain: the plain tool. One case at a time (--jobs 1).
# With CASE arguments, only those rows run (a smoke test). The harness takes its output folder under /tmp/k3-coder-* only.
set -u
MODE=${1:-quarantine}
shift
case "$MODE" in quarantine|plain) ;; *) echo "MODE is quarantine or plain" >&2; exit 2 ;; esac
R=/tmp/k3-helper-s1a-tree
if [ "$MODE" = quarantine ]; then
  TOOLDIR=/tmp/k3-helper-jk232-check/q/run
  export LMX_QUARANTINE=1
else
  TOOLDIR=/tmp/k3-helper-jk232-check/plain/run
  unset LMX_QUARANTINE
fi
export LMX_LIBRARIES=/tmp/k3-tree-opus-jk232/third_party/lmx_c99_compact/vendor
[ -x "$TOOLDIR/tool" ] && [ -f "$TOOLDIR/tool.lmx" ] || { echo "no tool in $TOOLDIR" >&2; exit 2; }
[ -f "$R/s1a-acceptance.tsv" ] || { echo "no table $R/s1a-acceptance.tsv" >&2; exit 2; }
out=/tmp/k3-coder-helper-s1a-$MODE-$(date +%H%M%S)
[ -e "$out" ] && { echo "out exists: $out" >&2; exit 2; }
if [ $# -gt 0 ]; then
  cases="$*"
else
  cases=$(awk -F'\t' '!/^#/ && NF > 1 {print $1}' "$R/s1a-acceptance.tsv")
fi
# shellcheck disable=SC2086
bash "$R/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$R" "$TOOLDIR/tool" "$out" --jobs 1 --table "$R/s1a-acceptance.tsv" $cases
code=$?
echo "== slice 1a rows ($MODE): harness exit $code, out $out"
exit $code

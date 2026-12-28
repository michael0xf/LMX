# 40 rows in portions of 15, one child of the list road killed in the middle; verdicts against the old way
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-tree-opus-j228b; TOOL=/tmp/k3-coder-fast-j228b/generations/b/3/lmx
A=/tmp/k3-coder-speed-lr-kill-a; B=/tmp/k3-coder-speed-lr-kill-b; rm -rf "${A:?}" "${B:?}"
rows=$(grep -v '^#' $T/tools/lmx_dev/acceptance_cases.tsv | grep . | head -40 | cut -f1 | tr '\n' ' ')
bash $R/tools/lmx_dev/acceptance_by_tool_wsl.sh $T $TOOL $A --jobs 8 --table $T/tools/lmx_dev/acceptance_cases.tsv $rows > /tmp/k3-speed-lr-kill.a.log 2>&1; echo "a exit $?"
( LMX_LIST_PORTION=15 bash $R/tools/lmx_dev/acceptance_by_tool_wsl.sh $T $TOOL $B --jobs 8 --list --table $T/tools/lmx_dev/acceptance_cases.tsv $rows > /tmp/k3-speed-lr-kill.b.log 2>&1; echo "b exit $?" ) &
# the children have the parent's command line; a child is one whose parent has it too
i=0; victim=; while [ -z "$victim" ] && [ $i -lt 600 ]; do sleep 0.5; i=$((i+1))
  for p in $(pgrep -f "^$TOOL $B/portion"); do pp=$(ps -o ppid= -p $p | tr -d ' '); ps -o args= -p $pp | grep -q "^$TOOL $B/portion" && { victim=$p; break; }; done; done
sleep 3; kill -9 $victim && echo "killed child $victim"; wait
grep -E "list road" /tmp/k3-speed-lr-kill.b.log | cut -c1-200; grep -E "^=== [0-9]" /tmp/k3-speed-lr-kill.?.log | cut -c1-220
echo "verdict lines that differ: $(diff <(grep -v '^#' $A/results.tsv) <(grep -v '^#' $B/results.tsv) | grep -c '^[<>]')"; echo "rows: $(grep -vc '^#' $A/results.tsv) and $(grep -vc '^#' $B/results.tsv)"

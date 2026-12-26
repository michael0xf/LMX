#!/bin/sh
# run50.sh (helper, 26 December 2026): the first fifty rows of the acceptance table (first50.tsv, as origin main has them) run by the
# acceptance's one-by-one road, then by its list road (LMX_CASE_START=list), with the same tool (listN, generation 3) and 3 places.
# The results of the two are compared row by row in compare50.sh. WSL only, through the room (room_wsl_q.sh). Correctness only: no time is
# measured here (the whole table of opus runs beside it).
set -u
TREE=/tmp/listmain2
TOOL=/tmp/k3-coder-fast-listN/generations/b/3/lmx
TABLE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/acceptance-list/first50.tsv
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/acceptance-list/acceptance_by_tool_wsl.sh "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" || exit 2
rm -rf /tmp/k3-coder-lm3acc50-single /tmp/k3-coder-lm3acc50-list
echo "=== single road, 50 rows"
bash "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" "$TOOL" /tmp/k3-coder-lm3acc50-single --jobs 3 --table "$TABLE"
echo "single exit $?"
echo "=== list road, 50 rows"
LMX_CASE_START=list bash "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" "$TOOL" /tmp/k3-coder-lm3acc50-list --jobs 3 --table "$TABLE"
echo "list exit $?"
echo "=== done"

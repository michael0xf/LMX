#!/bin/sh
# test_list_acceptance.sh (helper, 26 December 2026): the list road of the acceptance against its one-by-one road on five cases: two plain
# (names, base), two refused (test_expression, refused_two_values) and one with packages (sqlite_two_threads). The tool is the fixed point of
# the check of main + the list-road patch (listN, generation 3). The acceptance script is the generated one (make_acceptance_list.py),
# copied into the scratch checkout first. WSL only, through the room (room_wsl_q.sh).
set -u
TREE=/tmp/listmain2
TOOL=/tmp/k3-coder-fast-listN/generations/b/3/lmx
CASES="names base test_expression refused_two_values sqlite_two_threads"
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/acceptance-list/acceptance_by_tool_wsl.sh "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" || exit 2
rm -rf /tmp/k3-coder-lm3acc-single-test /tmp/k3-coder-lm3acc-list-test
echo "=== single road"
bash "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" "$TOOL" /tmp/k3-coder-lm3acc-single-test --jobs 3 $CASES
echo "single exit $?"
echo "=== list road"
LMX_CASE_START=list bash "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" "$TOOL" /tmp/k3-coder-lm3acc-list-test --jobs 3 $CASES
echo "list exit $?"
echo "=== done"

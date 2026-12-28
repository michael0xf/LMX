# the whole table by the check build (every answer of a table walked anew): the outputs that say one differs
O=/tmp/k3-coder-speed-dckacc; T=/tmp/k3-speed-dck-tree; rm -rf "${O:?}" $O.log
bash $T/tools/lmx_dev/room_wsl.sh --whole bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-speed-dck/generations/b/3/lmx $O --jobs 8 --list --table $T/tools/lmx_dev/acceptance_cases.tsv > $O.log 2>&1
echo "table exit $?"; grep -E "^=== [0-9]|list road: [0-9]" $O.log | cut -c1-200
echo "outputs that say a kept answer differs: $(grep -l 'kept answer differs' $O/*/tool.out $O/*/run.out $O/*/second/tool.out 2>/dev/null | wc -l)"
awk -F'\t' '$2!="PASS"' $O/results.tsv 2>/dev/null | head -12 | cut -c1-160

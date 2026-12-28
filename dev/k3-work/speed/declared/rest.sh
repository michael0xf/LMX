# the rows of the check build's table that were not done before it was stopped
O=/tmp/k3-coder-speed-dckrest; T=/tmp/k3-speed-dck-tree; D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/declared; rm -rf "${O:?}" $O.log
rows=$(grep -v '^#' $T/tools/lmx_dev/acceptance_cases.tsv | grep . | cut -f1 | grep -vxF -f <(cut -f1 $D/done-rows.tsv) | tr '\n' ' '); echo "rows: $(echo $rows | wc -w)"
bash $T/tools/lmx_dev/room_wsl.sh --whole bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-speed-dck/generations/b/3/lmx $O --jobs 8 --list --table $T/tools/lmx_dev/acceptance_cases.tsv $rows > $O.log 2>&1
echo "table exit $?"; grep -E "^=== [0-9]|list road: [0-9]" $O.log | cut -c1-200
echo "outputs that say a kept answer differs: $(grep -l 'kept answer differs' $O/*/tool.out $O/*/run.out 2>/dev/null | tr '\n' ' ')"
awk -F'\t' '$2!="PASS"' $O/results.tsv 2>/dev/null | cut -c1-200

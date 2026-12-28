# every row of the table that makes a Thread or passes a letter or a Message, by the mended tool
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-cp-tree; O=/tmp/k3-coder-speed-cprows; rm -rf "${O:?}"; table=$T/tools/lmx_dev/acceptance_cases.tsv
cd $T/lmx-dev/kernel-3; files=$(grep -lE 'sys\.thread|sys\.endturn|Message|letter|sys\.send|mail' tests/*.lm2 programs/*.lm2 2>/dev/null | sed 's#.*/##' | sort -u)
rows=$(grep -v '^#' $table | awk -F'\t' -v list="$files" 'BEGIN{n=split(list,f,"\n"); for(i=1;i<=n;i++) has[f[i]]=1} {b=$2; sub(/.*\//,"",b); if (has[b]) print $1}' | tr '\n' ' '); echo "rows: $(echo $rows | wc -w)"
LMX_KEEP=0 bash $T/tools/lmx_dev/room_wsl.sh bash $R/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-speed-cp/generations/b/3/lmx $O --jobs 6 --list --table $table $rows > $O.log 2>&1; echo "exit $?"
grep -E "^=== [0-9]|list road: [0-9]|start whole" $O.log | cut -c1-200; awk -F'\t' '$2!="PASS"' $O/results.tsv | head -8 | cut -c1-160; rm -rf $O

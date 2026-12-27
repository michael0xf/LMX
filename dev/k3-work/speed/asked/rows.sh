# the rows of failures and of the interpreter by the new tool
T=/tmp/k3-speed-ask-tree; G=/tmp/k3-coder-fast-speed-ask/generations/b/3; O=/tmp/k3-coder-speed-askacc; rm -rf $O $O.log
C=$(awk -F'\t' '$1 ~ /untaken|throw|fault|catch|handler|interp|letter|fromlmx|from_lmx/ {print $1}' $T/tools/lmx_dev/acceptance_cases.tsv | head -90)
echo "cases $(echo $C | wc -w)"; bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T $G/lmx $O --jobs 3 $C > $O.log 2>&1; echo "exit $?"
grep -E "^=== [0-9]" $O.log; awk -F'\t' '$2!="PASS"' $O/results.tsv 2>/dev/null | head -8 | cut -c1-150
rm -rf $O $O.log

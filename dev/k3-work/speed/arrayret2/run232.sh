# the sixteen type-at rows by the released 232 tool on the 232M tree
R=/mnt/c/Nyasha_Planet/LMX; H=$R/dev/k3-work/haiku/type-at-rows; T=$(mktemp -d /tmp/k3-speed-ta232.XXXX)
(cd $R && git -c safe.directory='*' archive refs/opus/232M lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
cp $H/*.lm2 $T/lmx-dev/kernel-3/tests/; printf '\n' >> $T/tools/lmx_dev/acceptance_cases.tsv
awk -F'\t' 'NR>1{printf "typeat_%s_%s\t%s\t%s\t%s\ttype-at rows\n",$1,$2,$3,$4,$5}' $H/ROWS.tsv | sed 's/\r//g' >> $T/tools/lmx_dev/acceptance_cases.tsv
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +; sed -i '/^$/d' $T/tools/lmx_dev/acceptance_cases.tsv
grep -c ^typeat $T/tools/lmx_dev/acceptance_cases.tsv
rows=$(awk -F'\t' 'NR>1{printf "typeat_%s_%s ",$1,$2}' $H/ROWS.tsv | sed 's/\r//g'); OUT=/tmp/k3-coder-speed-ta232; rm -rf "${OUT:?}"
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx $OUT --jobs 4 $rows > /tmp/k3-speed-ta232.log 2>&1; grep -E "=== [0-9]+ of|no case" /tmp/k3-speed-ta232.log; [ -f $OUT/results.tsv ] && cut -f1-3 $OUT/results.tsv | cut -c1-160

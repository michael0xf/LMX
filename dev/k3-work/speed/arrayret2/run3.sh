# 233H with revert.py: generations from fifth's 233D tool, the row of Mix and haiku's sixteen rows; then the same sixteen by the released 232 tool. run3.sh NAME (new)
N=${1:?name}; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }; R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/arrayret2; H=$R/dev/k3-work/haiku/type-at-rows
tree() { T=$(mktemp -d /tmp/k3-speed-$N.XXXX); (cd $R && git -c safe.directory='*' archive $1 lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
  cp $R/tools/lmx_dev/acceptance_cases.tsv $T/tools/lmx_dev/; cp $H/*.lm2 $T/lmx-dev/kernel-3/tests/
  awk -F'\t' 'NR>1{printf "typeat_%s_%s\t%s\t%s\t%s\ttype-at rows\n",$1,$2,$3,$4,$5}' $H/ROWS.tsv | sed 's/\r//g' >> $T/tools/lmx_dev/acceptance_cases.tsv
  find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +; }
rows=$(awk -F'\t' 'NR>1{printf "typeat_%s_%s ",$1,$2}' $H/ROWS.tsv)
P=$(mktemp -d /tmp/k3-speed-$N-src.XXXX); (cd $R && git -c safe.directory='*' archive refs/opus/232M lmx-dev/kernel-3/kernel) | tar -x -C $P
tree refs/opus/233H; python3 -I $D/revert.py $T/lmx-dev/kernel-3/kernel $R/dev/k3-work/speed/type-at/apply.py $P/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T /tmp/k3-fifth-v233g/b/3 result_array_pointer data_rows callback $rows > /tmp/k3-speed-$N-check.log 2>&1; grep -m3 -i "refus\|already" /tmp/k3-speed-$N-check.log
L=/tmp/k3-coder-fast-$N/log; i=0; while [ $i -lt 600 ] && ! grep -q FAST-DONE $L 2>/dev/null; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]+ of" $L; grep -E "^(typeat|result_array)" $L | grep -v "| *PASS" | cut -c1-200
echo "-- the same rows by 232"; tree refs/opus/232M
OUT=/tmp/k3-coder-speed-$N-232; bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx $OUT --jobs 4 $rows > /tmp/k3-speed-$N-232.log 2>&1; grep -E "=== [0-9]+ of" /tmp/k3-speed-$N-232.log; cut -f1-3 $OUT/results.tsv | grep -v PASS | cut -c1-200

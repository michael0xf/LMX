# row.sh REV TOOL : the row result_array_pointer by TOOL on the tree of REV; outputs kept in /tmp/k3-coder-speed-ar3
R=/mnt/c/Nyasha_Planet/LMX; W=/tmp/k3-speed-ar3-tree; OUT=/tmp/k3-coder-speed-ar3; rm -rf "${W:?}" "${OUT:?}"; mkdir -p $W; ulimit -s 524288
(cd $R && git -c safe.directory='*' archive $1 lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $W
cp $R/tools/lmx_dev/acceptance_cases.tsv $W/tools/lmx_dev/; LMX_KEEP=1 timeout 900 bash $W/tools/lmx_dev/acceptance_by_tool_wsl.sh $W $2 $OUT --jobs 1 result_array_pointer > /tmp/k3-speed-ar3.log 2>&1
tail -6 /tmp/k3-speed-ar3.log | cut -c1-300; find $OUT -name '*.lm1' | head; f=$(grep -rln "return: @\[\]@\|@\[\]" $OUT --include=*.lm1 | head -1); echo "lm1 $f"; [ -n "$f" ] && grep -n "@\[\|Vec\|fnptr" "$f" | head -20 | cut -c1-200

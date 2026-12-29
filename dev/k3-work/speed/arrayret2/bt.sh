R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/arrayret2; T=$(mktemp -d /tmp/k3-speed-bt.XXXX)
(cd $R && git -c safe.directory='*' archive refs/opus/233H lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
cp $R/tools/lmx_dev/acceptance_cases.tsv $T/tools/lmx_dev/; find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
rm -rf /tmp/k3-coder-speed-bt; bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-speed-ar3b/generations/b/3/lmx /tmp/k3-coder-speed-bt --jobs 2 bare_type result_array_pointer > /tmp/k3-speed-bt.log 2>&1
grep -E "===|no case" /tmp/k3-speed-bt.log | head -3; [ -f /tmp/k3-coder-speed-bt/results.tsv ] && cut -f1-3 /tmp/k3-coder-speed-bt/results.tsv | cut -c1-200

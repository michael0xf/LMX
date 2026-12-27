# j227c with apply.py, through the generations; then one translation of Mix's forms by the old and the new tool: instructions and the C byte for byte
R=/mnt/c/Nyasha_Planet/LMX; S=/tmp/k3-tree-opus-j227c; T=/tmp/k3-speed-cak-tree; M=/tmp/k3-speed-cam; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-cak; mkdir -p $T; cp -r $S/. $T/
python3 -I $R/dev/k3-work/speed/carried/apply_check.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-cak $T /tmp/k3-coder-fast-speed-j227/generations/b/3 data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-cak/log; i=0; sleep 20; while [ $i -lt 110 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|=== [0-9]|not written" $L | cut -c1-200; grep -q "GENERATIONS EQUAL" $L || exit 1
# the whole table by the check build, and Mix's forms
O=/tmp/k3-coder-speed-cakacc; rm -rf $O $O.log
bash $T/tools/lmx_dev/room_wsl.sh --whole bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-speed-cak/generations/b/3/lmx $O --jobs 8 > $O.log 2>&1; echo "table exit $?"
grep -E "^=== [0-9]" $O.log; echo "outputs that say a kept answer differs: $(grep -rl 'kept answer differs' $O 2>/dev/null | wc -l)"
awk -F'\t' '$2!="PASS"' $O/results.tsv 2>/dev/null | head -12 | cut -c1-120
bash $R/dev/k3-work/speed/carried/input.sh; M=/tmp/k3-speed-cakm; rm -rf $M; mkdir -p $M; /tmp/k3-coder-fast-speed-cak/generations/b/3/lmx /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 $M > $M/run.out 2>&1; echo "mix exit $? differs lines: $(grep -c 'kept answer differs' $M/run.out)"; rm -rf $M

# the tree of 227 (j227b) with apply.py, through the generations, then the rows of failures and the interpreter
R=/mnt/c/Nyasha_Planet/LMX; S=/tmp/k3-tree-opus-j227b; T=/tmp/k3-speed-ask-tree
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-ask; mkdir -p $T; cp -r $S/. $T/
python3 -I $R/dev/k3-work/speed/asked/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
CASES=$(ls $T/lmx-dev/kernel-3/tests 2>/dev/null | head -0; awk -F'\t' '$1 ~ /untaken|throw|fault|catch|handler|interpret/ {print $1}' $T/lmx-dev/kernel-3/tests/acceptance_cases.tsv 2>/dev/null | head -60)
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-ask $T /tmp/k3-opus-t226f data_rows callback $CASES >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-ask/log; i=0; sleep 20; while [ $i -lt 110 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
echo "cases $(echo $CASES | wc -w)"; grep -E "GENERATIONS|FAST-DONE|=== [0-9]|^--- product 1|FAIL|DIFF" $L | cut -c1-200

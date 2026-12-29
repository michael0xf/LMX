# 233E with apply.py: generations from fifth's 233D tool, then the rows of the mend. run.sh NAME (a new one each time)
N=${1:?name}; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }; R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/arrayret2; T=$(mktemp -d /tmp/k3-speed-$N.XXXX)
(cd $R && git -c safe.directory='*' archive refs/opus/233E lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
cp $R/tools/lmx_dev/acceptance_cases.tsv $T/tools/lmx_dev/
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
python3 -I $D/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T /tmp/k3-fifth-v233g/b/3 result_array_pointer data_rows callback > /tmp/k3-speed-$N-check.log 2>&1; grep -m3 -i "refus\|already" /tmp/k3-speed-$N-check.log
L=/tmp/k3-coder-fast-$N/log; i=0; sleep 30; while [ $i -lt 500 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]+ of|result_array|RED|FAIL" $L | head -12 | cut -c1-200

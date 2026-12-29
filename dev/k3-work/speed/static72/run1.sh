# 233M with apply1.py: generations only (from my 233H build). run1.sh NAME
N=${1:?name}; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }; R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/static72; T=$(mktemp -d /tmp/k3-speed-$N.XXXX)
(cd $R && git -c safe.directory='*' archive refs/opus/233M lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
cp $R/tools/lmx_dev/acceptance_cases.tsv $T/tools/lmx_dev/; find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
python3 -I $R/dev/k3-work/sonnet/emit/apply_one_chunk.py $T || exit 1
python3 -I $D/apply1.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T /tmp/k3-coder-fast-speed-ar3b/generations/b/3 data_rows callback > /tmp/k3-speed-$N-check.log 2>&1; grep -m3 -i "refus\|already" /tmp/k3-speed-$N-check.log
L=/tmp/k3-coder-fast-$N/log; i=0; while [ $i -lt 600 ] && ! grep -q FAST-DONE $L 2>/dev/null; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]+ of|product [0-9]" $L | head; uptime

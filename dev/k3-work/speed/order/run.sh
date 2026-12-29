# generations of the cm234 stack with apply.py, then Astra's program: the refusal names the left-to-right side. run.sh NAME TREE TOOLFOLDER
N=${1:?name}; T=$2; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }; R=/mnt/c/Nyasha_Planet/LMX
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
tr -d '\r' < $R/lmx-dev/review/astra/sljit/order.lm2 > $T/lmx-dev/kernel-3/programs/group_order.lm2; printf 'group_order\t../programs/group_order.lm2\tOrder\\run\trefused:11 b in Order\\run\tthe two shapes of a group assignment are asked left, then right (Astra)\n' >> $T/tools/lmx_dev/acceptance_cases.tsv
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T $3 group_order data_rows callback > /tmp/k3-speed-$N-check.log 2>&1; grep -m3 -i "already" /tmp/k3-speed-$N-check.log
L=/tmp/k3-coder-fast-$N/log; i=0; while [ $i -lt 800 ] && ! grep -q FAST-DONE $L 2>/dev/null; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]+ of|^group_order" $L | head -5

# generations of the 234 stack with apply.py, then the start's instructions. run.sh NAME TREE TOOLFOLDER
N=${1:?name}; T=$2; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T $3 data_rows callback > /tmp/k3-speed-$N-check.log 2>&1; grep -m3 -i "refus\|already" /tmp/k3-speed-$N-check.log
L=/tmp/k3-coder-fast-$N/log; i=0; while [ $i -lt 700 ] && ! grep -q FAST-DONE $L 2>/dev/null; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]+ of" $L | head -3
G=/tmp/k3-coder-fast-$N/generations/b/3; cd $G && /usr/lib/linux-tools/5.15.0-217-generic/perf stat -x, -e instructions:u ./lmx 2>&1 >/dev/null | grep instructions; uptime

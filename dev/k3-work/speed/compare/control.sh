# the control: every offset shifted by 8 bytes; the third product's translation (by the second, which holds the comparisons) must STOP. control.sh NAME
N=${1:?name}; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }; R=/mnt/c/Nyasha_Planet/LMX
T=$(mktemp -d /tmp/k3-speed-ctl.XXXX); cp -r /tmp/k3-tree-opus-hn234/. $T/; python3 -I $R/dev/k3-work/speed/compare/apply.py $T 8 || exit 1
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T /tmp/k3-coder-fast-hn234/generations/b/3 data_rows > /tmp/k3-speed-$N-check.log 2>&1
L=/tmp/k3-coder-fast-$N/log; i=0; while [ $i -lt 900 ] && ! grep -q "FAST-DONE\|place differs\|^--- product 3" $L 2>/dev/null; do sleep 10; i=$((i+1)); done; sleep 20
grep "^--- product\|GENERATIONS" $L; grep -rh "^place differs" /tmp/k3-coder-fast-$N | head -3 | cut -c1-200

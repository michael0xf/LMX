# stop my two waiting builds, then dm234 (a copy) + create/apply.py + order/apply.py: generations with group_order; the tool for haiku's neighbour rows
R=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed
for p in $(ps -eo pid,args | awk '/speed-cr2|speed-ord1/ && !/awk/ && !/both/ {print $1}'); do kill $p 2>/dev/null; done; sleep 2
N=speed-dm2; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }
T=$(mktemp -d /tmp/k3-speed-dm2-tree.XXXX); cp -r /tmp/k3-tree-opus-dm234/. $T/
python3 -I $R/create/apply.py $T || exit 1; python3 -I $R/order/apply.py $T || exit 1; echo "tree $T"
setsid nohup bash $R/order/run.sh $N $T /tmp/k3-coder-fast-dm234/generations/tool-gcc > /tmp/k3-speed-dm2.out 2>&1 < /dev/null &

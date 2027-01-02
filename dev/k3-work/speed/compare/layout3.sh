# every record under each instance: its offset from the instance's record. layout3.sh
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/compare; T=$(mktemp -d /tmp/k3-speed-lay.XXXX); cp -r /tmp/k3-tree-opus-hn234/. $T/
tr -d '\r' < $D/layout3.lm2 > $T/lmx-dev/kernel-3/programs/layout_probe.lm2; printf 'layout_probe\t../programs/layout_probe.lm2\tProbe\\run\t0\tlayout\n' >> $T/tools/lmx_dev/acceptance_cases.tsv
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
rm -rf /tmp/k3-coder-speed-lay; LMX_KEEP=1 bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-hn234/generations/b/3/lmx /tmp/k3-coder-speed-lay --jobs 1 layout_probe > /tmp/k3-speed-lay.log 2>&1
grep -E "=== [0-9]+ of" /tmp/k3-speed-lay.log; P=/tmp/k3-coder-speed-lay/layout_probe/product; [ -f $P/lmx.c ] || { grep -v "part of a graph" /tmp/k3-coder-speed-lay/layout_probe/tool.out | tail -3; exit 1; }
W=$(mktemp -d /tmp/k3-speed-lay2.XXXX); cp $P/lmx.c $P/lmx.build $P/lmx.lmx $W/
python3 -I $D/dump.py $W/lmx.c && cd $W && /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm && { ./lmx > out 2>&1; echo "exit $?"; python3 -I $D/cmp.py out; }

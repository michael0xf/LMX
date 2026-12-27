# translate_cost.sh: t225d built by gcc -O1 against generation 3 built the same way
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-coder-fast-speed-cl/generations/b/3; B=/tmp/k3-coder-fast-speed-wl/generations/b/3; M=/tmp/k3-speed-wlj; ulimit -s 524288
rm -rf /tmp/k3-speed-wl-src; mkdir -p /tmp/k3-speed-wl-src; (cd /mnt/c/Nyasha_Planet/LMX && git archive d52cb02c7 -o /tmp/k3-speed-wl-src/x.tar) && tar -x -C /tmp/k3-speed-wl-src -f /tmp/k3-speed-wl-src/x.tar && rm /tmp/k3-speed-wl-src/x.tar
rm -rf "${M:?}"; mkdir -p $M/old $M/new; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/old/; cp $B/lmx.c $B/lmx.lmx $B/lmx.build $M/new/
for k in old new; do /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1; done
PATH=/usr/lib/linux-tools/5.15.0-217-generic:$PATH sh /tmp/k3-speed-wl-src/tools/lmx_dev/translate_cost.sh $M/old/lmx $M/new/lmx 2>&1
rm -rf "${M:?}"
rm -rf /tmp/k3-speed-wl-src

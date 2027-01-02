# the print again over the product already built
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/compare; P=/tmp/k3-coder-speed-lay/layout_probe/product; W=$(mktemp -d /tmp/k3-speed-lay3.XXXX); cp $P/lmx.c $P/lmx.lmx $W/
python3 -I $D/dump.py $W/lmx.c && cd $W && /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm && { ./lmx > out 2>&1; echo "exit $?"; python3 -I $D/cmp.py out; grep "^REC" out | head -16; }

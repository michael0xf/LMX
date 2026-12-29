# the start of two builds' C by the same flags: instructions. start.sh FOLDER_A FOLDER_B
W=$(mktemp -d /tmp/k3-speed-cst.XXXX); P=/usr/lib/linux-tools/5.15.0-217-generic/perf
i=0; for G in "$1" "$2"; do i=$((i+1)); mkdir -p $W/$i; cp $G/lmx.c $G/lmx.build $G/lmx.lmx $W/$i/; /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$i/lmx $W/$i/lmx.c -latomic -lm || exit 1; done
for r in 1 2 3; do for i in 1 2; do cd $W/$i; $P stat -x, -e instructions:u -o s ./lmx >/dev/null 2>&1; echo "build $i run $r $(grep instructions s | cut -d, -f1)"; done; done

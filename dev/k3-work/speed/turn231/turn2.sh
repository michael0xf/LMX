# one turn of the interpreted loop (fifth's programs and road) by the tool of j231b: per turn from the difference of 20 000 and 2 000 turns
R=/mnt/c/Nyasha_Planet/LMX; H=$R/dev/k3-work/speed/turn231; D=/tmp/k3-speed-turn; rm -rf $D; mkdir -p $D
export CC=gcc ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 TOOL=${TOOL:-/tmp/k3-coder-fast-j231b/generations/b/3/lmx}; ulimit -v $((4*1212*1024)); ulimit -s 524288
CHECK=/tmp/k3-fifth-ind9/dev/k3-work/astra-web/books; [ -f $CHECK/check.py ] || { echo "no check.py"; exit 1; }
for N in 2000 20000; do mkdir -p $D/$N; tr -d '\r' < $H/loop$N.lm2 > $D/$N/loop.lm2
  cd ${TREE:-/tmp/k3-tree-opus-j231b} && timeout 1500 python3 -I -u $H/keep2.py $CHECK $D/$N/loop.lm2 'Probe\run' $D/$N/keep > $D/$N/keep.log 2>&1
  cd $D/$N/keep && valgrind --tool=callgrind --callgrind-out-file=$D/$N/cg.out ./bin/lmx > $D/$N/run.out 2> $D/$N/vg.err; rc=$?
  echo "differs $(grep -c "kept answer differs" $D/$N/run.out)"; echo "$N exit $rc $(tail -1 $D/$N/keep.log) instructions $(grep -a -o 'Collected : [0-9]*' $D/$N/vg.err | awk '{print $3}')"; done
python3 -I $H/cgturn.py $D/2000/cg.out $D/20000/cg.out 18000 22
cp $D/2000/cg.out /tmp/k3-speed-turn2000.cg; cp $D/20000/cg.out /tmp/k3-speed-turn20000.cg; rm -rf $D

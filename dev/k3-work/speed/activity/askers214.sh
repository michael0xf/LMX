# who asks a method, two tools over one tree of sources. $1: the method's C name without l_ and hash
R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-214; K=/tmp/k3-tree-opus-t230/lmx-dev/kernel-3; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
for t in j213 t231; do G=/tmp/k3-coder-fast-$t/generations/b/3; mkdir -p $D/$t/o
  python3 -I $R/dev/k3-work/speed/activity/intern.py $G/lmx.c $D/$t/n.c $1 2>/dev/null && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/$t/n $D/$t/n.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || continue
  cp $G/lmx.lmx $D/$t/n.lmx; $D/$t/n $K/recipe.lm2 $K $K/tool-program.lm2 $D/$t/o >/dev/null 2>$D/$t/err; echo "$t exit $?"; grep ^intern $D/$t/err | awk '{print $3, $2}' | sort > $D/$t/by
done
echo "== method: 213 -> 214 trial (difference)"; join -a1 -a2 -e0 -o 0,1.2,2.2 $D/j213/by $D/t231/by | awk '{d=$3-$2; if (d<0) a=-d; else a=d; if (a>1000000) printf "%d %s %d -> %d\n", d, $1, $2, $3}' | sort -rn

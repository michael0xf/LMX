# who asks the lookup: perf callers, by cycles and by instructions. callers.sh
W=/tmp/k3-speed-p229c; G=/tmp/k3-coder-fast-j228b/generations/b/3; T=/tmp/k3-tree-opus-j228b; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${W:?}"; mkdir -p $W/tool; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/tool/
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/carried/input.sh
S=$T/lmx-dev/kernel-3
one() { n=$1; shift; mkdir -p $W/$n; cd $W/$n; for e in cycles instructions; do $P record -q -e $e:u -F 997 --user-callchains -g -o p.$e $W/tool/lmx "$@" . >run.out 2>&1
  echo "== $n $e"; $P script -i p.$e -F ip,sym 2>/dev/null | python3 -I /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/circle229/who.py; rm -f p.$e; done; }
one unit $S/recipe.lm2 $S $S/tool-program.lm2
one mix /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2
rm -rf "${W:?}"

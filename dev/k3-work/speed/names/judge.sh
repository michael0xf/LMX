# instructions of translate_cost.sh: the shared tool (224, gcc -O1 of its C) against generation 3 built the same way; and the kernel's self-translation; C compared
R=/mnt/c/Nyasha_Planet/LMX; G=/home/mtk/k3-tool; B=/tmp/k3-coder-fast-speed-kept/generations; T=/tmp/k3-speed-kept-tree; M=/tmp/k3-speed-kj; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/old $M/new
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/old/; cp $B/b/3/lmx.c $B/b/3/lmx.lmx $B/b/3/lmx.build $M/new/
for k in old new; do /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1; done
PATH=/usr/lib/linux-tools/5.15.0-217-generic:$PATH sh $R/tools/lmx_dev/translate_cost.sh $M/old/lmx $M/new/lmx 2>&1
S=$T/lmx-dev/kernel-3
for k in old new; do mkdir -p $M/self-$k; ( cd $M/self-$k && $P stat -x, -e instructions:u,task-clock -o $M/$k.self $M/$k/lmx $S/recipe.lm2 $S $S/tool-program.lm2 $M/self-$k >run.out 2>run.err ) || echo "$k self failed"; awk -F, '/^[0-9]/{printf "self %s %s = %s\n", "'$k'", $3, $1}' $M/$k.self; done
cmp $M/self-old/lmx.c $M/self-new/lmx.c && cmp $M/self-old/lmx.lmx $M/self-new/lmx.lmx && echo "self-translation: the same C and text"
rm -rf "${M:?}"; uptime

# the two tools of prove.sh (a: join228 as copied; b: with asked, waiting, carried), gcc -O1: Mix's forms, the kernel's unit, the empty program, translate_cost
R=/mnt/c/Nyasha_Planet/LMX; A=/tmp/k3-coder-fast-speed-228a/generations/b/3; B=/tmp/k3-coder-fast-speed-228b/generations/b/3; M=/tmp/k3-speed-228m; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
S=/tmp/k3-speed-228a/lmx-dev/kernel-3
bash $R/dev/k3-work/speed/carried/input.sh; rm -rf "${M:?}"; mkdir -p $M/src
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
count() { awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' $1; }
for k in a b; do [ $k = a ] && G=$A || G=$B; mkdir -p $M/$k/mix $M/$k/self $M/$k/empty; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  ( cd $M/$k/mix && $P stat -x, -e instructions:u -o ../mix.stat ../lmx /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 . >run.out 2>&1; echo "$k mix exit $? $(count ../mix.stat)" )
  ( cd $M/$k/self && $P stat -x, -e instructions:u -o ../self.stat ../lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1; echo "$k kernel unit exit $? $(count ../self.stat)" )
  ( cd $M/$k/empty && $P stat -x, -e instructions:u -o ../empty.stat ../lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 . >run.out 2>&1; echo "$k empty exit $? $(count ../empty.stat)" ); done
for p in mix self empty; do for f in lmx.c lmx.lmx; do if cmp -s <(tail -n +3 $M/a/$p/$f) <(tail -n +3 $M/b/$p/$f); then echo "$p $f same"; else echo "$p $f differs: $(diff <(tail -n +3 $M/a/$p/$f) <(tail -n +3 $M/b/$p/$f) | grep -c '^[<>]') lines"; fi; done; done
tail -3 $M/a/mix/run.out | cut -c1-200
W=/tmp/k3-speed-catcc; R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; mkdir -p $W; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $W/tcc; chmod +x $W/tcc
export PATH=$W:/usr/lib/linux-tools/5.15.0-217-generic:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf /tmp/k3-speed-ca-src; mkdir -p /tmp/k3-speed-ca-src; (cd $R && git archive d52cb02c7) | tar -x -C /tmp/k3-speed-ca-src
(cd /tmp/k3-speed-ca-src && sh tools/lmx_dev/translate_cost.sh $M/a/lmx $M/b/lmx 2>&1); rm -rf /tmp/k3-speed-ca-src
for p in mix empty; do for f in lmx.c lmx.lmx; do diff <(tail -n +3 $M/a/$p/$f) <(tail -n +3 $M/b/$p/$f) > /mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad/$p-$f.diff; done; done
rm -rf "$W" "${M:?}"

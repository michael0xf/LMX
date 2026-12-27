# the calls of every method, t225d against t226, over opus' program (the whole kernel walked); gcc -O1 with hooks, both at once
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/twice; M=/tmp/k3-speed-tw; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/src
cp $R/dev/k3-work/astra-web/books/s2499/04a.lm2 $M/src/program.lm2; printf '\nProbe\\run()\n' >> $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
/usr/bin/gcc -O1 -w -c $D/hook2.c -o $M/hook.o || exit 1
one() { k=$1; mkdir -p $M/$k/tool $M/$k/out; cp /tmp/k3-opus-t$k/lmx.c /tmp/k3-opus-t$k/lmx.lmx /tmp/k3-opus-t$k/lmx.build $M/$k/tool/
  timeout 900 /usr/bin/gcc -O1 -fno-inline -no-pie -w -finstrument-functions -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/tool/lmx $M/$k/tool/lmx.c -x none $M/hook.o -latomic -lm || return 1
  ( cd $M/$k/out && timeout 1500 $M/$k/tool/lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 $M/$k/out >run.out 2>run.err ); echo "$k exit $?"; grep -a "every method" $M/$k/out/run.out | head -2
  nm -n $M/$k/tool/lmx | awk '$2 ~ /[tT]/ {print $1, $3}' > $M/$k.nm; grep -a "^call " $M/$k/out/run.err | cut -d" " -f2- > $M/$k.raw
}
one 225d & one 226 & wait
mkdir -p /tmp/k3-speed-tw-keep; cp $M/225d.nm $M/225d.raw $M/226.nm $M/226.raw /tmp/k3-speed-tw-keep/
python3 -I $D/pairs.py /tmp/k3-speed-tw-keep
rm -rf "${M:?}"

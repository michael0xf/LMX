# a cast to c.wchar_t, the Commander's form, by 230 and by 231
W=/tmp/k3-speed-cast-$$; rm -rf "${W:?}"; mkdir -p $W/src; ulimit -s 524288
printf 'include: "<wctype.h>"\nP:\n    f:\n        return: int\n        g:\n            letter :int 65\n            letter := (cast: (c.wchar_t) c.towupper(letter))\n            return: letter\n' > $W/src/program.lm2
grep -n "recipe\|include" /dev/null; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/src/recipe.lm2
printf '    main:\n' >/dev/null; printf 'P\\f()\n' >> $W/src/program.lm2
for k in 230 231; do [ $k = 230 ] && G=/home/mtk/k3-tool || G=/tmp/k3-coder-fast-tg5/generations/tool-gcc; mkdir -p $W/$k/out; cp $G/lmx.c $G/lmx.build $G/lmx.lmx $W/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1
  cd $W/$k/out; ../lmx $W/src/recipe.lm2 $W/src $W/src/program.lm2 . >run.out 2>&1; echo "$k exit $?"; grep -v "part of a graph" run.out | tail -5 | cut -c1-200; done
cat $W/src/program.lm2; rm -rf $W

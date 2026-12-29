# 231's final tool against 230: the start alone, a small program, the Commander: instructions, user seconds, greatest resident set; the tool's size on disk
R=/mnt/c/Nyasha_Planet/LMX; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; W=/tmp/k3-speed-rel-$$; rm -rf "${W:?}"; mkdir -p $W/stand $W/src $W/tcc $W/small/src
R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $W/tcc/tcc; chmod +x $W/tcc/tcc; export PATH=$W/tcc:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
(cd $R && git -c safe.directory='*' archive d52cb02c7) | tar -x -C $W/src
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $W/stand/lmx; chmod +x $W/stand/lmx
STAGE=$W/c; export STAGE; mkdir -p $STAGE; (cd $W/src && sh docs/com.mtk.map/lmx_commander/native/build.sh $W/stand/lmx $STAGE/build) >$STAGE/log 2>&1
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $W/small/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/small/src/recipe.lm2
for k in 230 231; do [ $k = 230 ] && G=/home/mtk/k3-tool-230 || G=/tmp/k3-coder-fast-tg5/generations/tool-gcc; mkdir -p $W/$k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$k/
  /usr/bin/gcc -O1 -w -s -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1
  echo "$k tool file $(stat -c %s $W/$k/lmx) bytes"
  one() { n=$1; shift; for i in 1 2 3; do mkdir -p $W/$k/$n$i; ( cd $W/$k/$n$i && $P stat -x, -e instructions:u -o ../$n.stat /usr/bin/time -f "%U %M" -o ../$n.time ../lmx "$@" > run.out 2>&1; echo "$k $n run $i exit $? $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' ../$n.stat) user-s,KiB $(tail -1 ../$n.time)" ); done; }
  one start
  one small $W/small/src/recipe.lm2 $W/small/src $W/small/src/program.lm2 .
  one commander $STAGE/recipe.lm2 $STAGE/src $STAGE/program.lm2 .
done
rm -rf $W; uptime

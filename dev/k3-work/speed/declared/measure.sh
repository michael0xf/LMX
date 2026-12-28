# Mix, Commander, astra_mcp and the kernel's unit by a tool of build.sh beside the j228b tool: instructions, differences said, products compared. measure.sh NAME
R=/mnt/c/Nyasha_Planet/LMX; A=/tmp/k3-coder-fast-j228b/generations/b/3; B=/tmp/k3-coder-fast-speed-$1/generations/b/3; T=/tmp/k3-tree-opus-j228b; W=/tmp/k3-speed-$1-m; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
TW=$W-tcc; R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; mkdir -p $TW; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $TW/tcc; chmod +x $TW/tcc
export PATH=$TW:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "${W:?}"; mkdir -p $W/stand $W/src; bash $R/dev/k3-work/speed/carried/input.sh >/dev/null
(cd $R && git archive d52cb02c7) | tar -x -C $W/src
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $W/stand/lmx; chmod +x $W/stand/lmx
for n in astra_mcp commander; do STAGE=$W/$n; export STAGE; mkdir -p $STAGE
  case $n in astra_mcp) (cd $W/src && sh tools/astra_mcp/native/build.sh $W/stand $STAGE/build) >$STAGE/log 2>&1;; *) (cd $W/src && sh docs/com.mtk.map/lmx_commander/native/build.sh $W/stand/lmx $STAGE/build) >$STAGE/log 2>&1;; esac; done
for k in a b; do [ $k = a ] && G=$A || G=$B; mkdir -p $W/$k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1
  one() { n=$1; shift; mkdir -p $W/$k/$n; ( cd $W/$k/$n && $P stat -x, -e instructions:u -o ../$n.stat ../lmx "$@" . > run.out 2>&1; echo "$k $n exit $? $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' ../$n.stat) differs-lines $(grep -c "kept answer differs" run.out) gathered $(grep -c "gathered declared" run.out) $(grep -c "gathered level" run.out) old $(grep -c "old anywhere" run.out) $(grep -c "old elsewhere" run.out)" ); }
  one mix /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2
  for n in commander astra_mcp; do one $n $W/$n/recipe.lm2 $W/$n/src $W/$n/program.lm2; done
  one unit $T/lmx-dev/kernel-3/recipe.lm2 $T/lmx-dev/kernel-3 $T/lmx-dev/kernel-3/tool-program.lm2; done
for n in mix commander astra_mcp unit; do for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $W/a/$n/$f) <(tail -n +3 $W/b/$n/$f) && echo "$n $f same" || echo "$n $f differs $(diff <(tail -n +3 $W/a/$n/$f) <(tail -n +3 $W/b/$n/$f) | grep -c '^[<>]')"; done; done
rm -rf "${W:?}" "${TW:?}"

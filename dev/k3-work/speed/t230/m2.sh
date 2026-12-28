# 229 (the shared tool) against the trial tool of 230 (j230c), both gcc -O1 from their lmx.c: Mix, Commander, astra_mcp, the unit of 229's text by both and 230's text by 230
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
W=/tmp/k3-speed-t230; TW=$W-tcc; R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; rm -rf "${W:?}"; mkdir -p $TW $W/stand $W/src $W/text229; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $TW/tcc; chmod +x $TW/tcc
export PATH=$TW:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
bash $D/carried/input.sh >/dev/null; (cd $R && git archive d52cb02c7) | tar -x -C $W/src
git -c safe.directory='*' -C $R archive 96304a03b lmx-dev/kernel-3 lmx-dev/libraries | tar -x -C $W/text229
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $W/stand/lmx; chmod +x $W/stand/lmx
for n in astra_mcp commander; do STAGE=$W/$n; export STAGE; mkdir -p $STAGE
  case $n in astra_mcp) (cd $W/src && sh tools/astra_mcp/native/build.sh $W/stand $STAGE/build) >$STAGE/log 2>&1;; *) (cd $W/src && sh docs/com.mtk.map/lmx_commander/native/build.sh $W/stand/lmx $STAGE/build) >$STAGE/log 2>&1;; esac; done
for k in 229 230; do [ $k = 229 ] && G=/home/mtk/k3-tool || G=/tmp/k3-coder-fast-j230c/generations/b/3; mkdir -p $W/t$k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/t$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/t$k/lmx $W/t$k/lmx.c -latomic -lm || exit 1; done
one() { k=$1; n=$2; shift 2; mkdir -p $W/out$k/$n; ( cd $W/out$k/$n && $P stat -x, -e instructions:u -o ../$n.stat $W/t$k/lmx "$@" . > run.out 2>&1; echo "$k $n exit $? $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' ../$n.stat)" ); }
for k in 229 230; do one $k mix /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2
  for n in commander astra_mcp; do one $k $n $W/$n/recipe.lm2 $W/$n/src $W/$n/program.lm2; done
  S=$W/text229/lmx-dev/kernel-3; one $k unit229 $S/recipe.lm2 $S $S/tool-program.lm2; done
S=/tmp/k3-tree-opus-j230c/lmx-dev/kernel-3; one 230 unit230 $S/recipe.lm2 $S $S/tool-program.lm2
rm -rf "${W:?}" "${TW:?}"

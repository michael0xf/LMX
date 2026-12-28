# the tree of 230 (j230c) with apply.py through the generations, then astra_mcp, Commander, Mix and the unit by 230 and by it
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; S0=/tmp/k3-tree-opus-j230c
T=/tmp/k3-speed-lz-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-lz; mkdir -p $T; (cd $S0 && tar -c lmx-dev/kernel-3 lmx-dev/libraries tools tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
python3 -I $D/lazy/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-lz $T /home/mtk/k3-tool data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-lz/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]" $L | cut -c1-100
W=/tmp/k3-speed-lz-w; TW=$W-tcc; R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; rm -rf "${W:?}"; mkdir -p $TW $W/stand $W/src; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $TW/tcc; chmod +x $TW/tcc
export PATH=$TW:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
bash $D/carried/input.sh >/dev/null; (cd $R && git archive d52cb02c7) | tar -x -C $W/src
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $W/stand/lmx; chmod +x $W/stand/lmx
for n in astra_mcp commander; do STAGE=$W/$n; export STAGE; mkdir -p $STAGE
  case $n in astra_mcp) (cd $W/src && sh tools/astra_mcp/native/build.sh $W/stand $STAGE/build) >$STAGE/log 2>&1;; *) (cd $W/src && sh docs/com.mtk.map/lmx_commander/native/build.sh $W/stand/lmx $STAGE/build) >$STAGE/log 2>&1;; esac; done
for k in 230 lazy; do [ $k = 230 ] && G=/tmp/k3-coder-fast-j230c/generations/b/3 || G=/tmp/k3-coder-fast-speed-lz/generations/b/3; mkdir -p $W/$k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1
  one() { n=$1; shift; mkdir -p $W/$k/$n; ( cd $W/$k/$n && $P stat -x, -e instructions:u -o ../$n.stat ../lmx "$@" . > run.out 2>&1; echo "$k $n exit $? $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' ../$n.stat)" ); }
  for n in astra_mcp commander; do one $n $W/$n/recipe.lm2 $W/$n/src $W/$n/program.lm2; done
  one mix /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2
  one unit $S0/lmx-dev/kernel-3/recipe.lm2 $S0/lmx-dev/kernel-3 $S0/lmx-dev/kernel-3/tool-program.lm2; done
for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $W/230/unit/$f) <(tail -n +3 $W/lazy/unit/$f) && echo "unit $f same" || echo "unit $f differs"; done
rm -rf $W $TW $T /tmp/k3-coder-fast-speed-lz

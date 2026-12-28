# 229 (96304a03b) with apply.py: the check variant (unit, Mix, Commander: lines that differ), then the plain one, the three measured against the shared 229 tool
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
parts="lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md"
B=/tmp/k3-speed-bs-base; rm -rf $B; mkdir -p $B/t $B/src $B/stand; git -c safe.directory='*' -C $R archive 96304a03b $parts | tar -x -C $B/t
for k in bsc bs; do T=/tmp/k3-speed-$k-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-$k; cp -r $B/t $T
  python3 -I $D/barestep/apply.py $T/lmx-dev/kernel-3/kernel $([ $k = bsc ] && echo check) || exit 1
  bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-$k $T /home/mtk/k3-tool data_rows callback running layout_alias >/dev/null 2>&1
  L=/tmp/k3-coder-fast-speed-$k/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; echo "$k $(grep -oE 'GENERATIONS [A-Z]+' $L) $(grep -oE '=== [0-9]+ of [0-9]+ PASS' $L)"; done
W=$B/w; TW=$B/tcc; R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; mkdir -p $W $TW; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $TW/tcc; chmod +x $TW/tcc
export PATH=$TW:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
bash $D/carried/input.sh >/dev/null; (cd $R && git archive d52cb02c7) | tar -x -C $B/src
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $B/stand/lmx; chmod +x $B/stand/lmx
STAGE=$B/commander; export STAGE; mkdir -p $STAGE; (cd $B/src && sh docs/com.mtk.map/lmx_commander/native/build.sh $B/stand/lmx $STAGE/build) >$STAGE/log 2>&1
S=$B/t/lmx-dev/kernel-3
for k in base bsc bs; do [ $k = base ] && G=/home/mtk/k3-tool || G=/tmp/k3-coder-fast-speed-$k/generations/b/3; mkdir -p $W/$k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1
  one() { n=$1; shift; mkdir -p $W/$k/$n; ( cd $W/$k/$n && $P stat -x, -e instructions:u -o ../$n.stat ../lmx "$@" . > run.out 2>&1; echo "$k $n exit $? $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' ../$n.stat) differs $(grep -c 'kept answer differs' run.out)" ); }
  one unit $S/recipe.lm2 $S $S/tool-program.lm2
  one mix /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2
  one commander $B/commander/recipe.lm2 $B/commander/src $B/commander/program.lm2; done
for n in unit mix commander; do for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $W/base/$n/$f) <(tail -n +3 $W/bs/$n/$f) && echo "$n $f same as 229" || echo "$n $f differs by $(diff <(tail -n +3 $W/base/$n/$f) <(tail -n +3 $W/bs/$n/$f) | grep -c '^[<>]')"; done; done
rm -rf $B /tmp/k3-speed-bsc-tree /tmp/k3-speed-bs-tree /tmp/k3-coder-fast-speed-bsc /tmp/k3-coder-fast-speed-bs

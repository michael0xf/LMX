# the Commander (opus's ready sources) by 230 and by tg6: instructions, seconds, greatest resident set, three runs in turn
W=/tmp/k3-speed-cq-$$; rm -rf "${W:?}"; ulimit -s 524288; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; C=/tmp/k3-opus-cmdq/c
ha=$(sha256sum /home/mtk/k3-tool-230/lmx.c | cut -c1-12); hb=$(sha256sum /tmp/k3-coder-fast-tg6/generations/tool-gcc/lmx.c | cut -c1-12); echo "tools: A lmx.c $ha, B lmx.c $hb"; [ "$ha" != "$hb" ] || { echo "the two tools are the same: stopped"; exit 1; }
for k in 230 231; do [ $k = 230 ] && G=/home/mtk/k3-tool-230 || G=/tmp/k3-coder-fast-tg6/generations/tool-gcc; mkdir -p $W/$k; cp $G/lmx.c $G/lmx.build $W/$k/; [ -f $G/lmx.lmx ] && cp $G/lmx.lmx $W/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1; done
for r in 1 2 3; do for k in 230 231; do mkdir -p $W/$k/o$r; cd $W/$k/o$r; $P stat -x, -e instructions:u -o s /usr/bin/time -f "%e %U %M" -o t ../lmx $C/recipe.lm2 $C/src $C/program.lm2 . >run.out 2>&1; rc=$?; echo "$k run $r exit $rc $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' s) wall,user s,KiB $(tail -1 t)"; done; done
cmp <(tail -n +3 $W/230/o1/lmx.c) <(tail -n +3 $W/231/o1/lmx.c) && echo "lmx.c same" || echo "lmx.c differs by $(diff <(tail -n +3 $W/230/o1/lmx.c) <(tail -n +3 $W/231/o1/lmx.c) | grep -c '^[<>]') lines"
rm -rf $W; uptime

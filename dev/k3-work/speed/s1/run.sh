# the start of the tool with builder S1 (sonnets1) beside graph2x (tg2): instructions by method, and the arena's live bytes at the peak by askers
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/account; W=/tmp/k3-speed-s1-$$; rm -rf "${W:?}"; ulimit -s 524288
for k in tg2 sonnets1; do mkdir -p $W/$k; cp /tmp/k3-coder-fast-$k/generations/b/3/lmx.c /tmp/k3-coder-fast-$k/generations/b/3/lmx.lmx /tmp/k3-coder-fast-$k/generations/b/3/lmx.build $W/$k/
  /usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1
  cd $W/$k; valgrind --tool=callgrind --callgrind-out-file=cg.out ./lmx >run.out 2>vg.err; echo "== $k callgrind exit $? total $(grep -o 'Collected : [0-9]*' vg.err | awk '{print $3}')"
  echo "-- self"; callgrind_annotate cg.out | sed -n '/file:function/,+13p' | tail -12 | sed -E 's/ [^ ]*lmx\.c:/ /; s/_[0-9a-f]{16}//; s/ \[[^]]*\]//' | cut -c1-120
  echo "-- with callees"; callgrind_annotate --inclusive=yes cg.out | sed -n '/file:function/,+40p' | tail -38 | sed -E 's/ [^ ]*lmx\.c:/ /; s/_[0-9a-f]{16}//; s/ \[[^]]*\]//' | cut -c1-130
  cp lmx.c lmx-h.c; python3 -I $D/patch.py lmx-h.c >/dev/null && /usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx-h.c $D/acc.c -latomic -lm && { echo "-- arenas at the peak"; AC_PEAK=1 ./lmx 2>&1 | grep -E "peak of asked|released"; python3 -I $D/report.py $W/$k lmx | sed -n '/^== kinds/,$p;/^askers/,+12p' | cut -c1-200; }
done
rm -rf $W

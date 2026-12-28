# why the kernel's unit costs more on 229: a = tool 228 on text 228, b = tool 229 on text 228, c = tool 229 on text 229; instructions, and by method (perf samples)
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; P=/usr/lib/linux-tools/5.15.0-217-generic/perf
parts="lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md"
for k in u228 u229; do T=/tmp/k3-speed-$k-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-$k; mkdir -p $T
  if [ $k = u228 ]; then git -c safe.directory='*' -C $R archive 6a9eb0ed1 $parts | tar -x -C $T; else (cd /mnt/c/Nyasha_Planet/worktrees/join229 && tar -c $parts) | tar -x -C $T; fi
  bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-$k $T /home/mtk/k3-tool data_rows callback >/dev/null 2>&1
  L=/tmp/k3-coder-fast-speed-$k/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; echo "$k $(grep -oE 'GENERATIONS [A-Z]+' $L)"
  G=/tmp/k3-coder-fast-speed-$k/generations/b/3; mkdir -p /tmp/k3-speed-$k-tool; cp $G/lmx.c $G/lmx.lmx $G/lmx.build /tmp/k3-speed-$k-tool/
  /usr/bin/gcc -O1 -g -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o /tmp/k3-speed-$k-tool/lmx /tmp/k3-speed-$k-tool/lmx.c -latomic -lm || exit 1; done
for c in a:u228:u228 b:u229:u228 c:u229:u229; do IFS=: read n tool src <<<"$c"; S=/tmp/k3-speed-$src-tree/lmx-dev/kernel-3; W=/tmp/k3-speed-un-$n; rm -rf $W; mkdir -p $W; cd $W
  $P stat -x, -e instructions:u -o stat /tmp/k3-speed-$tool-tool/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1; echo "$n (tool $tool, text $src) exit $? $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' stat)"
  $P record -q -e instructions:u -c 20000003 -o p /tmp/k3-speed-$tool-tool/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1
  $P report -i p --no-children -g none -F period,sym 2>/dev/null | grep -v '^#' | awk 'NF>=3{s=$NF; sub(/_[0-9a-f]{16}$/,"",s); v[s]+=$1} END{for(s in v) print v[s], s}' > /tmp/k3-speed-un-$n.tsv; done
for s in u228 u229; do K=/tmp/k3-speed-$s-tree/lmx-dev/kernel-3/kernel; echo "text $s: $(cat $K/*.lm2 | wc -l) lines of kernel, lmx.lmx of its tool $(stat -c %s /tmp/k3-speed-$s-tool/lmx.lmx) bytes"; done
python3 -I - <<'PY'
def load(n):
    d = {}
    for line in open("/tmp/k3-speed-un-%s.tsv" % n):
        v, s = line.split(None, 1); d[s.strip()] = int(v)
    return d
a, b, c = load("a"), load("b"), load("c")
for title, x, y in (("the translator grew (b - a, same text)", a, b), ("the text grew (c - b, same tool)", b, c)):
    print("==", title, "total %.2f G" % ((sum(y.values()) - sum(x.values())) * 1 / 1e9))
    for s in sorted(set(x) | set(y), key=lambda s: -(y.get(s, 0) - x.get(s, 0)))[:10]:
        print("%8.2f G  %6.2f -> %6.2f  %s" % ((y.get(s, 0) - x.get(s, 0)) / 1e9, x.get(s, 0) / 1e9, y.get(s, 0) / 1e9, s))
PY
rm -rf /tmp/k3-speed-u228-tree /tmp/k3-speed-u229-tree /tmp/k3-speed-u228-tool /tmp/k3-speed-u229-tool /tmp/k3-speed-un-* /tmp/k3-coder-fast-speed-u228 /tmp/k3-coder-fast-speed-u229

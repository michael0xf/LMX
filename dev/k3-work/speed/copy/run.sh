# mac-haiku's make_threads (100 Threads made) on Linux over 230 (be5e0b91d), the product built gcc -O1 -g, counted by callgrind: where the copy goes
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; W=/tmp/k3-speed-copy; rm -rf "${W:?}"; mkdir -p $W/tree $W/src $W/out
git -c safe.directory='*' -C $R archive be5e0b91d lmx-dev/kernel-3 lmx-dev/libraries tools third_party | tar -x -C $W/tree
sed 's/c\.clock_gettime_nsec_np(c\.CLOCK_THREAD_CPUTIME_ID)/0/g' $R/dev/k3-work/mac-haiku/copy-frames/count/make_threads.lm2 > $W/src/make_threads.lm2
P=$(LMX_REPO=$W/tree sh $R/tools/lmx_dev/prepare_program.sh /home/mtk/k3-tool/lmx 2>$W/pp.note) || { tail -3 $W/pp.note; exit 1; }
LMX_PREPARE=$P sh $R/tools/lmx_dev/prepare_case.sh $W/tree/lmx-dev/kernel-3 $W/case $W/src/make_threads.lm2 'MakeThreads\turn' > $W/prep.out 2>&1 || { tail -5 $W/prep.out; exit 1; }
/home/mtk/k3-tool/lmx $W/case/recipe.lm2 $W/case $W/case/program.lm2 $W/out > $W/tool.out 2>&1 || { tail -5 $W/tool.out; exit 1; }
. $R/tools/lmx_dev/target_row.sh; lmx_target /home/mtk/k3-tool/lmx.build /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
/usr/bin/gcc -O1 -g -w $(printf '%s' "$CFLAGS" | sed 's/-Werror//g') -o $W/out/lmx $W/out/lmx.c $LMX_CSOURCES $LIBS -latomic -lm > $W/cc.out 2>&1 || { tail -5 $W/cc.out; exit 1; }
cd $W/out; ./lmx > run.out 2>&1; echo "product exit $? $(tail -1 run.out)"
valgrind --tool=callgrind --compress-strings=no --compress-pos=no --max-stackframe=10000000 --callgrind-out-file=$W/cg ./lmx > vg.out 2>&1; echo "callgrind exit $?"
python3 -I $R/dev/k3-work/speed/startcount/calls.py $W/cg 2>/dev/null | head -1
python3 -I - $W/cg <<'PY'
import sys, re, collections
self_cost = collections.Counter(); calls = collections.Counter(); edge = collections.Counter(); fn = t = None; n = None
for line in open(sys.argv[1], errors="replace"):
    line = line.rstrip("\n")
    if line.startswith("fn="): fn = line[3:]
    elif line.startswith("cfn="): t = line[4:]
    elif line.startswith("calls="): n = int(line[6:].split()[0]); calls[t] += n
    elif line[:1] and (line[0].isdigit() or line[0] in "+-*"):
        c = int(line.split()[1])
        if n is not None: edge[(fn, t)] += c; n = None
        else: self_cost[fn] += c
def short(x): return re.sub(r"_[0-9a-f]{16}", "", x)[2:] if x.startswith("l_") else x
incl = collections.Counter(self_cost)
for (a, b), c in edge.items():
    if a != b: incl[a] += c
print("-- self (M instructions, calls)"); [print("%8.1f %10d  %s" % (v / 1e6, calls[k], short(k))) for k, v in self_cost.most_common(14)]
print("-- inclusive, copy and names"); [print("%8.1f %10d  %s" % (v / 1e6, calls[k], short(k))) for k, v in sorted(incl.items(), key=lambda kv: -kv[1]) if re.search("Transfer|Copy|copy|sys_thread|Sys_|Thread|Exchange", k or "")][:18]
PY
cp $W/cg /tmp/k3-speed-copy.callgrind; rm -rf $W

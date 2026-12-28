# the start alone: the shared tool (its C, gcc -O1 -g) with no arguments (exit 2), counted by callgrind; time and memory without it
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; W=/tmp/k3-speed-st230; rm -rf "${W:?}"; mkdir -p $W/tool; cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/tool/
cat /home/mtk/k3-tool/COMMIT
/usr/bin/gcc -O1 -g -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
cd $W; /usr/bin/time -f "exit %x, %e s, %U user %S sys, %M KiB, %w+%c switches, faults %R" ./tool/lmx > out 2>&1; grep -E "exit|KiB" out
valgrind --tool=callgrind --compress-strings=no --compress-pos=no --max-stackframe=10000000 --main-stacksize=524288000 --callgrind-out-file=$W/cg ./tool/lmx > vg 2>&1; echo "callgrind $?"
python3 -I $R/dev/k3-work/speed/startcount/calls.py $W/cg | head -1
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
total = sum(self_cost.values()); print("total %.2f G" % (total / 1e9))
print("-- self (M, %, calls)"); [print("%8.1f %5.1f%% %10d  %s" % (v / 1e6, 100 * v / total, calls[k], short(k))) for k, v in self_cost.most_common(22)]
incl = collections.Counter(self_cost)
for (a, b), c in edge.items():
    if a != b: incl[a] += c
print("-- inclusive (parts of the start)"); [print("%8.1f %5.1f%%  %s" % (v / 1e6, 100 * v / total, short(k))) for k, v in sorted(incl.items(), key=lambda kv: -kv[1]) if re.search("Stub_|L1Graph|Reader_arena_source|Builder_arena_root|NativeRows|names_reserve|collect|Collection|Settl|settle|Thread_arena|Transfer|Operator|Splice", k or "")][:20]
PY
cp $W/cg /tmp/k3-speed-st230.callgrind; rm -rf $W

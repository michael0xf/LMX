# who asks malloc while the tool of 229 translates the unit of 229: perf samples of instructions, the frames above _int_malloc
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; T=/tmp/k3-speed-mm-tree; W=/tmp/k3-speed-mm; rm -rf "${T:?}" "${W:?}"; mkdir -p $T $W/tool $W/out
git -c safe.directory='*' -C $R archive 96304a03b lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md | tar -x -C $T
cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/tool/
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
S=$T/lmx-dev/kernel-3; cd $W/out; $P record -q -e instructions:u -c 20000003 --user-callchains -g -o p $W/tool/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1
$P script -i p -F ip,sym 2>/dev/null | python3 -I -c '
import sys, re, collections
frames, c, total, alls = [], collections.Counter(), 0, 0
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)
for line in sys.stdin:
    if not line.strip():
        if frames:
            alls += 1
            if "malloc" in frames[0] or "free" in frames[0]:
                total += 1
                who = [short(f) for f in frames[1:] if f.startswith("l_")][:2]
                c[" < ".join(who) or short(frames[1]) if len(frames) > 1 else "?"] += 1
        frames = []
    elif line[0] in " \t":
        p = line.split()
        if len(p) > 1: frames.append(p[1].split("+")[0])
print("samples %d, in malloc/free %d (%.1f G of %.1f G)" % (alls, total, total * 0.02, alls * 0.02))
for k, v in c.most_common(12): print("%6.2f G  %s" % (v * 0.02, k))
'
rm -rf $T $W

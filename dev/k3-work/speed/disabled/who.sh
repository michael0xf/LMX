# the Commander's translation by the shared tool of 230: self and with callees, instructions; and who asks the three largest
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; W=/tmp/k3-speed-c230; rm -rf "${W:?}"; mkdir -p $W/tool $W/stand $W/src $W/tcc $W/out
R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $W/tcc/tcc; chmod +x $W/tcc/tcc; export PATH=$W/tcc:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/tool/; cat /home/mtk/k3-tool/COMMIT
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
(cd $R && git archive d52cb02c7) | tar -x -C $W/src
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $W/stand/lmx; chmod +x $W/stand/lmx
STAGE=$W/c; export STAGE; mkdir -p $STAGE; (cd $W/src && sh docs/com.mtk.map/lmx_commander/native/build.sh $W/stand/lmx $STAGE/build) >$STAGE/log 2>&1
cd $W/out
$P record -q -e instructions:u -c 20000003 --user-callchains -g -o p $W/tool/lmx $STAGE/recipe.lm2 $STAGE/src $STAGE/program.lm2 . >run.out 2>&1
$P script -i p -F ip,sym 2>/dev/null | python3 -I -c '
import sys, re, collections
frames, c, total, alls = [], collections.Counter(), 0, 0
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)[2:]
for line in sys.stdin:
    if not line.strip():
        if frames:
            alls += 1
            hit = [k for k, f in enumerate(frames[:3]) if "disabled" in f]
            if hit:
                total += 1; up = [short(f) for f in frames[hit[-1] + 1:] if "disabled" not in f][:3]; c[" < ".join(up)] += 1
        frames = []
    elif line[0] in " \t":
        p = line.split()
        if len(p) > 1: frames.append(p[1].split("+")[0])
print("samples %d, under disabled %d (%.1f %%)" % (alls, total, 100.0 * total / max(alls, 1))); [print("%5.1f %% %s" % (100.0 * v / max(total, 1), k)) for k, v in c.most_common(8)]'
rm -rf $W

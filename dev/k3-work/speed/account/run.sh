# THE GUARD: the live arena memory of a tool after its start, by kind. run.sh TOOLFOLDER [small|unit TREE]   (lmx.c, lmx.lmx, lmx.build in TOOLFOLDER)
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/account; G=${1:?tool folder}; W=/tmp/k3-speed-acc-$$; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W/src $W/out
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/; python3 -I $D/patch.py $W/lmx.c || exit 1
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c $D/acc.c -latomic -lm || exit 1
cd $W; /usr/bin/time -f "exit %x, %M KiB resident" ./lmx 2>&1 | grep -E "counts|resident|released|owned byte|most repeated"
python3 -I $D/spell.py $W $W/lmx; python3 -I $D/report.py $W $W/lmx | grep -A20 "^live\|== kinds" | grep -E "^live|MB$|== kinds"
if [ "$2" = small ]; then printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > src/recipe.lm2
  cd out && /usr/bin/time -f "small translation exit %x, %M KiB" ../lmx ../src/recipe.lm2 ../src ../src/program.lm2 . 2>&1 | grep -E "counts|translation exit"; fi
if [ "$2" = peak ]; then S=$3/lmx-dev/kernel-3; cd out && AC_PEAK=1 /usr/bin/time -f "unit translation exit %x, %M KiB resident" ../lmx $S/recipe.lm2 $S $S/tool-program.lm2 . 2>&1 | grep -E "counts|translation exit|peak of asked"; python3 -I $D/report.py $W/out $W/lmx | grep -B0 -A30 "^live\|== kinds\|^askers"; fi
if [ "$2" = unit ]; then S=$3/lmx-dev/kernel-3; cd out && /usr/bin/time -f "unit translation exit %x, %M KiB" ../lmx $S/recipe.lm2 $S $S/tool-program.lm2 . 2>&1 | grep -E "counts|translation exit|released"; fi
# the five limits of docs/DECISIONS.md#memory-limits that one run can judge (the Commander at rest is judged on its own build, not here)
SRC=$(stat -c %s $G/lmx.lmx); BIN=$(stat -c %s $W/lmx)
python3 -I - "$SRC" "$BIN" $W <<'PY'
import sys
src, binary = int(sys.argv[1]), int(sys.argv[2]); W = sys.argv[3]
rows = [l.split("\t") for l in open(W + "/acc.tsv").read().split("\n")[1:] if l]
live = sum(int(r[1]) + int(r[2]) + int(r[3]) * 24 for r in rows if r[4] == "0")
print("limit 3: graph %.1f MB live for %.1f MB of its source text (lmx.lmx): %.1f bytes a byte, limit 4" % (live / 1e6, src / 1e6, live / src))
print("the tool's own file %.1f MB (built with -g)" % (binary / 1e6))
PY
rm -rf $W

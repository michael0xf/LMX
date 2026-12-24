# prove.sh NAME: three generations of dev/k3-work/texts over main, and the C and text of main by main's own tool and by the new one
N=$1; cd /Users/mtk0xf/nyahska_planet/git/LMX; R=$PWD; S=$PWD/build/texts; W="python3 $R/dev/k3-work/texts/window/window.py run"; TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
B=$(cut -c1-9 "${TEXTS_FOLDER:-dev/k3-work/texts}/BASE"); M=$S/main-$B; D=$S/$N; rm -rf $D; mkdir -p $D/after
one() { ( cd "$2" && $W --jobs 1 --minutes 1 --mib 320 "texts: main, $3" -- "$1" $M/src/recipe.lm2 $M/src $M/src/tool-program.lm2 "$2" > run.out 2>&1 ); }
if [ ! -s $M/before/lmx.c ]; then ( rm -rf $M; mkdir -p $M/src $M/t $M/before; git archive $B lmx-dev/kernel-3 | tar -x -C $M && mv $M/lmx-dev/kernel-3/* $M/src/; mkdir -p $M/seed; cp seed/linux/lmx.lmx $M/seed/lmx.lmx; $TCC -pthread -D_GNU_SOURCE -o $M/seed/lmx seed/linux/lmx.c; one $M/seed/lmx $M/t "its own tool"; $TCC -pthread -D_GNU_SOURCE -o $M/t/lmx $M/t/lmx.c && one $M/t/lmx $M/before "by its own tool" ) & fi
$W --jobs 1 --minutes 3 --mib 350 "texts: generations, $N" -- sh dev/k3-work/texts/texts_generations.sh $D/gen > $D/gen.out 2>&1
grep -- '---\|===\|: C \|refus\|^in \|no C\|not built\|error' $D/gen.out | head -20
[ -x $D/gen/3/lmx ] || { sed -n '1,25p' $D/gen.out | cut -c1-220; wait; exit 1; }
one $D/gen/3/lmx $D/after "by the tool of $N"; wait
shasum -a 256 $M/before/lmx.c $D/after/lmx.c | cut -c1-16
# the second line of the C ends with the sign of the kernel that wrote it: another kernel has another
unsigned() { LC_ALL=C sed '2s/ [0-9a-f]* \*\/$/ *\//' "$1" > "$1.unsigned"; }
unsigned $M/before/lmx.c; unsigned $D/after/lmx.c
cmp $M/before/lmx.c.unsigned $D/after/lmx.c.unsigned && cmp $M/before/lmx.lmx $D/after/lmx.lmx && echo "MAIN: THE SAME C AND TEXT" || echo "MAIN: NOT THE SAME, OR NOT COMPARED"

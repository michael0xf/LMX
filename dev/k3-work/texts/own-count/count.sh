# count208.sh NAME: the second count of the whole table by the files of main: tool of the second step, one program a row, two at once
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2; N=$1; C=$PWD/build/texts/$N; S=$PWD/build/texts/mc
mkdir -p $C/k $C/on $C/one || exit 2
cp -R lmx-dev/kernel-3/kernel lmx-dev/kernel-3/tests $C/k/
git log -1 --format='%h %s' -- lmx-dev/kernel-3/kernel > $C/BASE
[ -x $S/$N-2/lmx ] || { sh $S/mk.sh $S/tc1/lmx $N-1 $C/k | tail -1; sh $S/mk.sh $S/$N-1/lmx $N-2 $C/k | tail -1; }
grep -v '^#' tools/lmx_dev/acceptance_cases.tsv | awk -F'\t' '$3!="-" && $4!~/^refused/ {print $1"\t"$2}' > $C/table
cut -f1 $C/table > $C/cases
sed "s#D=\$W/on/\$3#D=$C/on/\$3#" $S/ownrun.sh > $C/run.sh
cat > $C/one.sh <<'X'
# a case of a library or of programs/ brings files of its own beside it: it is laid in a folder of its own, so that no other program sees them
cd /Users/mtk0xf/nyahska_planet/git/LMX; C=$1; T=$2; c=$3; K=$C/k; L=
if grep "^$c	" $C/table | cut -f2 | grep -q '/'; then K=$C/on/$c.k; L=$K; mkdir -p $K; cp -R $C/k/kernel $K/; mkdir $K/tests; cp lmx-dev/kernel-3/tests/* $K/tests/ 2>/dev/null; fi
made=$(python3 dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); G=$(printf "%s\n" "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
if [ -z "$G" ]; then echo "$c not made: $(printf "%s\n" "$made" | cut -c1-150)" > $C/one/$c; else
sh build/texts/run208.sh $C $T $K $c $G > $C/one/$c 2>&1; fi
rm -f "$K/tests/own_$c.lm2" "$K/tests/own_$c.sources"; rm -rf "${C:?}/on/${c:?}"; [ -n "$L" ] && rm -rf "${C:?}/on/${c:?}.k"; exit 0
X
xargs -P ${3:-2} -I{} sh $C/one.sh $C $S/$N-2/lmx {} < ${2:-$C/cases}
cat $C/one/* > $C/RESULT.txt; wc -l < $C/RESULT.txt

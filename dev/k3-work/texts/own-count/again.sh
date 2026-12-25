# again208.sh LIST SECONDS: rows of the count once more, each in a folder of its own that has no other file with the case's module; the answer in N208/again
cd /Users/mtk0xf/nyahska_planet/git/LMX; C=$PWD/build/texts/N208; A=$C/again; mkdir -p $A; sed "s#alarm shift; exec @ARGV' 60 ./lmx#alarm shift; exec @ARGV' $2 ./lmx#" build/texts/run208.sh > build/texts/run208a.sh
for c in $(cat $1); do K=$C/on/$c.a; mkdir -p $K/tests; cp -R $C/k/kernel $K/; cp lmx-dev/kernel-3/tests/* $K/tests/ 2>/dev/null
f=$(grep "^$c	" $C/table | cut -f2); m=$(grep "^$c	" tools/lmx_dev/acceptance_cases.tsv | cut -f3 | sed 's/\\.*//')
for r in $(grep -l "^$m:\|^    $m:" $K/tests/*.lm2); do [ "$(basename $r)" = "$(basename $f)" ] || rm -f "$r"; done
G=$(python3 dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1 | sed 's/.* //; s/.run$//')
sh build/texts/run208a.sh $C $PWD/build/texts/mc/N208-2/lmx $K $c $G > $A/$c 2>&1; rm -rf "${C:?}/on/${c:?}" "${C:?}/on/${c:?}.a"; done

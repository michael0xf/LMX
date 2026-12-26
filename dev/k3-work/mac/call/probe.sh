# the current answers of the translator of kernel 220 to the forms of a call: one translation by the seed tool makes a tool of 220
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
T=build/mac/t220; R=$PWD; TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
rm -rf $T && mkdir -p $T/seed $T/3 $T/sources && $TCC -pthread -D_GNU_SOURCE -o $T/seed/lmx seed/linux/lmx.c && cp seed/linux/lmx.lmx seed/linux/lmx.c seed/linux/lmx.build $T/seed/ || exit 1
git archive 700447ced0 lmx-dev/kernel-3 | tar -x -C $T/sources --strip-components=2
K=$R/$T/sources
( cd $T/3 && $R/$T/seed/lmx $K/recipe.lm2 $K $K/tool-program.lm2 . > out 2>&1 ) && $TCC -pthread -D_GNU_SOURCE -o $T/3/lmx $T/3/lmx.c && cp seed/linux/lmx.build $T/3/ || exit 1
cp dev/k3-work/mac/call/call_*.lm2 $T/sources/tests/
sh dev/k3-work/mac/mac_acceptance.sh $T build/mac/accc --table dev/k3-work/mac/call/probe.tsv --jobs 1 $(cut -f1 dev/k3-work/mac/call/probe.tsv) | grep '| ' | cut -c1-240

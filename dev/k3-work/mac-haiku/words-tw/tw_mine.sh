# tw_mine.sh: a copy of build/texts/tw.sh by mac-haiku (27 December 2026). Only the base folder differs: build/mac-haiku/tw holds the
# tool folder (c5) and the twins (k226/programs), so that nothing is written into mac-opus's folders (the original writes its work
# folder under build/texts/mc and takes the twin from there). The commands are otherwise the same. Usage, from the repository root:
#   sh dev/k3-work/mac-haiku/words-tw/tw_mine.sh TOOL FOLDER CASE
# TOOL FOLDER CASE: a program with its own driver at the root, built as a product and run; its exit is the answer
R=/Users/mtk0xf/nyahska_planet/git/LMX; W=$R/build/mac-haiku/tw; d=$W/w/tw_$3; rm -rf "/Users/mtk0xf/nyahska_planet/git/LMX/build/mac-haiku/tw/w/tw_${3:?}"; mkdir -p $d/src $d/p
python3 -B dev/k3-work/mac-haiku/words-tw/strip_root_lines.py $W/$2/programs/$3.lm2 $d/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2
$W/$1/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/p > $d/log 2>&1 < /dev/null || { echo "$3: refused $(grep -v 'every method\|kernel of the graph\|another kernel' $d/log | tail -3 | tr '\n' ';' | cut -c1-260)"; exit; }
(cd $d/p && clang -std=gnu99 -O0 -w -o lmx lmx.c -lpthread -lm 2>&1 | head -3 | cut -c1-200; perl -e 'alarm 40; exec @ARGV' ./lmx > out 2>&1 < /dev/null; echo "$3: exit $? $(tail -2 out | tr '\n' ' ' | cut -c1-220)")

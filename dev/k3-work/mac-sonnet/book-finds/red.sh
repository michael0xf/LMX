# sh red.sh TOOL KERNELFOLDER (WAY=long: the interpreter from the folder; else from the tool). Tests from $TESTS, pairs name:Module from $PAIRS.
# the two book-finds tests by the tool given ($1), the kernel folder $2 (its interpreter is the tool's: the short way)
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
cd "$ROOT" || exit 2
T=$1; K=$2; O=${OUT:-build/mac-haiku/red}; P=$ROOT/build/texts/mc/ptools
rm -rf $O; mkdir -p $O/k; cp -R $K/. $O/k/; cp ${TESTS:-dev/k3-work/mac-sonnet/book-finds/kernel-3/tests}/*.lm2 $O/k/tests/
PAIRS=${PAIRS:-"interpreter_store_table:InterpreterStoreTable interpreter_required:InterpreterRequired"}
for pair in $PAIRS; do
    set -- $(echo $pair | tr : " "); mkdir -p $O/$1/o
    LMX_CASE_WAY=${WAY:-short} LMX_DEV_TOOLS=$P sh $P/prepare_case.sh $O/k $O/$1/s $O/k/tests/$1.lm2 "$2\\run" > $O/$1/p 2>&1 || { echo "$1: not prepared"; continue; }
    ( cd $O/$1/o && $T ../s/recipe.lm2 ../s ../s/program.lm2 . > ../t 2>&1 && clang -std=gnu99 -O0 -w -o lmx lmx.c -lpthread -lm > ../cc 2>&1 && { ./lmx > ../r 2>&1; code=$?; echo "$2: failed case $code"; grep -v "^$" ../r | head -20 | cut -c1-200; } || { echo "$2 not built"; grep -v "bytes taken\|every\|C beside" ../t | head -3 | cut -c1-200; } )
done

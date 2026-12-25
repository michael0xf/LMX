# book-rows/interpreted.sh TOOL [NAME...]: each program of book-rows compiled into mac-opus's wrapper of the second count (texts' own_count.py) and its entry
# run by the interpreter; one line a program. TOOL is a tool of the second step of main. From the root of the checkout; build/texts/run208.sh and its ptools
# are texts'. Work in build/examples/bookint/, the lines in build/examples/bookint/RESULT.txt.
R=$PWD; T=$1; shift; H=${BOOK_ROWS:-$R/dev/k3-work/examples/book-rows}; C=$R/build/examples/bookint; rm -rf "$C"; mkdir -p "$C/on" "$C/one"
W=$C/wrap; mkdir -p $W/dev/k3-work/texts/own-count $W/tools/lmx_dev $W/lmx-dev/kernel-3/tests $W/lmx-dev/kernel-3/programs
cp dev/k3-work/texts/own-count/own_count.py $W/dev/k3-work/texts/own-count/
names=${*:-$(cat $H/NAMES)}
# one folder a program: own_count lays beside the wrapper every file of the case's folder that it leans on
for n in $names; do
    mkdir -p $W/lmx-dev/kernel-3/programs/$n; cp $H/lmx-dev/kernel-3/programs/book/$n.lm2 $W/lmx-dev/kernel-3/programs/$n/
    awk -F'\t' -v n=block_$n -v p=../programs/$n/$n.lm2 'BEGIN{OFS="\t"} $1==n {$2=p; print}' $H/ACCEPTANCE-ROWS.tsv >> $W/tools/lmx_dev/acceptance_cases.tsv
done
# texts' run208.sh gives 60 s to the translation and to the run: 600 here, a slow one is told from a refused one
sed "s#alarm shift; exec @ARGV' 60#alarm shift; exec @ARGV' 600#g" build/texts/run208.sh > $C/run208.sh
cat > $C/one.sh <<'X'
R=$1; C=$2; T=$3; n=$4; c=block_$n; K=$C/on/$n.k; mkdir -p $K/tests; cp -R $R/lmx-dev/kernel-3/kernel $K/
made=$(python3 -I $C/wrap/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); G=$(printf "%s\n" "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
if [ -z "$G" ]; then echo "$c not made: $(printf "%s\n" "$made" | cut -c1-150)" > $C/one/$n
else cd $R && sh $C/run208.sh $C $T $K $c $G > $C/one/$n 2>&1; fi
rm -rf "${C:?}/on/${n:?}.k" "${C:?}/on/${c:?}"
X
printf '%s\n' $names | xargs -P 2 -I{} sh $C/one.sh $R $C $T {}
cat $C/one/* > $C/RESULT.txt; rm -rf "$C/on" "$C/one" "$W"; wc -l < $C/RESULT.txt

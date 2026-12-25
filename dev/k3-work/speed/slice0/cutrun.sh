# cutrun.sh ACCEPTANCE TOOL_C OUT (in WSL): every product that count.py calls «own» is cut (the program's text alone, kernel_end 0,
# its root steps counted from there) and run beside the whole one, both built the same way; exit and output compared.
R=/mnt/c/Nyasha_Planet/LMX; A=$1; TC=$2; O=$3; mkdir -p $O
python3 -I $R/dev/k3-work/speed/slice0/count.py $A $TC $O/count.tsv
awk -F'\t' 'NR>1 {print $1}' $O/count.tsv > $O/own.txt; wc -l < $O/own.txt
cat > $O/one.sh <<'ONE'
R=/mnt/c/Nyasha_Planet/LMX; A=$1; O=$2; c=$3; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; ulimit -s 524288
P=$A/$c/product; W=$O/w/$c; mkdir -p $W/p0 $W/p1
say() { echo "$c $1" >> $O/result.txt; rm -rf $W; exit 0; }
N=$(grep -o 'kernel_end[)]* *= *[1-9][0-9]*U' $P/lmx.c | tail -n 1 | grep -o '[0-9]*U' | tr -d U)
python3 -I $R/dev/k3-work/helper/share0/cut.py $P/lmx.lmx $N $W/p1/lmx.lmx >/dev/null || say nocut
python3 -I $R/dev/k3-work/speed/slice0/cut_c.py $P/lmx.c $W/p1/lmx.c $N
cp $P/lmx.c $W/p0/lmx.c; cp $P/lmx.lmx $W/p0/lmx.lmx
for v in p0 p1; do
  $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$v/lmx $W/$v/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm >/dev/null 2>&1 || say "notbuilt-$v"
  mkdir -p $W/$v/out
  (cd $W/$v && env LMX_KERNEL_TEST_ROOT=$R LMX_KERNEL_TEST_MODULES=$R/lmx-dev/kernel-3 LMX_KERNEL_TEST_CASE=$c LMX_KERNEL_TEST_OUT=$W/$v/out timeout 60 ./lmx > run.out 2> run.err; echo $? > exit)
done
a=$(cat $W/p0/exit); b=$(cat $W/p1/exit)
[ "$a" = "$b" ] || say "DIFFERS exit whole $a cut $b $(tail -n 1 $W/p1/run.err | cut -c1-120)"
cmp -s $W/p0/run.out $W/p1/run.out || say "DIFFERS output (exit $a)"
say "same $a"
ONE
: > $O/result.txt
cat $O/own.txt | xargs -P 4 -I{} sh $O/one.sh $A $O {}
awk '{print $2}' $O/result.txt | sort | uniq -c
cp $O/result.txt $R/dev/k3-work/speed/slice0/result.txt
grep DIFFERS $O/result.txt | awk '{print $5, $6, $7, $8}' | sort | uniq -c

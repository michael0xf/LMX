# overlay.sh <tree> : lays my folder over a tree taken from HEAD
M=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/fifth
cp $M/kernel-3/kernel/*.lm2 $1/lmx-dev/kernel-3/kernel/
for f in $M/kernel-3/tests/*.lm2 $M/kernel-3/tests/*.tsv; do cp $f $1/lmx-dev/kernel-3/tests/; done

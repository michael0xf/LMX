# the table's first N rows both ways on one tree: one start a row, and --list; verdicts and products compared. both.sh N TAG [rows…]
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-tree-opus-j228b; TOOL=/tmp/k3-coder-fast-j228b/generations/b/3/lmx; N=$1; TAG=$2; shift 2
A=/tmp/k3-coder-speed-lr-$TAG-a; B=/tmp/k3-coder-speed-lr-$TAG-b; rm -rf "${A:?}" "${B:?}"
rows=${*:-$(grep -v '^#' $T/tools/lmx_dev/acceptance_cases.tsv | grep . | head -$N | cut -f1 | tr '\n' ' ')}
for k in a b; do [ $k = a ] && { O=$A; way=; } || { O=$B; way=--list; }
  s=$(date +%s); /usr/bin/time -f "$k: %e s wall, %U s user, %M KiB max" -o /tmp/k3-speed-lr-$TAG.$k.time bash $R/tools/lmx_dev/acceptance_by_tool_wsl.sh $T $TOOL $O --jobs 8 $way --table $T/tools/lmx_dev/acceptance_cases.tsv $rows > /tmp/k3-speed-lr-$TAG.$k.log 2>&1
  echo "== $k exit $? $(cat /tmp/k3-speed-lr-$TAG.$k.time)"; grep -E "^=== " /tmp/k3-speed-lr-$TAG.$k.log | tail -4 | cut -c1-200; done
echo "verdict lines that differ: $(diff <(grep -v '^#' $A/results.tsv) <(grep -v '^#' $B/results.tsv) | grep -c '^[<>]')"; diff <(grep -v '^#' $A/results.tsv) <(grep -v '^#' $B/results.tsv) | head -12 | cut -c1-200
same=0; diff=0; for d in $A/*/; do n=$(basename $d); for f in product/lmx.c product/lmx.lmx; do if [ -f $d$f ] || [ -f $B/$n/$f ]; then if cmp -s <(sed "s#$A#OUT#g" $d$f) <(sed "s#$B#OUT#g" $B/$n/$f); then same=$((same+1)); else diff=$((diff+1)); echo "differs: $n $f"; fi; fi; done; done | head -20
for d in $A/*/; do n=$(basename $d); for f in product/lmx.c product/lmx.lmx; do [ -f $d$f ] || [ -f $B/$n/$f ] || continue; cmp -s <(sed "s#$A#OUT#g" $d$f) <(sed "s#$B#OUT#g" $B/$n/$f) && echo same || echo differ; done; done | sort | uniq -c

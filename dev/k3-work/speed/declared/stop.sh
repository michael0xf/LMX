# keeps the rows done of the check build's table, then stops that run (its own processes only, told by its folders)
O=/tmp/k3-coder-speed-dckacc; D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/declared
cat $O/*/result.tsv | sort > $D/done-rows.tsv; echo "rows kept: $(wc -l < $D/done-rows.tsv), not PASS: $(grep -vc "$(printf '\tPASS')\$" $D/done-rows.tsv)"
echo "outputs that say a kept answer differs (pair prints its source): $(grep -l 'kept answer differs: declared' $O/*/tool.out $O/*/run.out 2>/dev/null | tr '\n' ' ')"
mine() { ps -eo pid,args | grep -E 'k3-coder-speed-dckacc|k3-speed-dck-tree' | grep -v -E 'grep|stop\.sh' | awk '{print $1}'; }
for p in $(mine); do kill $p 2>/dev/null; done; sleep 3; for p in $(mine); do kill -9 $p 2>/dev/null; done; sleep 2
echo "left of the run: $(mine | wc -l)"; tail -4 /tmp/k3-room/log | cut -c1-120

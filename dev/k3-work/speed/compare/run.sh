# the comparing build: generations from the given tool, then the count of comparisons in the C of product 3. run.sh NAME TREE TOOLFOLDER
N=${1:?name}; T=$2; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T $3 data_rows callback > /tmp/k3-speed-$N-check.log 2>&1; grep -m3 -i "already" /tmp/k3-speed-$N-check.log
L=/tmp/k3-coder-fast-$N/log; i=0; while [ $i -lt 900 ] && ! grep -q FAST-DONE $L 2>/dev/null; do sleep 10; i=$((i+1)); done
grep -E "^--- product|GENERATIONS|=== [0-9]+ of|place differs|refus|rror" $L | head -20 | cut -c1-250
G=/tmp/k3-coder-fast-$N/generations/b; for g in 2 3; do [ -f $G/$g/lmx.c ] && echo "product $g: comparisons written in its C: $(grep -o 'l_Records_owner_place_to_ref_same_[0-9a-f]*(' $G/$g/lmx.c | wc -l)"; done

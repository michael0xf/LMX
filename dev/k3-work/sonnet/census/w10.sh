# w.sh N cases...: my tree (made by k3_work), the row call of my folder taken back (it waits for takes), generations and the cases
N=$1; shift; T=/tmp/k3-work-sonnet-$N; C=/mnt/c/Nyasha_Planet/LMX
mkdir -p $T/third_party/lmx_c99_compact/vendor; cp -r $C/third_party/sljit $T/third_party/; cp -r $C/lmx-dev/libraries $T/lmx-dev/; cp -r $C/third_party/lmx_c99_compact/vendor/decnumber $T/third_party/lmx_c99_compact/vendor/
cp -r $C/dev/k3-work/sonnet/kernel-3/. $T/lmx-dev/kernel-3/
# my own new rows of the table, appended where the tree does not have them yet
while IFS= read -r row; do grep -q "^${row%%	*}	" $T/tools/lmx_dev/acceptance_cases.tsv || printf "%s\n" "$row" >> $T/tools/lmx_dev/acceptance_cases.tsv; done < $C/dev/k3-work/sonnet/ACCEPTANCE-ROWS.tsv
F=/tmp/k3-coder-fast-sonnet$N; mkdir -p $F
FAST_GO=1 bash $T/tools/lmx_dev/fast_check_wsl.sh sonnet$N $T - "$@" > $F/log 2>&1
grep -E "GENERATIONS|PASS|FAIL|REFUSED|^===|not written|rror" $F/log | head -20 | cut -c1-200

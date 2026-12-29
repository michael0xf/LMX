S=$(cd "$(dirname "$0")" && pwd)
XFLAGS=-g LM_WHO=1 bash $S/tr.sh ${1:-/tmp/k3-coder-fast-sonnets232/generations/b/3} who /tmp/k3-tree-sonnet-s232 2>&1 | grep -a "exit\|traced\|patched\|error:" | head -6 | cut -c1-200
P=/tmp/k3-coder-sonnet-tr-who; R=$P/out/run.txt
awk '/^APPEND/ {buf=""} {buf=buf $0 "\n"} END {printf "%s", buf}' $R | grep -a "^WHO\|^NAMES\|^CHAIN" > $P/who.txt
grep -a -c "^WHO" $P/who.txt; grep -a "^NAMES" $P/who.txt
python3 -I $S/sym.py $P/lmx $P/who.txt | cut -c1-320

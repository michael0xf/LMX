B=/tmp/k3-fifth-whole
cd $B
half=$1
free -m | sed -n 2p; uptime
awk -F'\t' '$1 !~ /^#/ && NF >= 3 {print $1}' tools/lmx_dev/acceptance_cases.tsv > /tmp/k3-fifth-whole/names
n=$(wc -l < /tmp/k3-fifth-whole/names)
if [ $half = 1 ]; then list=$(head -n $((n / 2)) /tmp/k3-fifth-whole/names); else list=$(tail -n +$((n / 2 + 1)) /tmp/k3-fifth-whole/names); fi
rm -rf /tmp/k3-coder-fifth-half$half
timeout 560 bash tools/lmx_dev/acceptance_by_tool_wsl.sh $B /tmp/k3-coder-fifth-whole/b/3/lmx /tmp/k3-coder-fifth-half$half --jobs 8 $list 2>&1 | grep -v "| PASS" | tail -40 | cut -c1-220
echo "done: $(cat /tmp/k3-coder-fifth-half$half/*/result.tsv 2>/dev/null | wc -l) of $(echo $list | wc -w)"
uptime

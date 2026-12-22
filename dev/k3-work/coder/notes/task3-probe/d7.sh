#!/bin/sh
# coder, task 3: the union over K parts. Build the probe copy once (from part 0's run of t6), then run the parts, four at a time; each
# part's report becomes the set of the cells it touched, and the report goes.
export LC_ALL=C
D=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/917004494066/scratchpad
S=/mnt/c/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
W=/tmp/k3-coder-seed/clean
B=/tmp/k3-coder-gate/tool/d6v0/probe
O=/tmp/k3-coder-gate/tool/d7
K=${1:?the parts}
[ -x "$B/lmx" ] || { echo "no probe binary"; exit 2; }
mkdir -p "$O" || exit 2
cat > "$O/one.sh" <<ONE
#!/bin/sh
k=\$1
P=$O/\$k
[ -f "$O/\$k.json" ] && exit 0
mkdir -p "\$P/out" || exit 2
K3=$W/lmx-dev/kernel-3
( cd $W && ulimit -v 6291456 && LMX_PROBE_PARTS=$K LMX_PROBE_PART=\$k LMX_PROBE_EXACT=0 LMX_PROBE_OUT="\$P/report.txt" timeout 600 $B/lmx "\$K3/recipe.lm2" "\$K3" "\$K3/tool-program.lm2" "\$P/out" > "\$P/run.out" 2> "\$P/run.err" )
code=\$?
same=differs
cmp -s "\$P/out/lmx.c" "$W/seed/linux/lmx.c" && same=seed
if [ \$code = 0 ] && [ \$same = seed ]
then
    shape=
    [ \$k = 0 ] && shape=shape
    python3 -B $D/d7_part.py "\$P/report.txt" "$O/\$k.json" \$shape > "$O/\$k.said" 2>&1 && rm -rf "\$P"
    echo "part \$k: \$(cat "$O/\$k.said")"
else
    echo "part \$k: exit \$code, the C \$same"
fi
ONE
echo "start $(date '+%H:%M:%S'), $K parts, available $(free -m | awk '/^Mem:/ {print $7}') MiB"
seq 0 $((K - 1)) | xargs -P ${2:-4} -I{} sh "$O/one.sh" {}
echo "parts read: $(ls "$O"/*.json | wc -l) of $K"
echo "######## done $(date '+%H:%M:%S')"

# opus' runW.sh with coder's tool beside: the tools as built (TinyCC), an empty source folder, the text without CR
export PATH=/usr/lib/linux-tools/5.15.0-217-generic:$PATH; B=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-web/books; W=/tmp/k3-speed-W; rm -rf "${W:?}"; mkdir -p $W/s; ulimit -s 524288
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/r.lm2; (tr -d '\r' < $B/s2499/04a.lm2; echo; echo 'Probe\run()') > $W/p.lm2
one() { mkdir $W/$1; perf stat -x, -e instructions:u -o $W/$1.perf $2 $W/r.lm2 $W/s $W/p.lm2 $W/$1 > $W/$1/out 2>&1 < /dev/null; echo "$1 exit $? $(awk -F, '/^[0-9]/{printf "%.1f G", $1/1e9}' $W/$1.perf)"; }
one t225d /tmp/k3-opus-t225d/lmx & one t226 /tmp/k3-opus-t226/lmx & wait
for k in t225d t226; do f=$W/$k/lmx.c; echo "$k lines $(wc -l < $f) definitions $(grep -c "^/\* definition " $f) bytes $(stat -c %s $f)"; grep -o "^/\*@\? definition [A-Za-z0-9_]*" $f | awk "{print \$NF}" | sed -E "s/_[0-9a-f]{16}$//" | sort > $W/$k.names; done
comm -13 $W/t225d.names $W/t226.names | sort -u > $W/new; grep -o "^/\*@\? definition [A-Za-z0-9_]*" /tmp/k3-opus-t225d/lmx.c | awk "{print \$NF}" | sed -E "s/_[0-9a-f]{16}$//" | sort -u > $W/tool225; echo "new in the output: $(wc -l < $W/new); of them already methods of the 225 tool: $(comm -12 $W/new $W/tool225 | wc -l)"; comm -12 $W/new $W/tool225 | head -12

rm -rf "${W:?}"

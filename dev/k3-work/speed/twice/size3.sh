# opus' runW.sh with coder's tool beside: the tools as built (TinyCC), an empty source folder, the text without CR
export PATH=/usr/lib/linux-tools/5.15.0-217-generic:$PATH; B=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-web/books; W=/tmp/k3-speed-W; rm -rf "${W:?}"; mkdir -p $W/s; ulimit -s 524288
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/r.lm2; (tr -d '\r' < $B/s2499/04a.lm2; echo; echo 'Probe\run()') > $W/p.lm2
one() { mkdir $W/$1; perf stat -x, -e instructions:u -o $W/$1.perf $2 $W/r.lm2 $W/s $W/p.lm2 $W/$1 > $W/$1/out 2>&1 < /dev/null; echo "$1 exit $? $(awk -F, '/^[0-9]/{printf "%.1f G", $1/1e9}' $W/$1.perf)"; }
one t225d /tmp/k3-opus-t225d/lmx & one t226 /tmp/k3-opus-t226/lmx & wait
python3 -I /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/twice/who.py $W/t225d/lmx.c $W/t226/lmx.c

rm -rf "${W:?}"

# the whole docs check on the ext4 clone /opt/apps/LMX (read only): a gcc -O1 runner with symbols, its input kept, then sampled
R=/mnt/c/Nyasha_Planet/LMX; I=$R/dev/k3-work/speed/interp; M=/tmp/k3-speed-docsprof; W=/opt/apps/LMX; ulimit -s 524288; export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "${M:?}"; mkdir -p $M/keep
printf '#!/bin/sh\nfor a; do shift; case $a in -B*|-Werror) ;; *) set -- "$@" "$a" ;; esac; done\nexec /usr/bin/gcc -O1 -g -no-pie -w "$@"\n' > $M/cc; chmod +x $M/cc
sed "s/1212/2560/g; s|^HERE=.*|HERE=$W/tools/lm3|; s|^REPO=.*|REPO=$W|" $W/tools/lm3/build.sh > $M/build.sh
TCC=$M/cc sh $M/build.sh /home/mtk/k3-tool/lmx $M/run >$M/log 2>&1 || { tail -5 $M/log; exit 1; }
printf '#!/bin/sh\ncat > %s/keep/in; w=$(sed -n 2p %s/keep/in); cp -r "$w" %s/keep/work; sed -i "s|$w|%s/keep/work|g" %s/keep/in; printf "\\n0\\n"\n' $M $M $M $M $M > $M/keep.sh; chmod +x $M/keep.sh
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0='*'
cd $W || { echo "no clone $W"; exit 1; }; git log -1 --format='clone at %h %ci'; ls tools/lm3/run_docs.py || exit 1
PRODUCT=$M/keep.sh python3 tools/lm3/run_docs.py >/dev/null 2>$M/k.err || { tail -3 $M/k.err; }
/usr/bin/time -f "lm3 (gcc -O1) user %U sys %S elapsed %e maxKiB %M" $M/run <$M/keep/in >$M/out 2>$M/err; echo "exit $?"; tail -1 $M/err; head -c 100 $M/out; echo
python3 -I $I/many.py 1 $M/run < $M/keep/in
uptime
